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

The reference code is in two companion PRs: #264 (`services/pi_services/cror_aspects.py`, SAFETY) and #265
(`services/pi_services/cror_layout.py`). The file references in this document resolve once all three are merged.

## Sources and copyright

- **Authority:** Transport Canada, Canadian Rail Operating Rules, version of January 28, 2025, the copy on
  publications.gc.ca (Government of Canada catalogue T33-51/2025E-PDF), as the owner chose in D-614, which amends
  D-245. Part 1 was checked rule by rule against notes Ron XX wrote in KITT's own words from that PDF's text and
  page images (2026-12-23), and reviewed against the text by Ron XXI (review/cror-263-265-review-2026-12-23.md on
  the coordination branch): rules 401 to 440, every pictured form, rule 27 and the speed definitions. One point
  stays open: the state of the yellow lamps in 425A (5.3).
- **Base bar:** some pictured forms have a heavy bar at the foot of the mast, and every 438 form stands on a black
  block. Rule 403 makes an aspect from lamp colour, position and flashing only, and lets only an arrow or a plate
  qualify it, so the bar and the block change no indication. KITT does not model them; what they depict is not
  known.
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
| 401.1 | Limits | A block or interlocking indication applies up to the next signal or block end sign. A signal leading off main track onto non-main track applies until the block end sign, or until the head end is through the controlled location onto the non-main track; special instructions may vary this. A speed that protects a turnout holds until the whole movement has cleared the turnout. |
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
| 410 | Clear to Restricting | Proceed; the next signal shows Restricting. | Y/R/fR | two heads Y/fR, staggered |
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
| 420 | Limited to Restricting | Limited speed through; the next signal shows Restricting. | R/fY/fR | two heads fG/fR, staggered; dwarf fY/fR; triangle-plate forms R/Y/fR and dwarf Y/fR |
| 421 | Limited to Stop | Limited speed through, prepared to stop at the next signal. | R/fY/R | dwarf fY/R; triangle-plate forms R/Y/R and dwarf Y/R |
| 422 | Medium to Clear | Medium speed through. | R/G/R | dwarf G/R |
| 423 | Medium to Limited | Medium speed through; approach the next signal at Limited speed. | R/G/fG | dwarf G/fG |
| 424 | Medium to Medium | Medium speed through; approach the next signal at Medium speed. | R/G/G | |
| 425 | Medium to Slow | Medium speed through; approach the next signal at Slow speed. | R/G/fY | dwarf G/fY |
| 425A | Medium to Diverging | Medium speed through; approach the next signal at Diverging speed. | R/G/fY, DV (yellow flashing UNCLEAR in the Transport Canada picture; flashing on the chart and in 425) | dwarf G/fY, DV |
| 426 | Medium to Restricting | Medium speed through; the next signal shows Restricting. | R/Y/fR | two heads G/fR, staggered; dwarf Y/fR |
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
| 440 | Direction Indicator | An arrow fitted with block signals; when lit and flashing, the signal at the next controlled location shows a proceed indication and its route is lined and secured toward the side the arrow points ("permissive" here means a proceed indication, as rule 576 uses the word). | (a lit arrow of dots, not a colour-light aspect) | |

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
| DV lamp | optional, not advised: a lit "DV" marker, dark unless a Diverging aspect is shown (owner question Q2). It is not the CROR DV plate (a fixed plate, rule 403(b)) but a KITT aspect that rule 404 would require in special instructions, and it needs node rules first (4.2) | 0 or 1 |

**LED count per location: 9** (10 with the DV lamp). No dwarf signals and no one-head or two-head masts: one
mast type keeps the printed parts, the wiring and the node firmware the same everywhere.

Why three heads of three lamps: every three-head aspect in Part 1 lights exactly one lamp in each head, and
across all of them each head uses all three colours (top head: R, Y, G; middle: R, Y, G; bottom: R, Y, G), with
flashing on any lamp. So the nine lamps can show every colour-light aspect from 405 to 439. What they cannot
show is set by plates, not lamps:

- the **Diverging** family needs a DV plate. The standard way is a fixed plate on a location that only ever shows
  that family; a lit DV marker would be a KITT special-instruction aspect under rule 404 (Q2);
- **437 Stop and Proceed** needs a permissive signal (no A plate, or staggered heads); KITT's heads are in line,
  because it has no permissive signals (section 3.7);
- **440** is an arrow indicator fitted with block signals, not a colour light; it waits for the block signals of
  Q10 (section 3.7).

Without a DV plate the configuration shows every colour-light aspect except the Diverging family, and every aspect
the logic in Part 3 uses (the task packet's done-means 2). Whether that meets D-245's wording, or the Diverging
family must be shown too, is owner question Q2.

### 2.2 Lamp rules for the node

These rules belong to whatever drives the lamps (the turnout controller, D-305, D-320). The lamp driver itself
(item K, KQ-1) waits for the D-525 report, so drivers, pins and currents are left open here.

1. **One lamp per head.** Each aspect lights exactly one lamp in each of the three heads. Two lamps in one head
   are never lit together.
2. **A dark signal is Stop.** CROR rule 27(a): a signal wholly dark is taken as its most restrictive indication,
   439 on KITT's absolute signals. So the lamp wiring must be dark when undriven (D-397 addition 2: driver off =
   dark, lamp rail cut by the keep-alive). Item J settles the parts on paper: J-44 confirms the TBD62083 internal
   input pull-down from the datasheet (D-585 PQ-121; the value is not given), and J-1 replaces the 2N7000, which
   cannot switch the lamp rail (PA-3), with a G2R-2 DC5 relay on its own accessory buck, driven through a CMOS
   timer. Still open (5.3): the pull-down value against the Mega pin's leakage, J-1's timer part, the relay on the
   BOM and order list, the bench checks (a) 1 to 3, and the residual risk that a welded relay contact leaves a hung
   controller lit.
3. **Power-up:** every lamp dark, then 439 (R/R/R) on every head until a fresh aspect arrives (D-320).
4. **Flashing:** a flashing lamp is on and off in equal halves. The CROR states no flash rate (rules 401 to 440
   were read for it); the chart's frames give about 0.45 Hz. Proposed: 1 s on, 1 s off, all flashing lamps on one
   node in step (owner question Q3).
5. **Failed lamp:** a burnt-out LED cannot be sensed by the planned drivers (UNVERIFIED until item K is chosen).
   Under CROR rule 27(b), when a signal has some lamps out and a green or yellow lamp still shows, a movement
   may, when practicable, pass it at Slow through turnouts, prepared to stop at the next signal. The exception:
   when only a steady yellow shows in the bottom position and one or all of the other positions are dark, it is
   read as
   Restricting, for a movement already approaching at Restricted speed or prepared to stop or to keep to
   Restricted or Reduced speed. A person driving by hand applies rule 27 to what they see (D-626). KITT's
   automatic moves do not read the lamps: EX-RAIL gates each move on its own decision and on the controller's
   report (3.9), and a burnt-out lamp changes neither.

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

**This is more than the owner's sizing figure** (D-396: 4 three-lamp heads, 12 lamps, per turnout). The D-396
count can be laid out with CROR forms as: a two-head high signal facing the points (6 lamps), a one-head high
signal on the straight leg (3 lamps) and a one-lamp short-mast signal on the diverging leg (3 lamps). Of the
aspects the logic uses (3.7), that shows everything except:

- **434 Slow to Slow**, which has only a three-head form: the facing and siding-leg signals show 435 Slow to Stop;
- **409 Clear to Slow**, which has no one-head form: the main-leg signal shows 411 Clear to Stop;
- **any Slow aspect at a main-leg signal**: 431, 434 and 435 have no one-head high-mast form, so where a main-leg
  signal has a Slow route (its trunk joined straight to another turnout's diverging leg, a back-to-back pair, a
  crossover throat), that route always shows 439 and can never be signalled. The test oval has no such route.

All three fall back to a more restrictive aspect, so the D-396 count is safe; the cost is that a train is told to
prepare to stop where the next signal will in fact show a Slow aspect, and that Slow routes from a main leg cannot
be used. The short-mast signal shows 431 as one
green, 435 as one flashing yellow, 438 as one flashing red and 439 as one red (the CROR one-lamp forms).

Under the D-396 count, **the one-head main-leg signal needs an A plate**, as 439's one-head form has: without
it, its red reads 437 Stop and Proceed (permissive). Its 405 and 411 forms are pictured without a plate, so
showing them under a permanent A plate is KITT's reading, not a pictured form (UNVERIFIED as the CROR's intent).
The short-mast siding-leg signal uses the plateless one-lamp forms (431 green, 435 flashing yellow, 438 flashing
red, 439 red) and never shows a steady yellow, so it needs no plate. KITT's three-head masts need none (2.1).

Lamp outputs and drivers (D-527, item J pin map; UNVERIFIED until item K):

| | D-396 count | Three heads everywhere |
|---|---|---|
| Signal lamps per turnout | 12 | 27 |
| With block lights 2 to 5 (D-320) | 16 | 31 |
| Free Mega pins after D-579's servo gate (D6) | 18 | 18, 15 of them used |
| Spare after the lamps | 18 | 0 |
| TBD62083APG drivers per controller | 2 | 4 |

Of the 18 free pins, D20 and D21 have on-board 10 kohm pull-ups to 5 V, which would turn a TBD62083 input on
while the Mega is in reset (lamps lit, against D-397), and D13 is kept off lamps because the bootloader drives it
(K-9, UNVERIFIED). So three heads everywhere use exactly the 15 usable pins (A3 to A7, A12 to A15, D22 to D24 and
the reader-reset pins D11, D12, D29), with none spare. D22 to D24 are free only if the RFID readers move to
hardware serial (the J-15 proposal). With SPI readers they are chip selects, but D14 to D19 (the readers'
serial ports under J-15) are then free instead, so the count still reaches 15; SPI readers are themselves not
possible as drawn (J-14). UNVERIFIED until J-15 is decided. In either case the optional reader resets and a DV lamp
(3 more per
turnout) do not fit without another driver. A Nano controller (D-408 is not final) would need a second PCA9685
(UNVERIFIED). This is owner question Q1 and goes to the D-525 report with KQ-1.

## Part 3. The aspect logic

### 3.1 Principle

Every signal shows **439 Stop** unless every proceed need below is known, fresh and met for the move it governs.
Stale, missing, unknown, unrecognised or future-dated input counts as not met: unknown occupancy is occupied and
unknown IR is fouled (D-001), an unknown district is dead (D-412, D-589), an unknown point position is not lined
(D-249, D-395). A signal never shows a proceed aspect on a guess.

KITT's signals display what the interlocking has decided, and **trains and people driving by hand obey them**
(owner, D-626). EX-RAIL never lets a train past a signal at 439, and a hand-driven train is capped to the speed the
signal ahead permits; a signal that drops within a train's stopping distance can still be passed (3.9). A late or
lost aspect packet can make a signal more restrictive than the interlocking, or less restrictive for no longer than
the controller's aspect window (4.4), and the controller's own checks (Part 4.3) make sure that a signal's own
inputs never let it be less restrictive for longer than their freshness windows.

One case is not bounded by the node: when a controller lowers its own signal to 439 (IR, points, district, a stale
aspect), the signal behind learns it only from that controller's CAN report, relayed by the Pi into EX-RAIL's
input 9. Until the report arrives, or input 9 goes stale (2.5 s) and the next refresh goes out (1 s on the oval, 2 s
on the full layout), the signal behind can still show 405 or 409 while the next signal shows 439. CROR rule 27(d)
treats a signal out of normal progression with the one ahead as a stop and a report. Under D-626 this matters for
movement: EX-RAIL never lets a train past the next signal at 439 (3.9), but the train may approach that signal at
normal speed for up to this window. So the P5-34 stopping-distance check must cover a normal-speed approach to a
Stop that appears within the window (5.3).

Runs through turnouts stay supervised until a Pi-independent source of "lined" exists (D-587 PQ-103). During the
two named test-oval exceptions (the supervised drive, D-317, and the supervised lap's main loop, D-315) lined
confirmation or occupancy is replaced by the operator's typed checks, not by sensors, so by this logic every
signal on the route shows 439 while the train moves past it. Under D-626 that move would have to stop at every
signal, so D-626 and the named exceptions conflict until signals can clear on sensor inputs: owner question Q7.

### 3.2 Inputs, for each signal and route

| # | Input | Meets the need when | Source (first build) |
|---|---|---|---|
| 1 | Route requested | a move over this signal is wanted and set up | EX-RAIL's route or automation |
| 2 | Turnouts lined | every turnout from this signal to the next is sensed at the position the route needs: both point contacts agree, fresh (D-249, D-395, JQ-4) | node CAN report, set in EX-RAIL as a lined latch by the Pi with the D-400 expiry (D-587) |
| 3 | IR foul check | every turnout on the route reads CLEAR, fresh; unknown is fouled | node |
| 4 | Route locked | no turnout on the route can be thrown while the route is set (3.5) | EX-RAIL reservation; node refuses throws (Part 4.3) |
| 5 | Blocks clear | every block from this signal to the next is known clear by a fresh, commissioned detector; a block with a turnout that is not lined, a dead frog or a silent node counts occupied (D-567 JQ-5) | BD20 on the node, CAN, expiring "block clear" latch set by the Pi (D-587 PQ-115) |
| 6 | Districts live | every district the route runs through has valid decoded DCC packets, fresh (D-412, D-589 PQ-116) | node |
| 7 | Reserved | the route's blocks, and the overlap past the next signal (the next signal's turnout and every turnout a train past it can reach through direct joints in its direction of travel, `cror_layout.Route.overlap`), are reserved for this move and direction; the overlap is checked only through this reservation. An EX-RAIL reservation is one bit with no owner or direction: the generator gives each route its own sequence that alone sets and frees its sections, with a per-route latch as the "reserved for this move" input (UNVERIFIED, generator test) | EX-RAIL `RESERVE`, per-route sequence |
| 8 | No conflict | no conflicting or opposing signal into the same blocks is off Stop | EX-RAIL |
| 9 | Next signal | the aspect the next signal shows: the more restrictive of what EX-RAIL set for it and what its node last reported shown | EX-RAIL, node report on CAN |
| 10 | Special instruction | for 438 only: the beer special instruction for this signal is met (3.6) | beer run logic |
| 11 | Zone arm | on a route through a beer zone arm, entry or exit (3.10): the arm proven up and authorised for this route and loco by a fresh zone frame (2.5 s), and the dead section fed for this train (D-649 (a), D-653). In the reference model: `zone_arm` reads `PROVEN`, fresh, wherever `zone_entrance` or `through_zone_arm` is set (a `through_zone_arm` that is not exactly True or False gives 439). Necessary, never sufficient: the arm's position alone is never proof (D-662). Where a route passes more than one arm, every arm and section on it must be proven by a reading that is itself fresh and not future-dated (3.4), and the combined reading is timed at the oldest. This is not the arm's own signal (3.10) | zone node (D-652), CAN, expiring latch set by the Pi, as for needs 2 and 5 (UNVERIFIED, generator PR) |

Route speed comes with the route: **normal** when every turnout on it is straight, **Slow** when any is diverging.
A normal-speed request over a diverging turnout is refused (439), and so is a route with no turnout or no block:
every KITT signal stands at a turnout until block signals are designed (Q10).

### 3.3 Choosing the aspect

With needs 1 to 8 met, and need 11 as well where the route passes a zone arm (entry or exit, 3.10), the aspect comes
from the route speed and the next signal:

| Next signal shows | Normal route | Slow route |
|---|---|---|
| 405, 409 or 411 (passed at normal speed) | 405 Clear | 431 Slow to Clear |
| 431, 434 or 435 (passed at Slow speed) | 409 Clear to Slow | 434 Slow to Slow |
| anything else: 439, 438, 436, dark, unknown, stale, no next signal (a dead end) | 411 Clear to Stop | 435 Slow to Stop |

- The next signal's aspect is the more restrictive of what EX-RAIL set for it and what its controller reports
  shown (input 9); either one missing or stale counts as Stop.
- 438 replaces 431 or 435 from the table, and only when need 10 is met as well (3.6). On a route into a beer zone it
  replaces any Slow aspect, 434 included, since that route shows only 439 or 438 (D-649, D-669, 3.10); there it
  takes needs 1 to 8, 10 and 11 together.
- The table never produces 436, 437 or any aspect KITT does not use.
- **Dead ends.** Rule 401.1 ends an indication at the next signal or a block end sign. Where a route has no next
  signal (a dead-end leg, a stub beer siding), KITT puts a block end marker at the end of the usable track (at a
  beer siding, the spot marker, D-517 DR1), and 411 or 435 governs to it. A dead end without a marker gets no
  proceed aspect except 438 under a special instruction (installation rule, 5.2).

The reference implementation is `services/pi_services/cror_aspects.py` (`choose`), with tests for every row and for
every missing, stale, unknown, contradictory and future-dated input.

### 3.4 Freshness

| Input | Oldest acceptable (proposed) | Basis |
|---|---|---|
| Lined, IR, route lock | 2.5 s | 2.5 x a 1 s report period; a proposal for the D-400 latch expiry, which D-400 requires but does not set |
| Block occupancy | 2.0 s, measured from the detector's reading | stricter than KITT LINK's 10 s |
| District live | 1.0 s | D-589: valid packets, not edges |
| Reservation, conflicts, next signal, 438 authority | 2.5 s | |
| Zone arm proven and dead section fed (need 11) | 2.5 s, measured from the zone node's own reading | 2.5 x an assumed 1 s zone frame period (`MaxAge.zone_arm`); the zone node is not designed yet |
| A reading time in the future | more than 0.5 s ahead is a clock fault | |

These are proposals, to be set against the P5-34 stopping-distance check and the bench measurements in Part 4.4.
No limit may exceed 10 s, and the future tolerance may not exceed 1 s (the reference model refuses a
configuration above either).

### 3.5 Route locking and approach locking

This replaces PR #129 section 4 and PR #121 section 6, which put the lock in the hut.

- **The lock is held by EX-RAIL** (D-228): a route's blocks are reserved, and EX-RAIL never throws a turnout in a
  reserved route. The node has no lock command of its own.
- **The node's own lock** (TI, D-548): the node refuses every throw, from EX-RAIL or from a hand throw at the Pi's
  screen, while any signal over its points shows anything but 439, and while its IR reads fouled or unknown.
- **EX-RAIL holds every turnout all the time.** No event starts the hold, so none can be missed. EX-RAIL throws a
  turnout only when all four of these are proven at that moment. Anything unknown, stale or missing means no throw.
  1. **The beam.** The points' IR reads CLEAR, fresh. If it has been fouled or unknown, every block over the points
     has read clear since.
  2. **The blocks over the points** have all read CLEAR, fresh, without a break for a bench time. One exception, for a
     block that is also the approach block of a facing signal over the same points (each curve block on the oval): it
     may read OCCUPIED if the Pi reports every train in it *standing short* of this turnout.
  3. **The trains.** The Pi reports, fresh and for this turnout, that every train in a block over the points or in a
     block next to those is either *standing short* of it or *gone* from it (below). A report for another turnout or
     another signal does not count. A block there that is OCCUPIED by nothing the Pi can name fails this.
  4. **No claim on them.** No route that uses the points is set, its overlap included; and none was taken back unless
     its train has since been reported standing short of the turnout at that route's own signal, or gone from it. No
     signal that leads over the points, or has them in its overlap, has shown anything but 439 within the approach
     time (proposed 30 s, PR
     #121 Q11), has a pass pending, or has a stop and alert standing.
- **A person** who has looked, and has found no part of a train between the signals of that turnout, can release it
  for one throw. The release stands in for 2, for 3 and for the memory of a past foul in 1; the IR must still read
  CLEAR, fresh, and 4 must be met. It lapses after a bench time, and at once when the IR or a block over the points
  or next to them changes, or a train there is sent a speed above zero. Clearing a stop and alert so that a train can
  be taken on is a separate act, and is not a release. Both go to EX-RAIL as a generated sequence the Pi starts, and
  the release goes to the node as a DCC accessory packet, since the CAN gateway only listens (D-228, D-400); neither
  is designed (UNVERIFIED).
- ***Standing short*** of a turnout: the train's commanded speed is zero, any momentum ramp has finished, and its
  nearest end to the points, whichever way it faces, does not reach the turnout's signal on that side, by the largest
  distance (3.9, (2)(a)) it can have moved toward the points. The nearest end is found from the train's recorded
  length, vehicles pushed ahead of the loco included, and the distance is counted from the nearest place to the
  points it may have started from; a tested stop beam (3.9) that trips fixes that place again. A train that has any
  part past a signal of the turnout is not standing short of it, whatever signal it has ahead. A train that last
  moved away from the points is never standing short of them: only *gone* can free them.
- ***Gone*** from a turnout: the train last moved away from its points, and by its least distance and its recorded
  length its nearest end is outside all the signals of the turnout and out of every block over its points. A train
  that then moves toward the points is no longer gone. A train that is neither standing short nor gone holds the
  turnout.
- **Before a train starts.** The Pi withdraws these reports for a train before it sends it any speed above zero toward
  a turnout, and EX-RAIL does the same for a train it starts itself. From the start of a throw until the points are
  proven lined, no train in those blocks is started. A report the Pi can no longer withdraw, because it has just
  stopped, lives on for the latch time, so that time counts in the stop-beam margin (3.9; UNVERIFIED).
- **What the Pi cannot report counts against the throw:** a train with no count, no known place, no recorded length
  or no proved direction is neither standing short nor gone. The reports reach EX-RAIL as expiring latches, so with
  the Pi stopped nothing is thrown, and no release can be asked for either (Q8). Time alone never frees points: 4
  only adds a wait to the other three.
- **A held turnout can still be used as it lies.** The hold bars throws, not signals: a signal over the points may
  clear, without moving them, when every need of 3.2 is met. A stop and alert at it still has to be cleared first
  (3.9). Where the approach block of a facing signal holds its points, the signal clears only if the Pi names every
  train in that block, since the block cannot show a second vehicle on the points; the reference model has no such
  input yet (UNVERIFIED, generator PR).
- **The route** of a train, with its overlap, stays set until the train has passed its signal and is then standing
  short of the next one or has passed that too, or until the route is taken back. After a take-back, 1 to 4 still
  decide.
- **Restarts.** A CSB1 restart loses EX-RAIL's memory, so every IR counts as having been unknown (1), every signal as
  just dropped (4), and any stop and alert as still standing at a turnout with a train in a block over its points. A
  Pi restart loses the trains' places, so 3 fails near every train until it is placed again.
- **Who raises the stop and alert.** The Pi, for any train, automatic or driven by hand, as soon as a signal is at
  439, no pass of it has begun, and the train's largest distance reaches it or cannot be worked out: it sets
  EX-RAIL's stop latch, and EX-RAIL stops an automatic train. For a hand drive it is the drive process on the Pi,
  which also sends speed zero and shows the alert on the Throttle. EX-RAIL raises it by itself, without the Pi, when
  a signal drops in front of a moving automatic train (3.9, "The gate"). The hold depends on none of these messages:
  with no message, 3 is not met.
- **Every place a train can stand,** and what the rule does there:

| # | Where the train is | The Pi reports | EX-RAIL is told (blocks, IR) | The turnout's node sees | May EX-RAIL throw the points? |
|---|---|---|---|---|---|
| 1 | no train in a block over the points or next to them | no train there | all clear | IR CLEAR | yes |
| 2 | standing in the approach block, short of the signal, since before any aspect was shown | standing short | approach block OCCUPIED, IR CLEAR | IR CLEAR | yes |
| 3 | moving when the signal dropped, then stopped, with its largest distance short of the signal | standing short, once stopped | as 2 | IR CLEAR | yes, after the approach time; no while an alert stands |
| 4 | moving toward the signal | not standing | as 2 | IR CLEAR | no; it becomes 3, 5, 6, 7 or 8 |
| 5 | stopped short, but its largest distance reaches the signal | may be past | as 2 | IR CLEAR | no: a person looks |
| 6 | past a facing signal, short of the beam: on or near the points | may be past, the same as 5 | as 2, the same as 5 | IR CLEAR, the same as 5 | no: a person looks |
| 7 | past a trailing signal (the joint), short of the beam | pass pending, or may be past | a block over the points OCCUPIED, IR CLEAR | IR CLEAR | no, until it is 11; if it stays, a person has it moved |
| 8 | in the beam | pass pending, or may be past | IR FOULED | FOULED, remembered | no, until it is 11; if stopped, a person looks |
| 9 | over the points, with the beam in a gap between cars | as 8, or passed | IR CLEAR now, fouled before; a block over the points OCCUPIED | CLEAR now, foul remembered | no, until it is 11; if stopped, a person looks |
| 10 | passed, with its rear still over the points or in their blocks | passed, not gone | a block over the points OCCUPIED, or CLEAR if the rear axle has lost contact | as 9 | no: the count holds it even where the block reads clear |
| 11 | wholly past the points and out of their blocks | gone | IR and those blocks clear | clear | yes, after the bench time of 2 and the approach time |
| 12 | reversed, back toward the points | not gone; standing short or not | as the row it is now in | as the row it is now in | as the row it is now in, seen from the signal it now faces |
| 13 | past a signal that was never cleared | may be past; stop and alert | as 5 to 9 | as 5 to 9, but no aspect to time from | no: a person looks |
| 14 | anything the Pi cannot place: a loco set down, a parted car, any train after a Pi restart | nothing, or not placed | OCCUPIED if it draws current | IR only | no: a person looks, or it leaves and 1 to 4 are met |
| 15 | more than one train near the points | one report for each | the blocks cannot tell them apart | IR only | only if every one of them is in a row that says yes |

  The table is written for the oval, where the points lie in the approach block of their facing signal. Where the
  block over the points is a separate one, a train in row 6 also makes that block OCCUPIED, or stands in the block
  next to it without being *standing short*. On the oval nothing but the Pi's count tells rows 2, 3 and 5 from row 6.
  So the rule is as good as that count: a loco that runs faster than its largest calibration, slides, or is pushed by
  hand can be in row 6 while the count says row 2 or 3 (UNVERIFIED, bench; Q5).
- **What the clear readings need.** The first and the last axle of every train must draw current, the last vehicle on
  two axles, and no stretch of a train without a drawing axle may be as long as the shortest block over points.
  Commissioning today gives only the last car a resistor wheelset. A train's length and its drawing axles are
  recorded before it runs, and the record lapses whenever anything is coupled or uncoupled; a train with no valid
  record is treated as in row 14. A vehicle that draws no current, stands alone and is not in the beam is seen by no
  party, so a person checks for one after anything is lifted, set down or parted (UNVERIFIED, 5.3 item 13).
- **What the node can and cannot know.** The node sees the aspect sent for its signals, its IR and its points. It
  does not see the Pi's reports, whether a pass is pending or ended in an alert, or whether EX-RAIL's rule is met. So
  after any proceed aspect over its points drops to 439 it refuses throws for the same approach time. If its IR has
  fouled or was unknown at any moment since that aspect was shown, the end of that time does not end the refusal: it
  lasts until the IR and the blocks over the points read clear, fresh, after the foul (from the node's own BD20, or
  by CAN where another node reads that block), or until a person's release reaches the node. After a restart the node
  has lost that memory, so it starts with the refusal held, and that ends only when the IR and the blocks over the
  points read clear, fresh, after the restart, or on a person's release. The memory, the block reading and the
  release message are requirements, not written firmware (UNVERIFIED, 5.3 item 13).
- **What this costs on the oval.** Each curve block holds two turnouts (T1 and T4 in west_curve, T2 and T3 in
  east_curve).
  - After every power-up, and after a restart of the CSB1, the Pi or a node, neither turnout of a curve block with a
    train in it can be thrown until the train leaves or a person has looked. After a Pi or node restart the train can
    leave over the points as they lie, once its direction is proved (3.9). After a CSB1 restart or a power-up a person
    has to clear the assumed stop and alert first, even for that. Where the way out is barred (D-323) or is the wrong
    one, only a person can free the points.
  - A train waiting at T4F or T3F after entering past T1M or T2M holds the turnout behind it until it leaves.
  - A train stopped on entry past a trailing signal, with its pass pending or ended in an alert, also bars the next
    turnout in that signal's overlap until a person has cleared it (3.9, open design point).
  - A turnout is not thrown while a train in a block next to it moves toward it, so a lap that changes between the
    main and the bypass waits for that train to stop.
  - One stale or fouled IR reading while a train waits at a facing signal bars that turnout until the block has read
    clear or a person has looked. All of these fail toward a stop (Q5).
- **Stated gap: a hand throw that does not go through EX-RAIL.** A throw from the Pi's screen (D-548), or any `<T>`
  command, does not meet this rule, because a turnout command checks nothing in EX-RAIL. Only the node's own refusal
  stands against it, and once that has ended it relies on the IR alone. So with a train in row 5, 6, 7 or 13, where
  the IR reads CLEAR, the node lets such a throw move the points under or in front of it. In row 13 the node has no
  aspect to time from, so it does not wait at all. Owner question Q5 (SAFETY).
- **Pi offline:** the lined and block-clear latches expire (D-400, D-587), so every signal goes to 439 and no new
  move starts; a train already moving is the subject of "If the Pi stops" in 3.9. Proposed: reservations already
  held stay held until the Pi is back and a person releases them (owner question Q8).
- **Stated gap: turnouts another controller leads over.** The node lock covers only its own turnout's signals. Two
  kinds of turnout on a route are protected by EX-RAIL's reservation alone: the overlap turnouts past the next
  signal, and the second turnout of a crossover or back-to-back pair, which the first turnout's signal leads over.
  In DCC-EX a reservation is a flag that EX-RAIL sequences test; a turnout command does not check it, so a hand
  throw at the Pi's screen (D-548) or any `<T>` command reaches that turnout's node, which does not know the
  signal is off Stop and allows it if its own checks pass. The node showing the signal also does not see that
  second turnout's IR or points. Example on the oval: T1F clears toward T2M with T2M at 439; T2's node allows a
  hand throw of T2, inside T1F's overlap. Owner question Q11 (SAFETY).

### 3.6 Beer special instructions (rule 438)

Rule 438's indication is set by special instructions at each place it is used. KITT's are:

- **SI-1, Take Siding.** On the signal leading into a loading or unloading siding (D-506, D-522 L4), 438 replaces 431
  or 435 (and on a zone entrance route, D-649, it is the only proceed aspect) when the beer run is in progress for
  this train, needs 1 to 8 hold for the route into the siding, need 11 holds where that route passes a zone arm (439
  while the arm is down, D-639), the siding is known clear, the stop-spot beam is tested and fresh (D-517 DR3; 3.9,
  "Beer siding entry"), and for the loading siding the elevator reports BOTTOM (D-265, D-510) and its track cut-out
  has power (D-506). At a zone arm the order is: the route into the zone set and locked for this train; the dead
  section proved empty (3.10); the arm proven up and the section fed; the section and the siding read clear with the
  section live; and only then 438. Indication: enter at Restricted speed (the creep speed, D-517 DR6) and stop at the
  spot.
- **SI-2, held while loading or unloading.** The signal leading out of the siding shows 439 from the moment the train
  is spotted until loading or unloading is complete: for loading, the can is confirmed on the car; for unloading,
  the release sensor and the TAKEN entry (D-511, D-574, D-583).
- **SI-3, Leave Siding.** Then 438 replaces 431 or 435 on that signal for the beer train only, with needs 1 to 8,
  and need 11 where the route passes a zone arm, met for the move back to the main. Indication: leave at Restricted
  speed to the next signal.

Only the signals named in an SI may show 438: the controller refuses 438 anywhere else (Part 4.3). 438 counts as a
Slow aspect, so a facing signal shows it only where the route into the siding is a Slow route at that location (4.3
item 4). Each beer siding leaves its turnout by the diverging leg, and both the reference model and the controller
enforce it: 438 is offered only on a route that leaves the signal's own turnout by the diverging leg, and a facing
signal shows it only with its points diverging (4.3 item 6). The spots are named parameters (D-517 DR1). On the test
oval they are not chosen; the south straight is barred while its shorts are unfixed (D-323). On the full layout the
sidings are on the room side of the east leg (D-549).

### 3.7 Rules covered and not used

Every 400-series rule is covered once (D-245): Part 1 summarises it, Part 2 shows it can be displayed, and this
table says how the logic uses it.

| Rules | Use in KITT | Why |
|---|---|---|
| 405, 409, 411, 431, 434, 435 | Used: chosen by the table in 3.3 | KITT has two running speeds through a turnout: normal (straight) and Slow (diverging) |
| 438 | Used: beer special instructions (3.6) | M-14, D-244 |
| 439 | Used: the default | |
| 401, 402, 403 | Met by the installation | masts on the right of the track they govern where practicable, heads facing their track, aspects by lamp colour, position and flashing (2.1, 5.1) |
| 401.1 | Used | 3.3 (dead ends) and 3.8 (Slow until the tail clears) |
| 401.2 | Does not apply | KITT has no CTC |
| 404 | Used | KITT's special aspects are set in special instructions: the beer SIs (3.6), and a lit DV marker if Q2 picks it |
| 406, 407, 412, 413, 416 to 419, 420 to 425, 426, 427, 432, 433 | Not used | Limited and Medium speeds need turnouts or routes faster than Slow and slower than normal; KITT has none |
| 408, 414A, 419A, 425A, 428, 429, 430, 432A, 433A, 434A | Not used unless the owner picks the Diverging family for diverging routes (Q2) | the same lamps as 409, 414, 419, 425, 431, 435, 436, 432, 433 and 434, plus the DV plate; under Q2 only 408, 428, 429 and 434A would replace aspects KITT chooses, and 430 stays unused with its partner 436 |
| 410 | Not used | it warns of 436 ahead; KITT never shows 436 automatically, so 411 is shown instead (more restrictive) |
| 414, 415 | Not used | "Advance" aspects warn two signals ahead where signals are closer than the stopping distance; KITT's stopping distances are short (to confirm in the P5-34 check) |
| 436 | Not used automatically | nothing automatic enters an occupied block (D-001); the developer exception X13 is not built. When X13 is built, its design decides whether a signal shows 436 for that hand-driven move |
| 437 | Not used | KITT has no permissive signals: every signal is absolute (heads in line), because a train may never pass a red without the interlocking's proceed (D-001) |
| 440 | Not used yet | 440 is fitted to block signals in advance of a controlled location; KITT has no block signals between turnouts yet, so 440 is decided with Q10 |

### 3.8 Speeds in KITT

KITT does not run in mph. Each CROR speed maps to a speed step, set on the bench within the existing caps (M-01,
D-256, D-309: step 24 on the test track):

| CROR speed | KITT meaning | Step |
|---|---|---|
| Normal (the aspect says Clear or proceed) | the run's normal step | the run's bench value |
| Slow | from the signal until the tail is clear of the turnouts it governs (401.1); to the next signal only where 409 or 434 says to approach it at Slow | a lower bench value (owner question Q4) |
| Restricted | creep, able to stop short of anything seen | the creep speed of D-517 DR6 |

As rule 401.1 has it, a Slow move through a diverging turnout keeps Slow until the last of the train is past
the turnout: KITT keeps the Slow step until the train's tail is known clear of the points (the blocks over
them read clear), not when the head passes the next signal.

### 3.9 Trains and hand drivers obey the signals (D-626, D-635, D-670)

Owner decisions: trains and manual driving must follow the signals, with speed caps on manual driving (D-626);
while the signals are lit, hand driving only from the Pi's Throttle, with the Pi refusing a speed above the block's
cap, and later, on the full layout, a stop-point sensor before each signal (D-635).

**When the signals are in force.** From the first lamp lit (D-635's word is "lit"; a fitted dark signal is Stop
under rule 27(a) anyway). Until the sensors are commissioned every signal shows 439 (Q6), so from the first lamp
lit until then **no hand drive can move under D-635**, not only the named exceptions of Q7 (Q13 asks the owner to
confirm).

**What KITT can sense.** Blocks, by BD20 current detection (D-587), which sees only axles that draw current: a
vehicle ahead of the first drawing axle is not seen, and only the last car has a resistor wheelset (commissioning).
Each turnout's IR foul beam (D-416), one per turnout in its fouling zone: near the two leg signals, but a turnout
length past the facing signal; it reports any object in the beam and can read CLEAR in the gaps between cars. The
stop-spot beams of the beer sidings (D-517 DR3), and the siding IR beams near each end of each bypass on the oval
(occupancy.toml `[[siding_ir]]`, placeholders). A point inside a block other than a beam cannot be seen. Beam
count, place and gap behaviour are UNVERIFIED (installation, 5.3 item 13).

**Where the beam and the block gap must be.** The pass rules below need this order on each leg, from the points
outward: the foul beam, then the block gap with the trailing signal at it, with the clearance point no farther out
than the gap. This is an installation requirement, UNVERIFIED on the oval: its README puts the gaps just past each
turnout frog, where the two legs are still close together, so the clearance point and a beam near the leg signals
may lie beyond the gap. Then a good train would trip the block before the beam at a facing signal and the beam before
the block at a trailing one, and these rules would stop it every time. Either the gaps and beams are placed in this
order, or the rules are rewritten for the order measured (5.3 item 13).

**Passing a signal.** One definition, used here and in 3.5. A facing signal (trailing signals are below) counts as
passed by a train only when all of these hold:

1. the turnout's IR goes FOULED in a fresh reading (a stale or missing IR is never a pass);
2. the distance fits, by two bounds. Both are counted from the moment the train last started moving after a stop, or
   from its entry to the approach block if it never stopped, and never as time spent in the block (a train that
   waited at the signal has covered nothing yet). The Pi keeps these counts, since EX-RAIL has no variables or
   counters (only fixed delays, analogue comparisons and relative speed changes), and gives EX-RAIL the result as an
   expiring latch; no latch (a stopped Pi) counts as not passed (UNVERIFIED, generator PR):
   - (a) the largest distance its commanded steps could have given, from the nearest place it may have started,
     reaches the beam; otherwise the foul cannot be the train's. This distance allows for momentum too: DCC-EX
     reports the target step in `<l>`, not the step on the rails (CommandDistributor.cpp:248), so while the command
     station ramps down, or a decoder coasts, a train covers more than the reported step gives (UNVERIFIED, bench);
   - (b) the least distance it could have covered already puts its head past the signal. The least distance allows
     for momentum (the command station's, DCC-EX `<m>` or `MOMENTUM`, and any left in the decoder), the slowest
     calibration and wheel slip, and is measured from the farthest place the train may have stopped;
3. the block past the points on the reserved route goes OCCUPIED within a bound that starts at the foul. The bound is
   a distance, not a time: the largest distance counted from the foul may not exceed the beam-to-joint distance plus
   a bench allowance for the reaction time and the report latencies below. A train that stands still uses up no
   distance, so a standing-time limit goes with it: once the train's total standing time, by command, within that one
   pending pass exceeds a bench time, the pass ends in a stop and an alert. Moving on does not restart that time.

A foul without both bounds of (2) is a drop before the signal is passed: stop and alert (D-001). The facing beam
stands a turnout length past the signal, and that length is what gives (b) room: when the head reaches the beam, (b)
is met unless the least distance falls short of the real one by more than that length. Where it does, the rule stops
a good train, which fails toward a stop. Every distance and allowance here is a bench value, UNVERIFIED (5.3
item 13).

From the foul until (3) is seen the pass is pending, and the train is held to the creep step (Restricted: able to
stop short), not Slow. While it is pending, each of these is a stop and an alert: (3) does not follow within its
bound; the IR reads CLEAR again before the block past goes OCCUPIED (a loco head over the beam does not clear it
before reaching the next block; beam-to-joint distance against loco length is a bench value); or the IR goes stale
or missing. A foul that is overdue is also a stop and an alert: no fresh foul by the time the least distance has
taken the head past the beam plus a bench margin (a stalled train, or a failed beam).

**A stop at a signal stands.** A pass, at a facing or a trailing signal, can begin only if the signal showed this
train its proceed aspect until the first event of the pass, and that event is itself what drops it. After any stop
and alert at a signal, no later foul or block event begins or completes a pass of that signal for that reservation:
the signal counts as not passed, at 439, until a person has cleared the alert and the signal has cleared again. The
speed for that train is zero until a person has cleared the alert, whatever the 439 row of the speed rule would give:
no creep to a stop beam. So a train that coasts onto the beam after a drop stays stopped and does not get the creep
step back. How a train that has stopped partly past a signal is taken on is an open design point (5.3 item 13).

**Report order.** Both events come by CAN (D-587): the IR foul from the turnout's own node, the block event from the
node that reads that block's BD20, which may be another node. Both are to be sent on change, not only with the next
periodic report, each with a worst latency measured on the bench, and the bound of (3) includes both latencies. Two
events that arrive in the wrong order by no more than that latency still count, with the train held to the creep
step while the second is awaited, and a stop and an alert if it does not come within the latency:

- at a facing signal, the block event ahead of the IR foul, if (2) already held when it arrived;
- at a trailing signal (below), the IR foul ahead of the block event, if the largest distance had reached the joint.

This allowance turns what would be a stop into a creep hold for one latency (UNVERIFIED, 5.3 item 13).

**What remains.** The rule sees two events and cannot tell whose they are, and its distances are counts, not
readings. These gaps are stated, not closed; only the stop-point sensors of D-635 (a), which show when the head
passes the signal, close them. Whether they are accepted until then is owner question Q18 (SAFETY):

- Once (2) holds, a foul by something else looks the same as the train's own, and the train can creep toward it for
  up to the bound of (3).
- A train that stalls, or runs slower than its slowest calibration, can still be short of the signal when (b) holds
  by count. A foul by something else is then taken as its pass, so it can creep past the signal at 439.
- If the second event does come inside its bound, from the train itself or from something else, the pass stands, the
  creep hold ends and the train takes the next signal's speed. So with a foreign foul or occupation in that window
  the train can run past a 439 onto fouled or occupied track at that speed. The bound is a distance, so while the
  train stands that window stays open until the standing-time limit.

The controller is to report the reason with each aspect in one frame (439 because of IR), so that a "439 shown"
report cannot arrive ahead of the IR reading of the same period; that firmware is not written (4.3). Where one frame
is not possible, the drop is judged only after the IR reading of the same report period is in hand, and the added
delay goes into the margin.

"Passed" is latched for the train until its route is released: a beam reading CLEAR between cars does not undo it,
and a signal already passed is not cleared again for the same reservation. From then on the signal's return to 439 is
the normal return to Stop behind the train, and the points stay held until the train is gone and their IR and blocks
read clear, or a person releases them; time alone does not free them (3.5).

**Trailing signals.** A trailing signal must stand at the block joint, with the beam inside the route's first block,
which holds the signal's own turnout (on the oval all eight trailing signals; UNVERIFIED, "Where the beam and the
block gap must be" above). So the train enters that block before it reaches the beam, and the pass is judged in this
order:

1. The pass event: the route's first block goes OCCUPIED (a fresh change from CLEAR) while the route is set and
   reserved for this train and the largest distance of (2)(a), counted to the joint and not to the beam, has reached
   the joint.
2. The creep hold: from that block event the train is held to the creep step until the turnout's IR goes FOULED in a
   fresh reading, within a bound that starts at the block event: the largest distance counted from it may not exceed
   the joint-to-beam distance plus the bench allowance of (3) above, and the standing-time limit of (3) applies.
3. A stop and an alert: no foul within that bound or that time, the block reading CLEAR again before the foul, or the
   IR stale or missing. So is any other order: the IR fouled first by more than the latency under "Report order", or
   the block occupied before (1) can hold.

Only the largest-distance bound can be used here. The signal stands at the joint, with no turnout length of room, so
a least-distance test would stop every good train. The signal goes to 439 on that occupation, as need 5 requires.
That is the normal return to Stop behind the train, and it is not judged as a drop before the signal is passed.

**What remains at a trailing signal.** An occupation by something else once (2)(a) has reached the joint (a false
OCCUPIED, a loco set on the track, an overrun from the other leg) counts as the pass event. If the foul then fails to
come, the train can creep past a 439 by up to that bound. If the foul does come inside the bound, from the train
itself or from the other vehicle, the pass stands and the train takes the next signal's speed past a 439 onto
occupied track; an overrun from the other leg (at T1M, a train past T1S) can supply both events by itself. On the
oval today that speed is zero, because T3F and T4F are at 439 (D-323). Only the stop-point sensors of D-635 (a) close
this (Q18). A pushed train whose leading cars draw no current fouls the IR before the block reads OCCUPIED, so it is
stopped at a trailing signal, unless that lead passes the beam within the latency of "Report order"; that fails
toward a stop, and such a move cannot be relied on to pass one by itself. All of this is UNVERIFIED (bench, 5.3 item
13).

Worked example on the oval, with the beam and gap placed as required above: T1M stands at the joint of north_main and
west_curve, and T1 with its beam is inside west_curve. A counter-clockwise train on north_main passes T1M when
west_curve changes from CLEAR to OCCUPIED, with the route over T1 set and reserved for it and its largest distance at
the joint or beyond. It then creeps until T1's IR reads FOULED, and from there the speed rule below applies with T4F
as the next signal. While T4F is at 439 (as now, D-323) the speed rule gives zero as soon as the train is in
west_curve, so it can stop with its head short of the beam; it then uses up no distance, and the standing-time limit
raises the alert. That is a stop, not a completed pass, and how such a train is taken on is an open design point (5.3
item 13).

**Which signal a train is approaching.** Every block on the oval is the approach block of two signals facing
opposite ways, so it depends on the train's running direction. That comes from the order in which the two RFID
readers of a block read its tag (D-409, D-485; docs/commissioning.md), with D-584 JQ-12's longer pairing window on
the curve blocks, where all four facing signals have their approach blocks; an ambiguous pair counts as unproved.
UNVERIFIED: reader places (placeholders), reads at speed. The Throttle's forward bit counts only relative to an
orientation the reads have proved; a mismatch is a stop and an alert. Until the direction is proved, the cap is the
most restrictive of both signals whose approach block the train is in (the restrictive-pair cap). Which blocks hold
one train is itself tracked, not sensed: a BD20 cannot tell one train across a joint from two trains (UNVERIFIED,
5.3 item 13).

**A newly placed loco** gets its first proof from a person's typed, logged confirmation of its orientation. That
confirmation does not end the restrictive-pair cap: the loco runs under the most restrictive of both signals until
its first RFID pair proves the direction, and a mismatch is a stop and an alert.

**When a direction proof ends.** KITT cannot sense a loco being lifted and turned, and the block does not show it
either: the train's own cars can keep the block OCCUPIED while the loco is off the track. KITT learns of a lift only
from an entry a person logs on the Throttle (run procedure). So a proof ends, and the train runs under the
restrictive-pair cap until the next agreeing RFID pair, when any of these happens:

- a lift is logged, the loco's block reads clear where it stood, or a read expected at a reader does not come (each
  also needs a new typed confirmation);
- the train has stood long enough for a loco to be lifted (a bench or procedure value), whether or not a lift was
  logged.

A read is expected at a reader by the distance count of (2): the tag can be there once the largest distance reaches
the reader, and the read is missing once the least distance has taken the tag past it (UNVERIFIED, 5.3 item 13).

What this costs on the oval: in a curve block the pair includes a signal held at 439 by D-323 (T4F in west_curve,
T3F in east_curve). A new loco there, or a train that has stood there too long, gets zero, so it cannot make an RFID
pair and cannot leave by itself; a train held at T1F for that long is one. A new loco is therefore placed only in
north_main or north_bypass, where both signals of the pair can clear, and with both readers of that block ahead of
it in its running direction (reader places UNVERIFIED). Once the north bypass is a beer zone (D-642, D-669) that
leaves north_main only, since both ways out of the bypass then need need 11. A beer train standing at its spot to be
loaded or unloaded can also pass that time: its proof then ends, and it can leave under SI-3 only if the signal at
the other end of the siding is off Stop as well. How a train gets its direction proved again in these cases is an
open design point (5.3 item 13); nothing here lets it move without that.

**The speed rule (automatic moves and the hand cap alike).** While a stop and alert stands for a train, its speed is
zero. Otherwise the speed is the lowest of these four:

- (i) the row below for the first signal ahead, in the proved running direction, not yet passed, taking the more
  restrictive of EX-RAIL's decision and the controller's report (a missing or stale decision or report counts as
  439). A signal whose pass is pending is not counted here, since (iv) holds; nor, under SI-1, is the siding's exit
  signal before the stop at the spot, where the creep and the stops of "Beer siding entry" hold instead; that signal
  is still never passed at 439; and
- (ii) the Slow step kept from any signal passed under a Slow aspect, until the blocks over that signal's points
  read clear; and
- (iii) the creep speed kept from a signal passed under 438: under SI-1 until the train stops at the spot, under
  SI-3 until it has passed the next signal (Restricted to the next signal, 3.6); and
- (iv) the creep step while a pass is pending (above): at a facing signal from the IR foul (or the block event,
  where that arrives first) until both have come, at a trailing signal from the block event (or the IR foul, where
  that arrives first) until both have come.

| First signal ahead not yet passed shows | Speed from entry to its approach block |
|---|---|
| 439, dark or stale | the creep step to a supervised stop beam where one exists, stopping at it; otherwise zero, stop on entry (below) |
| a block end marker (3.3), under 411 or 435 | the creep step to a supervised stop beam at the marker where one exists; otherwise zero, stop on entry to the last block (a marker cannot be sensed) |
| 431, 434 or 435 | the Slow step |
| 438, under its special instruction | the creep speed (then (iii) after it is passed) |
| 405, 409 or 411 | the normal step |

Worked example on the oval: a train leaving the north bypass past T1S under 431 is on T1's diverging points inside
west_curve, which is T4F's approach block. Row (i) for T4F may be the normal step, but (ii) keeps Slow until
west_curve reads clear, so the points are run at Slow. The rule is pinned for the reference model in the generator
PR. A train across a block joint takes the lowest speed over its blocks, each keyed to its own first signal not yet
passed; a change of direction while across a joint, or while its own turnout's IR is fouled, gives zero and an
alert. The speeds never exceed the drive limits (M-01, D-256, D-309).

Worked example for SI-3 on the oval, with the north bypass as a beer siding: the beer train leaves past T2S under
438 and runs through T2 into east_curve, T3F's approach block. Row (i) for T3F may be the normal step and T2S is not
a Slow aspect for (ii), but (iii) keeps the creep speed until the train has passed T3F.

**Stop beams.** The beam used as the stop point is the one nearest the 439 signal, not the first one the train
meets: on the north bypass a train from T1 meets IR-NB-W first and stops at IR-NB-E, before T2S; a train from T2
stops at IR-NB-W, before T1S. A stop beam (the oval's siding IR beams, a stop-spot beam) must be supervised like the
stop-spot beam of D-517 DR3: tested each pass, and a beam that is failed, stale or not tested counts as no stop
point, so the train stops on entry instead. It must stand before its signal by at least the margin below at the
creep speed. If the beam has not tripped when the largest distance of (2)(a), counted from entry or from the last
start, comes within that margin of the signal, the train is stopped and an alert is raised (UNVERIFIED, bench).

**Stopping where a train has room.** Under a 439 ahead, stopping on entry to the approach block leaves the train's
rear on the turnout it has just used: on the oval every route is one block long and the turnouts sit inside the
curve blocks, so a train that meets a 439 on a bypass stops with its tail on the turnout, the turnout's signals stay
at 439 and the main through it is shut. Where a sensed stop point exists (the siding IR beams on the oval, the D-635
(a) sensors later), the train runs at the creep step from entry and stops at that beam. Whether its tail is then
clear of the turnout behind depends on its length: the longest train that clears each turnout is a bench value (5.3
item 13). Where no stop point exists, the train stops on entry and the turnout behind it stays fouled; a meet that
needs the yielding train clear of its turnout cannot be run there.

**Beer siding entry (438).** Under 438 the train creeps from entry to the 438 signal's approach block until it stops
at the spot; the stop-spot beam (D-517 DR3) is the stop point, with the reaction and stopping margin at the creep
speed. The siding's exit signal does not set the speed before that stop (the speed rule, (i)), so the beam must be
sound: 438 under SI-1 needs it tested and fresh (3.6). During the creep the train is stopped and an alert is raised
if the beam goes failed or stale, or if it has not tripped by the time the largest distance of (2)(a) comes within
the margin below of the first point past the spot that the train must not reach: the exit signal, the far-end dead
section or, in a stub, the end of the track. That point must lie far enough past the spot that a good train trips the
beam first (UNVERIFIED, 5.3 item 13). A hand drive is stopped at the spot by the drive process on the beam's report
(UNVERIFIED, 5.3 item 13). A stub siding is entered the same way and stopped at the spot marker's beam.

**The margin.** For any reduction, not only a stop: the reaction distance (the worst-case delay from the sensor to
the command reaching the decoder: BD20 or beam, node, CAN, gateway, Pi, the latch write or the drive process, the
serial port, the CSB1 queue and the DCC packet, times the approach speed; P5-123 has no figures yet) plus the
distance to slow from the approach step to the lower step, momentum included (P5-34), must fit before the point
where the lower step must hold: the signal for a stop, the governing signal's points for Slow or creep. Where it
does not fit, the train enters at the lower step. Both distances are bench measurements (5.3 item 13); a polled
wait in EX-RAIL adds its loop period (5.3 item 10).

**Automatic moves (EX-RAIL).**

- **The gate.** EX-RAIL lets a train into a signal's approach block at the speed above only while it holds that
  speed's aspect for the signal and route and the controller's fresh report shows it. EX-RAIL never lets a train
  past a signal at 439.
- **A drop before the signal is passed,** whatever the reason (a foul without both bounds of (2), any other need lost,
  or a route taken back), in front of a moving train: EX-RAIL runs the stop sequence at once and raises the alert. If
  the drop comes within the train's stopping distance, or in a gap stated under "What remains" above, the train can
  pass the signal at 439; the design does not claim otherwise (Q18). The points stay held until a person has
  looked (3.5).
- **Stale reports.** EX-RAIL latches do not age, so the Pi-set report of what a signal shows must expire on its own,
  as D-400 (1) requires for the lined latch (UNVERIFIED, generator PR, 5.3 item 10).

**Hand-driven trains (D-635).**

- **Only the Pi's Throttle.** While the signals are lit, hand driving is allowed only from the Pi's Throttle. The
  drive process, which owns the CSB1 port and keeps the drive limits (D-223), refuses any speed above the cap of
  the speed rule, and the Throttle shows the cap and the signal that sets it. When the cap falls below the speed
  already commanded, the drive process sends the new cap at once. If command-station momentum is set, the CSB1 ramps
  down to it, and only speed code 1, the emergency stop, skips the ramp (DCC.cpp:125), so the margin counts it.
- **Stop and alert on a hand drive.** The drive process raises it, since it has the count and the port: when the
  first signal ahead is at 439, no pass of it has begun, and the train's largest distance reaches it or cannot be
  worked out, it sends speed zero, shows the alert on the Throttle and sets EX-RAIL's stop latch (3.5). This holds at
  any drop, and at a signal that was never cleared. A drop that leaves the train standing short of the signal raises
  no alert.
- **Asking for and holding a route.** A hand drive gets a proceed aspect only through a route EX-RAIL sets (3.2
  input 1). The DCC-EX 5.6.6 parser takes START, RESERVE, FREE, FREEALL, LATCH and UNLATCH on the serial port, but a
  serial RESERVE, FREE or FREEALL forces the flags with no conflict check: it can free another train's route, and
  FREEALL frees every route. So the drive process never sends those three. It STARTs the generated route-only
  sequence for the route it wants, which checks, reserves and later frees that route's own sections (3.2 need 7). It
  STARTs it with no cab (cab 0), and the sequence has no speed opcode and no `MOMENTUM` (with no loco, `MOMENTUM`
  sets the default for every loco): a `RESERVE` wait in a task that has a loco sends that loco speed code 1, an
  emergency stop, every 500 ms (EXRAIL2.cpp:705-712, DCC.cpp:101 and 125), and a speed opcode would act on the
  hand-driven loco. `IFRESERVE` tests and sets without waiting, which suits such a sequence. Test to write with the
  drive process: `test_route_start_no_cab_no_forced_flags` (every START it sends has no cab, and it never sends
  RESERVE, FREE, FREEALL or RESUME, nor KILL or PAUSE outside a stop sequence). These facts are from the 5.6.6
  source, not the CSB1 in hand (H3); the design of the exchange is for the generator PR (UNVERIFIED). Under D-648
  the same applies to a hand-driven beer run into a zone (3.10).
- **Serial KILL and PAUSE.** The same parser takes `KILL ALL`, which deletes every EX-RAIL task, `KILL` for one
  task, and `PAUSE` and `RESUME` for all of them (EXRAIL2Parser.cpp:271-340). `KILL ALL` would delete the aspect
  refresh loop (4.4), every route sequence (its sections stay reserved) and D-441's Pi-alive task, and nothing in
  EX-RAIL starts them again by itself until the CSB1 restarts. The supervised lap's sequences on main, which the
  supervised drive and its guardian reuse, send `KILL ALL` and `FREE 1`, and the lap sends `RESERVE 1` and a `START`
  with a cab. So they must be changed, or kept off a CSB1 that runs the signal logic (with Q7). After any `KILL ALL`
  nothing may move until the aspect loop and the Pi-alive task have been started again (a CSB1 restart does it) and
  are shown running, with no section left reserved (UNVERIFIED design point, 5.3 item 13).
- **How the Pi learns EX-RAIL's decision.** DCC-EX 5.6.6 does not report an `ASPECT` send on the serial port; `PRINT`
  writes a fixed string to it, so the generated EX-RAIL prints each aspect change, one `PRINT` per signal and
  aspect. A missing or stale decision counts as 439 (the cap does not fall back to the controller's report alone).
  UNVERIFIED: the CSB1 serial load, and the firmware on the CSB1 in hand (H3).
- **Unknown.** A stale or missing aspect counts as 439. An unknown block, or an unproved direction with no
  restrictive pair to fall back on, means zero: stop and alert (D-001).
- **If the Pi stops**, the CSB1 keeps the last speed with no cap, and D-295 does not cover it (its heartbeat stop is
  the drive process on the Pi stopping when the viewer's heartbeats stop). Stopping the trains then is a requirement
  whether or not the signals are lit, because the signals are indications and not the control logic (D-670). D-441's
  CSB1-side Pi-alive expiry, which stops every loco when the Pi stops refreshing it, covers every motion the Pi
  commands or holds, automatic or by hand, at all times. Until it is built and bench-proven, CLAUDE.md's rule
  stands: EX-RAIL must be safe with the Pi offline, and the only accepted gap is the supervised D-317 drive on the
  test oval, so no other Pi-commanded motion has one. This is about a stopped Pi only: trains and hand drives still
  follow the aspects and caps (D-626, D-671).
- **Other hand throttles** (the CSB1 console, WiFi and Ethernet throttles, extra serial ports, and ESP32 Bluetooth
  serial, which has no PIN, config.example.h:325-328) are kept out while the signals are lit (D-635). On main,
  `kitt/ex-csb1/myConfig.h` sets `ENABLE_WIFI` and `ENABLE_ETHERNET` false (compile-time) and defines no
  `SERIALn_COMMANDS` and no `SERIAL_BT_COMMANDS`, and the USB console is the port the Pi holds; the firmware and
  config on the replacement CSB1 in hand are UNVERIFIED (H3, Q13).
- **EX-RAIL as a backstop** is not part of D-635. Facts from the DCC-EX 5.6.6 source, for the later design: no hook
  clamps throttle commands, and a throttle's next speed command overrides an EX-RAIL `SPEED(0)`.
  `WAIT_WHILE_RED` re-sends speed 0 every 500 ms to the one loco its task holds (`SETLOCO`) while an EX-RAIL signal
  is red, but EX-RAIL's signal state has only red, amber and green, and `ASPECT(address, code)` changes it only when
  the code equals one of a `DCCX_SIGNAL`'s three declared aspects, so it cannot follow most of KITT's 0 to 29
  codes. `ESTOP_PAUSE` stops every loco, and `ESTOP_RESUME` lets every loco resume its stored speed, which
  conflicts with D-441.

**Stop-point sensors (later, D-635 (a)).** One sensor before each signal on the full layout, so a train can be
stopped at the signal and passing it is known without the foul beam. Before the design, the D-527 checks: the
sensor type and how it sees a train (IR beam, RFID, current), free inputs on the controller (none spare with 27
lamps, 2.4), wiring and power to the node, and its place for each signal and direction. All UNVERIFIED.

### 3.10 Beer zone barrier arms (D-639, D-648, D-649, D-651 to D-653, D-655, D-656, D-662, D-669)

Owner decisions since this design was drafted, with what they change here. The arms are servo-only and stay where
they are on a power cut or any other loss; they do not fail up or down (D-662, which replaces D-657's fail-up). That
an unpowered servo holds the arm by its gear train is UNVERIFIED (D-662). The dead section in front of each arm stays
the barrier, fed only for the right train. The zone arm design note is being redrawn for D-662; this section follows
the decisions as recorded, and the full design follows with that note.

- **Signals:** the facing signal of a siding's entrance turnout shows only 439 or 438 on its route into the siding,
  and its normal aspects on its other routes (D-649 (a), decided per route by D-669). The reference model applies
  this with `zone_entrance`, and the controller refuses anything else with its points set into the zone
  (`zone_position`, 4.3 item 7). Only the beer train may enter a zone siding (D-669). Once the north bypass is a
  beer zone (D-642), with the south straight barred (D-323), the oval has no siding left for a meet.
- **Arm signals:** each zone arm gets its own signal at the arm (D-649 (b)), at both ends of each siding (D-651).
  These are signals with no turnout, outside the turnout-only rule of 2.3 and 5.2 (Q10); the reference model
  (`choose` refuses a route with no turnout) and the layout module (a location needs a turnout and a leg) need an
  arm location kind, in a later round with the arm design note.
- **Controller backstop scope:** the controller's zone rule (`zone_position`) exists only at a facing signal whose
  zone route leaves by its diverging leg and shares that position with no other route; a beer siding off a second
  turnout (a throat, a back-to-back pair) is not supported until Q11's "route set over me" message or the arm design
  covers it.
- **Layout data:** nothing in the layout data marks a beer zone or a zone arm yet. The generator must take the zone
  block set and the arms from the layout data and set `zone_entrance` on every route whose blocks include a zone
  block, `through_zone_arm` on every route past an arm, entry or exit, and `zone_position` on the entrance location,
  with a test that each such route is set or refused (UNVERIFIED, generator PR; 5.3 item 13).
- **Proof:** the proceed condition at an arm is the dead section in front of it fed and proven for the right train
  (D-653), on a zone node per siding (D-652). It reaches the aspect as need 11 (3.2; `zone_arm` in the reference
  model): the arm proven up and authorised for this route and loco, and the section fed, in a fresh zone frame. An
  arm's position alone is never proof: it stays wherever it was on a power cut or any loss (D-662), so an arm
  reading up can be a stale position, and an arm left up after an e-stop (D-655) is not a proceed condition.
- **Sensing:** a train standing on a dead section draws no current, so its BD20 reads CLEAR. While the section is
  dead its occupancy is unknown and counts as occupied (D-001), so need 5 can be met only by a reading taken with
  the section live. A siding has a dead section at each end (D-651), so how need 5 treats the far one on an entry
  route is open for the arm design note. The stop margin of 3.9 must end before the dead section. Whether a dead
  section counts as a dead district under D-589 PQ-117 (e-stop every loco) is to settle with 4.3 item 2 and
  `cror_layout.district_errors` (5.3 item 13).
- **What the dead section can stop:** it stops a train only if it is longer than the longest loco's pickup span plus
  the distance that loco runs on, on its flywheel or a keep-alive capacitor, at the highest speed that can reach it
  (Slow, for a wrong aspect at a siding's exit). A loco bridging the gap feeds itself from the live side (D-506), and
  cars pushed ahead of a loco pass the arm before the loco loses power. For a train leaving the siding it is a
  barrier only if the section lies between the spot and the exit arm. On the oval the north bypass has about 22
  inches between its turnouts (the layout README); whether two dead sections, the stop margins, the spot and the beer
  train fit in that length has not been checked. All UNVERIFIED until the arm design note fixes the side and the
  length and they are measured (D-506, D-653, 5.3 item 13).
- **Dead section empty before it is fed:** a wrong train that ran onto the dead section, which is the barrier doing
  its job, stands there unseen, and DCC-EX keeps resending its last speed, so feeding the section for the right train
  would move the wrong one. So before the feed closes, a sensor must prove the section empty, and every loco not
  authorised for the zone must be at speed 0 in the CSB1 with any momentum ramp finished (`<l>` shows the target
  speed, not the ramped one). The sensor must need no track current, cover the whole length of the section, read
  occupied when it fails, and see a vehicle that has no tag. An RFID read can show which train is there but not that
  none is, and a single beam sees one point only. No such sensor is chosen; it is for the arm design note
  (UNVERIFIED, 5.3 item 13).
- **Timer:** on the 60 s hardware timer's run-out the timer cuts the section feed and latches, the arm signal goes to
  439, and only a person at the zone resets it, after checking that the arm reads down (D-656, D-662). Under D-662
  the arm stays up on a run-out, so who lowers it before the reset is open for the arm design note. The 60 s runs
  from the raise, and the arm is up before 438 shows, so it must cover everything from the raise until the train is
  through the arm, on entry and on exit: any wait before the train moves or reaches the 438 signal's approach block,
  and the whole creep of the longest beer train, not only the passage at the arm (D-644 measurement; UNVERIFIED, 5.3
  item 13). Whether the raise waits until the train stands in the approach block is for the arm design note.
- **Hand-driven beer runs (D-648):** a Pi Throttle drive may make a beer run under the D-635 cap, and the arm rises
  for it on the same proof as for an automatic run. The drive asks for and holds the route into the zone as in 3.9
  ("Asking for and holding a route"), with the train identified by its RFID reads, and the 438 creep and the stop at
  the spot apply to it. UNVERIFIED until the generator PR and the arm design note.

## Part 4. Where it runs

### 4.1 Decision path (D-320, D-228)

1. **EX-RAIL on the CSB1 chooses every aspect** from inputs 1 to 11, with the table in 3.3. It is the only place a
   proceed aspect can come from. The Python module is the reference model: the tests prove the table, and a later PR
   generates the EX-RAIL code from the layout. Neither the Pi nor KITT LINK sends aspects.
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
- The DV marker, if Q2 picks it, needs a second address: the 29 coded aspects and the 10 Diverging aspects make
  39, more than the 32 values DCC-EX sends. Two packets are not atomic, and a stale or stuck lit marker turns a
  Slow aspect into its Diverging pair (409 into 408, 431 into 428, 435 into 429, 434 into 434A), up to 25 mph
  where 15 mph is meant. So before the marker can be fitted the node needs these rules: the marker is lit only
  while a fresh "lit" packet and a fresh main code whose aspect has a Diverging pair are both held; any change of
  main code darkens it until a new "lit" packet arrives; it is dark at 439; and EX-RAIL sends "dark" before a new
  main code. None of this is in the reference model yet.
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
4. the point position is not proven (moving, unknown, fault, D-413), or the aspect's speed does not fit this
   location: each controller holds, for each of its signals, the speeds its routes use and the position of its own
   points for each (from `cror_layout`). A Clear-family aspect (405 to 415) is a normal-speed route, every other
   proceed aspect a Slow one. So a normal aspect at a siding-leg signal, a Slow aspect at a main-leg signal with no
   Slow route, or points that fit no route at that speed all give 439. A facing signal whose Slow route is straight
   at its own points and diverging at a turnout joined straight to it is allowed exactly where the layout has one.
   At such a throat the controller cannot tell a normal route from a Slow one while its own points are straight,
   so a wrong Clear-family code passes it while the second turnout is diverging; Q11's "route set over me" option
   would close this. This replaces guessing the route from the aspect; it is a design point for the owner (Q12);
5. the code is not in the table, or is an aspect KITT never chooses (Part 3.7), 436 included;
6. the code is 438 and no special instruction names this signal, or the signal is a facing one whose points are not
   diverging (3.6);
7. its points are proven at the zone position (`zone_position`: a facing signal's diverging leg into a beer zone)
   and the code is any other than 438 (D-649, D-669); 3.10 gives the limit of this rule's scope.

Code 0 (Stop sent) also shows 439, with that as its reason. The controller is to report on CAN what each signal
shows and the reason in one frame (3.9); this frame is a requirement, not written firmware. The controller checks an
aspect's speed family, not its next-signal part: it cannot tell 405 from 409 or 411, or 431 from 434 or 435. A wrong
code from EX-RAIL in that part passes the controller and is reported as shown, and since the hand-drive cap takes
the more restrictive of EX-RAIL's decision and that report, both of which come from the same choice, a single
generator or addressing fault can set the cap one step too high (3.9; owner question Q17). The generator PR must
test the code for every signal and route.

**The controller has no need 11 input** (zone arm, 3.2). A wrong 438 sent with the arm unproven, or at a siding's
exit signal any wrong Slow aspect, would be shown if the checks above pass. The dead section at the arm (D-653) is
then the only barrier left, within the limits of 3.10 ("What the dead section can stop"), which are UNVERIFIED, for
a train leaving the siding above all. Generator test to write: `test_zone_arm_routes_stop_without_fresh_proof`
(every route through a zone arm, entry and exit, sends 439 unless the zone frame is fresh and proven).

The keep-alive is to cut the lamp rail in hardware when the controller stops, so that a hung controller is dark,
and dark is Stop (rule 27(a), D-397, D-585 PQ-121). That is conditional on J-1's relay being built and the open
items of 2.2 rule 2 (5.3 item 8). The node's rules are written as a reference in `cror_aspects.node_shows` with tests;
the firmware is not written (the controller board is not final, D-408, and the lamp driver waits for KQ-1).

### 4.4 Refresh, window and track time (UNVERIFIED, bench check)

- DCC-EX sends each accessory packet as a short burst (by the source, four times on the CSB1's ESP32; KITT's notes
  say three) and never refreshes it. A burst is not a heartbeat: EX-RAIL must resend every signal's aspect in a loop
  (an `AUTOSTART` sequence that recomputes each aspect, sends it, waits, and repeats), and send at once on a change.
- Estimated track time: about 8 ms per extended packet, so about 31 ms per aspect burst. The test oval's 12
  locations take about 0.4 s per refresh cycle; the full layout's 42 at most take about 1.3 s.
- Proposed: refresh every 1 s on the test oval (2 s on the full layout), node aspect window 2.5 refresh periods (2.5
  s on the oval, the reference model's default; 5 s on the full layout). The node's own IR and point readings are
  trusted for 0.5 s and its district proof for 1.0 s (`NodeWindow`). A change is sent at once, downgrades first.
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
  live (tested on the oval: every two-district split lists signals). On the oval with the D-440 districts and D-567
  JQ-8 (a) (the curve blocks holding T1 to T4 on the command station's main district, the north and south
  straights on booster districts A1 and A2), all four facing signals (T1F to T4F, 8 routes) lead into a booster
  district, so without a fix no facing move on the oval can be signalled. Each controller needs one more district
  proven. Options (Q9, SAFETY):
  - (a) D-581's fallback: a second DCC-presence input on each such controller. UNVERIFIED (D-527): a second 6N137
    tapped on the other district's bus under the D-412 tap rules, an interrupt pin (D20 or D21, INT0/INT1, are
    free; D18 and D19 are taken by the readers' serial ports), and a second valid-packet decoder (D-589 PQ-116);
    whether NmraDcc runs as two instances is not checked. A new card under D-581.
  - (b) EX-RAIL proves the far district from D-440's CSB1-side district presence detectors (P5-32), and the node
    checks only its own district.
  `cror_layout.district_errors` lists the signals for a given block-to-district map. This affects the D-525
  report's expansion notes (D-569).
- A turnout leg with nothing connected gets no route, so its signal never clears onto undescribed track, and a
  location left with no route is not in the result. A route that would end at such a location is refused, because the
  signal before it would clear toward a stopping point that does not exist: `cror_layout.locations`, and so `load`,
  raises `CrorLayoutError` naming the route and the missing signal. It also refuses a turnout list that leaves out a
  turnout on the track. `cror_layout.incomplete` lists the open legs, the turnouts with no location and no route over
  them, the turnouts left out and each such route, without raising for them. A layout with anything listed must not
  be used for running; `load` does not refuse open legs, so its caller has to check `incomplete`, and no caller
  exists yet (5.3 item 13).
- Every dead-end leg and stub siding a route reaches gets a block end marker (3.3).
- Track that reverses a train's running direction (a balloon, a reversing loop, a wye) is refused by
  `cror_layout.reversing` and `locations` until Q10.
- Not yet covered, for the full layout: block signals between turnouts, the three-turnout wye, and the D-554
  wellness reversing section with its auto-reverser (signal direction and district proof across the polarity
  change). D-305 (SAFETY) puts "all block signals" on the turnout controllers, but with three heads everywhere a
  turnout Mega has no lamp pin left (2.4), and at full size many blocks are metres from any turnout (PA-39: about
  7.6 m with no turnout). So block signals need another driver (a shift register or a KQ-1 option) or block nodes
  on CAN, which conflicts with D-305 as worded. Owner question Q10 (MAJOR).
- The beer sidings get SI-1 to SI-3 at their signals.

### 5.3 What is UNVERIFIED

1. Part 1 was checked against notes in KITT's own words from the Transport Canada PDF, and reviewed against the
   text, not by this session reading the PDF itself (its site's browser check blocked this session). Open: whether
   the yellow lamps of 425A flash (the code assumes they do; KITT never uses 425A).
2. (closed: the triangle plate is the "L" plate for Limited.)
3. (closed: the CROR gives no flash rate; Q3 sets KITT's.)
4. The DCC-EX burst count, packet track time and queue delay (4.4); measured on the bench only, after D-215.
5. That the replacement CSB1 runs DCC-EX 5.2.35 or later (H3).
6. That NmraDcc on the controller decodes the extended packets at the addresses chosen (read from source, not
   tested).
7. Lamp pins: 27 lamps per turnout fit on plain Mega pins with none spare, and only off D13, D20 and D21, with the
   J-15 serial readers or their SPI equivalent (2.4); the reader resets and a DV lamp do not fit without another
   driver (item K, D-525).
8. Fail-dark (2.2 rule 2): the TBD62083 pull-down value against the Mega pin's leakage, J-1's timer part, the
   G2R-2 relay on the BOM and order list in place of the 2N7000, the bench checks (a) 1 to 3, and the residual risk
   of a welded relay contact leaving a hung controller lit.
9. (closed: the Transport Canada pictures show 437's two-head form staggered and 439's in line.)
10. EX-RAIL latches (DCC-EX 5.6.6): a latched id reads true whatever its sign, so `AT(-id)` cannot wait for a latch
    to clear and every wait on a latch going off is a polled `IFNOT` whose loop period counts in the margin; an id
    that is not latched reads the real pin of the same number, so latch ids must be numbers with no pin or HAL
    device behind them, checked by a generator test (pin ranges on the CSB1 build UNVERIFIED). Capacity: latches and
    reservations share one 256-entry flag array, and a next-signal aspect per signal is not a latch. How input 9 is
    held per signal, and the flag count for the full layout, are open until the generator PR.
11. The progression window of 3.1: how long the signal behind can show 405 or 409 after the next signal drops to
    439 on its own controller's checks (CAN report, Pi relay, input 9 staleness, refresh); to measure on the bench.
12. The turnouts another controller leads over (3.5): protected by EX-RAIL's reservation only (Q11).
13. Movement gated on signals (3.9, 3.10). Nothing of it is built, and each of these is open:
    - **Movement:** EX-RAIL waiting on a per-signal state and on the controller's report, and the report latch
      expiring on its own; the reaction delay (P5-123) and the stopping distance with momentum (P5-34) against each
      approach block; the window in which a signal can drop within a train's stopping distance.
    - **Beams:** the order of foul beam, block gap and clearance point on each leg, measured on the oval (3.9); where
      each foul beam sits against its signals, how many beams a turnout needs and how they read the
      gaps between cars; beam-to-joint distance against loco length.
    - **Points held (3.5):** the four proofs before every EX-RAIL throw, as expiring latches that fail to "no throw";
      the Pi's "standing short" and "gone" reports for each train and each turnout, how far their counts can be
      trusted, and the count set again at a stop beam; each train's length and drawing axles, recorded before it
      runs; the bench time a block must read clear, against a dirty rail or a dead frog; the reports withdrawn before
      any start, and no start during a throw; the route taken back, remembered until its train is accounted for; how
      many latches the reports for each train and turnout need (item 10); the Pi naming every train in a facing
      signal's block before that signal clears; what EX-RAIL assumes after a restart; a person's release, when it
      lapses, its EX-RAIL sequence and its packet to the node; on the node, the memory of a foul, the reading of the
      blocks over the points and the held refusal after a restart (firmware not written); a hand throw that does not
      go through EX-RAIL (Q5).
    - **Passing a signal:** a stop that stands until a person clears it, and how a train stopped partly past a signal
      is taken on; the limit on total standing time within one pending pass; the largest and least distance counts
      from the last start (calibration, momentum, wheel slip, the places a train may have stopped), kept on the Pi
      and latched to EX-RAIL, and whether the turnout length leaves room for the least one; a stalled train and an
      overdue foul; a second event that is not the train's; the IR and BD20 events sent on change, their worst
      latencies and the bounds that include them; the reason sent with each aspect in one frame (firmware not
      written).
    - **Trailing signals:** the pass order, the joint-to-beam bound, the latency allowance when the IR report comes
      first, and an overrun from the other leg; a train the speed rule stops before it reaches the beam (T1M with
      T4F at 439, T2S with T3F at 439).
    - **Direction:** how one loco holds the routes of both signals of a restrictive pair at once (needs 1, 7 and 8);
      the proof from RFID read order, a new loco's typed confirmation, the logged lift entry, the stop long enough to
      lift a loco, and the expected read by distance count; which blocks hold one train (tracked, not sensed). Open
      design point: in a curve block on the oval the restrictive pair includes T3F or T4F at 439 (D-323), so a train
      whose proof has ended there gets zero and cannot leave by itself; and a beer train that has stood at its spot
      is held by the signal at the other end of the siding (3.9).
    - **Stop points:** supervised stop beams, how a beam is tested each pass, their margin to the signal and the
      distance count that stops a train a beam missed; the room past a beer spot for that count; the longest train
      that clears each turnout; the drive process stopping a hand drive at the spot; the stop-point sensors (D-635
      (a), later).
    - **Hand drives and the Pi:** how a Pi Throttle drive asks for and holds a route (START with no cab), the
      drive-process test, and the per-route reservation sequence; what `KILL ALL` in the present stop sequences does
      to the aspect loop and the Pi-alive task, and how they start again; how the Pi learns EX-RAIL's decision;
      D-441's CSB1-side stop for a stopped Pi, not built or bench-proven; keeping the CSB1 console, WiFi, Ethernet,
      extra serial ports and Bluetooth serial out (Q13).
    - **Beer zones (3.10):** the zone arm proof frame (need 11) and its generator test; the zone and arm data in the
      layout, checked with `cror_layout.incomplete` before any use; the arm location kind; the hand-driven beer run
      (D-648); the dead section's length and side against pickup span, run-on and pushed cars; whether they, the stop
      margins and the beer train fit the oval's north bypass; whether an unpowered servo holds the arm in place; the
      sensor that proves a dead section empty before it is fed; need 5 and the far-end dead section; a dead section
      against D-589 PQ-117; the 60 s timer against the longest beer train's creep (D-644), and who lowers the arm
      before a reset.

### 5.4 Waiting on the D-525 report or on hardware

- Lamp driver, pins and currents (item K, KQ-1).
- Controller board (D-408 not final).
- The address plan (P5-128) and the CSB1 firmware version (H3).
- Bench checks: packet bursts, track time, node window, lamp flashing, keep-alive lamp rail (PA-3).
- The EX-RAIL generator, once the address plan and H3 are settled.
- Printing and fitting the masts (the CAD on main under `hardware/3d/turnout-signal/` has the one-head and
  stacked heads; a three-head mast is a new print).

### 5.5 Questions for the owner

Each card also offers "Wait for stakeholder report" (D-526).

1. **Q1 (MAJOR), lamps per location.** (a) Three heads of three lamps at every location: 27 lamps per turnout, so
   every location can show every colour-light lamp pattern of Part 1 (the plates are Q2); 15 more lamp outputs per
   controller, all 15 usable free Mega pins (only with the J-15 serial readers), 4 TBD62083APG per controller, no
   room for the optional reader resets or a DV lamp. (b) The D-396 count: a two-head facing signal, a one-head
   main-leg signal with an A plate and a plateless one-lamp short-mast siding-leg signal, 12 lamps per turnout;
   every aspect the logic uses is shown except 434 (shown as 435) and 409 at the main-leg signal (shown as 411),
   both more restrictive, and a main-leg signal's Slow route (none on the oval) is never signalled; 18 pins spare.
   Advice: (a) if D-245's wording stands, (b) if "every aspect KITT uses" is enough. Goes to the D-525 report with
   KQ-1.
2. **Q2 (MAJOR), Diverging family.** (a) Use the Slow aspects for diverging routes, with no DV plate or marker.
   (b) Fixed DV plates, on locations that only ever show the Diverging family (the standard CROR way). (c) A lit DV
   marker, a KITT special-instruction aspect under rule 404, not the CROR plate; it needs the node rules of 4.2
   first and a second address per location. Advice: (a). Under (a) the Diverging family and 437 are never shown on
   KITT's signals, which departs from D-245's wording; please confirm the reading "every aspect KITT uses".
3. **Q3, flash rate.** The CROR sets no flash rate; KITT's is 1 s on, 1 s off, all lamps on one controller in step.
4. **Q4, Slow step.** The speed step for Slow, set on the bench below the normal step.
5. **Q5 (SAFETY), when points near a train may move.** The command station throws a turnout only when it is proven
   that no train is on or about to reach its points; otherwise a person has to look first (3.5). Four parts:
   - **The time.** Confirm 30 s after a cleared signal drops as the least wait before its points may move. The wait
     is only added to the other proofs; it never frees points by itself.
   - **Trusting the distance count.** A train that ran past a signal at 439 and stopped just before the points is
     seen by no sensor on the oval. Only the Pi's count of how far it can have run shows that it may be there. If it
     ran farther than the largest count, the command station can move the points under it. Only the stop-point
     sensors of D-635 (a) close that. Confirm that the count is accepted until then.
   - **A hand throw at the Pi's screen** (D-548) goes straight to the turnout today, past all of these proofs, and
     the turnout's own controller cannot see such a train. It could move the points under a train that overran a
     signal, or in front of one that has entered past T1M or T2M and stopped before the beam, which is the usual stop
     there while D-323 holds. The controller makes such a throw wait 30 s after a signal drops, and not at all at a
     signal that never cleared. Choose: (a) accept this, with the operator looking at the points before each hand
     throw; (b) every throw from the Pi's screen goes through the command station's own proofs and is refused when
     they fail, unless the person confirms having looked, which is logged; or (c) as (b), and the count is not
     trusted either: near any train a person looks every time. Advice: (b).
   - **What it costs.** After every power-up or restart, a turnout in a curve block with a train in it cannot be
     thrown until the train has left or a person has looked, and after a power-up or a restart of the command station
     the train cannot leave either until a person has. In normal running a turnout waits for a train coming toward it
     to stop, and one bad reading of the beam while a train waits there needs a person. Confirm that this is
     accepted.
6. **Q6 (SAFETY), until commissioned.** Every input is unknown until the sensors are commissioned, so every signal
   shows 439, and laps stay refused anyway (D-302, D-323). Confirm that the lamps may be fitted and show 439 before
   then, once D-215 is met, J-1's keep-alive relay is built and bench checks (a) 1 to 3 have passed, with the
   owner's yes in that session for the power-on.
7. **Q7 (SAFETY), supervised moves under D-626.** During the supervised drive (D-317) and the supervised lap (D-315)
   every signal on the route shows 439, and under D-626 the train would have to stop at each one. Choose: (a) the
   named exceptions are suspended while the signals are in force (3.9), until signals can clear on sensor inputs; or
   (b) the owner amends D-626 or the exceptions for these moves. No option may show a proceed aspect on typed
   checks.
8. **Q8 (SAFETY), Pi offline.** Reservations held when the Pi goes offline stay held, and no turnout is thrown, until
   the Pi is back and a person releases them.
9. **Q9 (SAFETY), D-581.** With signals on every turnout leg, D-581 (b) cannot be met on a layout with more than
   one district; on the oval all four facing signals lead into a booster district (5.2). Choose (a) a second
   DCC-presence input on each controller that needs it (UNVERIFIED; a new card), or (b) EX-RAIL proves the far
   district from D-440's CSB1-side district detectors, or another answer.
10. **Q10 (MAJOR), full-layout signals.** Block signals between turnouts, the wye, the reversing section and rule
    440: design them with the full-layout track plan. Block signals cannot go on the turnout Megas' plain pins
    (5.2), which conflicts with D-305 as worded.
11. **Q11 (SAFETY), turnouts another controller leads over.** For a route's overlap turnouts and the second turnout
    of a crossover or back-to-back pair (3.5): accept EX-RAIL's reservation alone, or also have that turnout's
    controller refuse throws while a signal leads over it and let the signal's controller lower the aspect on that
    turnout's IR or points (it would need the aspect or a "route set over me" message). That message would also
    let a throat's controller tell a normal route from a Slow one (4.3 item 4).
12. **Q12 (SAFETY), node check by location.** The controller refuses an aspect whose speed does not fit the
    location's routes, 438 where no special instruction names the signal or, at a facing signal, its points are not
    diverging, and any code but 438 where its points are proven set into a beer zone (4.3 items 4, 6 and 7). It does
    not check need 11 (the zone arm): there the dead section is the only barrier, and what it can stop is
    UNVERIFIED (4.3, 3.10). Confirm.
13. **Q13 (SAFETY), keeping other hand throttles out, and when D-635 starts.** D-635 decides hand driving only from
    the Pi's Throttle while the signals are lit. Still open: how the CSB1 console, WiFi, Ethernet, extra serial ports
    and Bluetooth serial are kept out on the CSB1 as built (UNVERIFIED); and please confirm that "lit" starts with
    the first lamp lit, so that from then until the sensors are commissioned no hand drive can move (3.9).
14. **Q14, decided (D-635).** The hand-drive cap is the Pi drive process refusing a speed above the block's cap
    (3.9); stop-point sensors follow on the full layout. Still open, for the owner: the stop margin rule inside the
    approach block (3.9), set against P5-123 (reaction) and P5-34 (stopping and slowing distance).
15. **Q15, decided (D-670, owner card Q-231).** What the command station does when the Pi stops is a requirement
    whether or not the signals are lit. D-441's CSB1-side Pi-alive expiry covers every motion the Pi commands or
    holds, at all times; until it is built and bench-proven, CLAUDE.md's rule stands, with the supervised D-317
    drive on the test oval as the only accepted gap (3.9). D-626 is unchanged (D-671).
16. **Q16, decided (D-669, owner card Q-232).** "Only 439 or 438" (D-649) applies per route: only to the route into
    the zone siding, and the facing signal shows its normal aspects on its other routes. Only the beer train may
    enter a zone siding, so with D-323 the oval has no siding left for a meet (3.10).
17. **Q17 (SAFETY), one fault behind the hand cap.** EX-RAIL's decision and the controller's report both come from
    the same choice, so a single generator or addressing fault can set the hand cap one step too high (4.3). Choose:
    (a) accept this, with the generator test of every signal and route as the guard; or (b) add an independent third
    source for the cap: the Pi runs `choose` itself from the sensor reports and can only lower the cap. (b) catches
    such a fault, but the Pi must then hold the layout, routes and reservations as well, any disagreement slows or
    stops a good train, and it covers the hand cap only, not EX-RAIL's own gate.
18. **Q18 (SAFETY), the gaps in how KITT knows a train has passed a signal.** Until the stop-point sensors of D-635
    (a) exist, KITT infers a pass from the foul beam, the block detector and a distance count (3.9). In these cases a
    train can go past a signal at 439. In the first two it creeps toward points that something else is fouling:
    something else fouls the beam once the train could have reached it; or a train stalls or runs slower than its
    calibration, and something else fouls the beam. In the next two it can run on at the next signal's speed onto
    fouled or occupied track: the second event of a pass comes from something else; or, at a trailing signal,
    something else occupies the block or a train on the other leg overruns. In the last, a signal drops within the
    train's stopping distance, and the train can stop past it, on or near points that are fouled or not lined, or on
    occupied track. "Never enter an occupied block" is the owner's rule, so this design cannot accept them itself.
    Choose: (a) accept these cases until the D-635 (a) sensors, as a named exception; or (b) automatic moves past a
    signal wait for those sensors, and only hand drives with a person watching run before then, with the same cases
    accepted for them. D-635 (a) places the sensors on the full layout, so (b) needs them on the oval too before
    automatic moves there. The last case stays under either answer, since no sensor shortens the stopping distance.
    Advice: (b).
