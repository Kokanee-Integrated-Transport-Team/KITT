# Wellness room wall hatches: command, interlock, obstruction, power loss and a test oval stand-in

> **Status, 2026-12-25 (revision 8): the motorized hatch design for Phase 1, not yet approved to build.**
> Nothing here is built, bought, powered or cut. This revision is a short update after Ron's answer on this PR
> (comment 8075238885, `review/hatches-2026-12-25/review-of-pr-267.md` on `coordination`). The body below is
> revision 7; a new pull request rewrites it as the only hatch design, with opening sizes, forces with numbers,
> drawings and a bench test plan. What has changed since revision 7:
> - **Phase 1.** The hatches are in Phase 1, the wellness room loop (D-733, which replaces the order of D-712).
> - **Motors from the start** (D-795, confirming L6 of D-522). The hand-pulled first version is dropped, and this
>   note leads for the hatch: opening, panel, frame, forces, drawings and hatch tests. Ron's lift and hatch design
>   and stop design (`review/lift-and-hatch-design-2026-12-25.md`, `review/emergency-stop-design-2026-12-25.md`)
>   keep the wiring, relay and pin names, stops and resets. No motor runs before the bench emergency stop is built
>   and tested (D-756).
> - **Walls not fire-rated.** The host confirmed that the wellness room walls are not fire-rated (D-792). Section 2.9
>   is closed on that point.
> - **Reset stage (proposed).** Ron proposes a bought safety relay in place of the KR, KM and TE reset stage of 2.7
>   item 2. No more work is done on that stage; it stays in the body as the fallback until the owners decide. The
>   safety relay type is not chosen.
> - **Hatch 2 takes two tracks (proposed).** About 95 mm (3 3/4 in) apart at the panel, with the turnout moved
>   0.17 m (7 in) towards B (estimates). The tracks keep spreading inside the wall. Section 1's "one track" is out
>   of date.
> - **Approach beams (D-702 (3), proposed).** No separate task for now: in Phase 1 all track is dead while a hatch is
>   not proven open, and that stops a pushed train too. The owners still have to agree.
> - **People in the room while trains run** (D-751). A shut hatch stops the trains; people do not. See the hand
>   protection note in 2.2.
> - **Headroom at hatch 1.** The track supports draft (PR #289, not measured) puts the beam 25 mm (1 in) lower than
>   the records: rail to beam 291 mm, not 316. The two headroom cases of section 1 become about **191 or 291 mm**
>   (7 1/2 or 11 1/2 in).
> - **Car outline.** A loaded car is about 66 mm (2 5/8 in) wide and 80 mm (3 1/8 in) high with the can on its side
>   (D-671 (3); estimate until measured, D-644).
> - **Force condition 4** now counts friction in the push needed to open a shut panel (section 3 item 3).

## Wall openings, both hatches (design, 2026-12-25; every size an estimate)

This section is step 2 of Ron's list on PR #267 (comment 8075238885): the wall openings, which are urgent because
the wellness room walls are not built yet (track supports draft, PR #289). **Every size here is an estimate (E):
nothing is measured on site.** The openings must be agreed with riley316, who has the mechanics and reviews the
wall openings himself (D-536); nothing here records his agreement. Nothing is cut, framed, bought or powered before
the owners approve it.

Drawings, one per hatch, each with both wall faces, a plan section and a section through the track:
- [HW-1, hatch 1](wall-hatches/HW-1-hatch-1-opening.svg): north wall (W1), under beam 8, one track.
- [HW-2, hatch 2](wall-hatches/HW-2-hatch-2-opening.svg): south wall, two tracks after the turnout.
- Made by [make_openings.py](wall-hatches/make_openings.py) (needs matplotlib); the sizes are set at its foot.

**What the sizes are based on (E):**

| Input | Value | Source |
|---|---|---|
| Wall | 3-5/8 in (92.1 mm) steel stud at 16 in (406 mm), 1/2 in board each side: 117.5 mm; not fire-rated | #190; D-546 (5); D-792 |
| Heights | Rail 2300, deck top 2285, deck underside 2267 above the floor | Track supports draft (PR #289), "Height stack" |
| Widest car | The can car: a 66 mm (2 5/8 in) can lying on its side, axis along the track, about 80 mm (3 1/8 in) above the rail; deck 13 mm above the rail | D-671 (3); rolling stock draft on `coordination`; to be measured (D-644) |
| Longest car | An 85 ft passenger car (PASS-01, D-704, D-710): about 0.30 m long, truck centres about 0.21 m, body about 37 mm wide (prototype figures scaled, E) | D-704; D-710 |
| Smallest curve near a hatch | 0.46 m (18 in), the smallest the makers allow for these cars (E) | Rolling stock draft |
| Clear height | 100 mm (4 in) above the rail | Ron's start value |
| Finger gap | At least 25 mm between the car outline and the frame | ISO 13854 (section 2.2) |
| Overlap | The open panel parks 75 mm (3 in) beyond the opening edge | Ron's start value (review of PR #267) |
| Hatch 2 tracks | About 95 mm (3 3/4 in) apart at the panel, 120 to 200 mm at the other face, crossing on a slant; turnout moved 0.17 m (7 in) towards B | Ron's comment; turning design section 3 (E) |

**Overhang of the longest car (E).** On a curve of radius R a car with truck centres L and body length B swings in
at its middle by (L/2)² / 2R and out at its ends by ((B/2)² - (L/2)²) / 2R. At R = 0.46 m the 85 ft car swings in
about 12 mm and out about 12 mm, so its half-width becomes about 18 + 12 = 30 mm. The can lies between the can
car's trucks (0.14 m apart, E), so it swings in only, about 5 mm: half-width 33 + 6 = 39 mm, rounded up. **The can
car governs the width** at both hatches.

**Sizes (E):**

| | Hatch 1 (HW-1) | Hatch 2 (HW-2) |
|---|---|---|
| Tracks | One, straight (PR #289) | Two, diverging from the turnout inside the room |
| Clear opening at the panel, width | **125 mm (5 in)** = 66 + 29.5 each side; if a curve comes within a car length of the wall, 130 mm (2 x 39 + 26 each side) | **250 mm (10 in)** = 95 + 2 x 39 + 38.5 each side |
| Clear opening, height | **133 mm (5 1/4 in)**, from the deck underside (2267) to 100 above the rail (2400) | Same |
| Rough opening in the wall (framed) | **150 x 143 mm (6 x 5 5/8 in)**, sill 2262, head 2405 | **350 x 143 mm (14 x 5 5/8 in)**: 200 + 2 x 39 + 36 each side, for the spread through the wall |
| Panel | 165 mm (6 1/2 in) wide, laps the opening 20 mm each side | 290 mm (11 3/8 in) wide |
| Side room for the open panel | About 260 mm beyond the opening edge: 75 overlap + 165 panel + 20 jamb | About 385 mm: 75 + 290 + 20 |
| Frame on the room face, along the wall | **About 465 mm (18 1/4 in)**, including about 60 mm for the drive, clutch and spring (riley316) | **About 715 mm (28 in)** |
| Clear above the frame | 191 mm to the beam at the haunch, 291 elsewhere (PR #289, E): 51 mm spare above a 40 mm top guide at the haunch | Not known: site list |

**Framing, studs and backing (E).** The walls are not built, so each opening is framed when the wall is, not cut
later: a stud on each side of the rough opening (the stud layout shifted to suit, rather than a stud cut), steel
track as sill and head, and backing between the studs from 2100 to 2500 above the floor across the whole frame
length plus one stud bay, on the face that carries the frame (PR #289 asks for the same band for its fallback
brackets). D-542 keeps backing out of the fit-out scope, so the owners would have to change it for these two
openings (Ron's open point). The frame sits on the **room face**, where the panel runs; the other face gets a 20 mm
trim round the rough opening. Which side of each opening the panel parks on is set on site, clear of the track,
the bypass turnout at hatch 1 and anything in the wall.

**Cable sleeves (E).** Three sleeves through the wall below the sill, inside the stud bay, as Ron's lift and hatch
design 4.3 names them: **T** (track, 25 mm (1 in) trade size), **L** (12 V, 24 V, stops and alarm, 32 mm
(1 1/4 in)) and **D** (data, 25 mm). T at least 50 mm from the others; no 120 V in any. Nothing passes through the
moving panel. The sleeve sizes are this note's estimate from the cables Ron lists (W2, W4, W8, W9, W30, W71, W80).

**Not settled by this section:**
- **What carries the track through the wall, and how the panel passes the rails.** The drawings leave the 133 mm
  clear height from the deck underside for it. The shelf stops 20 mm before the frame and the trim (PR #289), and
  the panel's plane crosses the rails. This is step 5 (drawings of the motorized hatch, with riley316).
- **Hatch 2's real track geometry.** The drawing takes the two legs as straight from a point 270 mm inside the
  room, which gives about 145 mm at the other face; the rough opening covers Ron's 200 mm. If the turnout or the
  curves change, the rough opening is checked again.
- **The bypass turnout about 0.2 m from hatch 1** (PR #289) must be clear of the frame and the parked panel.
- **The site checks** (studs, pipes and wires at each opening, clear height above the rail, where the track
  crosses) go on the track supports site list, section 8 of PR #289, by that task.
- **Heights of locomotives and other cars** are taken as under the can car's 80 mm; to be measured with the train
  outline (D-644).

Task `R-wall-hatch` (issue #253, packet `family/R-wall-hatch.md` on `coordination`, D-502). SAFETY research and
design note. **Nothing here is built, bought, powered or cut** (D-215 as amended by D-451, D-481). Ron reviews;
the owner decides. This note feeds the owner's questions Q-155 (command and interlock path) and Q-156
(obstruction, power loss, test oval stand-in). **Revision 7** answers Ron's review of revision 6 at da8cafc
(`review/pr267-review-da8cafc-2026-12-24.md` on `coordination`; N267-10 to N267-14). Revision 6 answered the
review of f44dc78 (`review/pr267-review-f44dc78-2026-12-24.md`; N267-4 to N267-9). Revision 5 answered the review
of 387489b (the "#267 at 387489b" section of `review/pr267-review-2026-12-23.md`; N267-1 to N267-3), and
revision 4 the re-check of revision 3 at 996fee4 (the "Revision 3 at 996fee4" section of the same file; S267-D-1
to D-5 and S267-P-1 to P-10). Finding ids are quoted where each is answered. Revision 3's answers to the earlier ids (R267-D-01 to
D-16, R267-P1 to P13, R267-V1 to V3) are kept where they still apply.

How to read it. **Source** means a decision, issue, repo file, review record or published standard says it.
**Reasoning** means it is this note's own inference or proposal and needs the owner's decision or a measurement.
**UNVERIFIED** (D-527) marks a hardware fact or part that has not been checked against its datasheet or the part
itself; section 6 lists each with the check it needs. Decision numbers are from `decisions.md` on `coordination`
as read on 2026-12-24 UTC (up to D-680; D-673 to D-680 do not touch the hatches; D-701, D-702 and D-712 also read,
below). "Audit" means the physical connection audit in `system-review.md` on
`coordination`. Rev H facts marked "(Rev H, per Ron's re-check)" were read by Ron's reviewers in PR #160 at
a6d956c (`revH/README.md`, `revH/pcb/board.py`) and in the audit rows they cite; this note did not re-read the
board files.

**Phase.** The full-size layout has three phases; the hatches belong to Phase 1, the wellness room loop (D-733,
which replaces the order of D-712).

**Two-way running (D-701, D-702), not yet designed here.** D-701 has every part of the layout, hatches included,
driven by trains in either direction; going the other way means the train runs in reverse with the cars leading,
and D-702 (1) stages that one loco at a time after its recorded test. This note's train hold was written for the
loco reaching the hatch first, so until the points below are designed it is **not** the hatch train-hold design
under D-701:
- Section 3 item 10's rule "no propelling through a hatch" conflicts with D-701 and is withdrawn as a rule.
- The cut-out length and t_d (section 3 items 4 and 8, S2, S9) assume the loco reaches the dead section first. A
  pushed train's front reaches the hatch up to a train length before its loco reaches the dead rails, so K4 alone
  does not stop it.
- D-702 (3) answers that with a break beam on each side of each hatch that sees the front of a train whatever
  leads and cuts the whole approach section when the hatch is not proven open, and with resistive wheelsets on
  all cars. Rev H has no free input (2.6), so the beams would have to act in hardware on their own approach relays
  beside K4a and K4b, with their own reset rule. Ron answered (2026-12-25): no separate task for now; in Phase 1
  all track is dead while a hatch is not proven open, which stops a pushed train too (owners to agree).
- The tests and the stand-in (2.8) cover one side and the loco leading; each S test needs both sides, and a
  cars-leading case once a loco is approved for reverse (D-702 (1)).
- D-699 (a proposal) and D-703 (reversing section) are not applied: if D-699 is agreed, the reverser parts of this
  note (2.8, section 3 item 9, question 11, K4's rating against a reverser) fall away.

## 1. What is known

| Item | Value | Source |
|---|---|---|
| Count and job | Two hatches, one where the track enters and one where it leaves the wellness room; each closes its wall opening for privacy and sound and lifts when a train comes | #190; L6 confirmed by D-522 |
| Required behaviour | A motor, proof of OPEN and of CLOSED, an interlock so a train does not enter before OPEN is proven and the hatch never closes on a train; power-loss and fault state to be decided | #190; basis of design (BOD) 6.1 |
| Passive safe state | Every machine has a passive safe state, proven under rated load with 24 V removed. **D-671 (2) amends the timing**: not required before a bench motor run, but required before connecting to the Pi and before integrated live testing. The hatches are not named; whether D-540 as amended covers them is for the host and owner, and Ron raises it. This note uses a stricter order of its own for the hatches (section 4) | D-540 as amended by D-671 (2); Ron's re-check |
| Wall | 3-5/8 in steel stud at 16 in, 1/2 in gypsum each side, batt insulation, full height to the underside of slab; **not rated**. Thickness about 117.5 mm ((3.625 + 1) x 25.4) | #190; layout study table at line 119; D-546 (5) |
| Route | Combined route revision 2: the wellness route leaves the north straight at T-L, runs up through the lounge, through hatch 1, the room and hatch 2, into the east leg at T-E. It is a **reversing section with an auto-reverser**: insulated gaps just north of T-L and **between hatch 2 and T-E**, about 34 ft (10.4 m; the study writes 10.5 m) between them. A train may run through it in either direction. No reversing hardware is fixed until the D-525 report | D-549, D-554; layout study 6.3b (lines 559-575); D-577 |
| Hatch 1 | In W1 under the grid 8 beam, within about 0.75 ft of the pier face: about 216 mm above the rail for leaf, frame and motor, less at the haunch. The study gives about 316 mm elsewhere with no reason for the difference | Layout study (hatch 1 note); audit L-87 (line 1518) |
| Hatch 2 | In the wellness south wall. Revision 2 puts the station sidings on the east leg, which suggests one track through hatch 2; not confirmed against Figure 8 | Layout study 6.3b; Ron's review, "Not checked" |
| Height | Rail at about 2.30 m; a wall opening near the ceiling is acceptable if riley316 reviews it; headroom is evaluated after the site measurements | D-523; D-536; D-600 |
| riley316's hatch concepts | A lead-screw slab that lifts 95 mm and needs 220 mm above the rail, holding with power off (#173 comment 7936992884 item 5); a low-headroom slab that closes by its own weight and holds open with power off (#173 comment 7939025114 item 4) | Audit P-47 (line 1388) and line 2667 |
| Wall backing | Not in the fit-out scope; frames are surface-mounted if the walls close first | D-542 |
| E-stop | An e-stop at every station, hatches named, removing that station's motor power directly; none through the Pi; one inside the wellness room (ES5); ES3 and ES4 at the hatches | D-509; D-518; audit line 2680 |
| Cables | No cable route into the wellness room exists; cables cannot run through a moving leaf. Ron's advice for PAQ-8 was (a): through the fixed hatch frames, boards outside the room. The owner parked PAQ-6 and PAQ-8 for the D-525 report | Audit PA-38 (line 1702), PAQ-8 (line 1873); Q-184 |
| Link length | Hatch 1 is 8.6 m and hatch 2 7.7 m from a print-area Pi by track route, beyond one USB segment | Audit L-20, PA-16 |
| Opening size | Set by the train outline with a can. **The can lies on its side on the car, axis along the track** (D-671 (3)); riley316's 45 x 80 mm outline (D-511 (3)) is narrower than a 66 mm can on its side and must be widened. The outline is to be measured by the owner | D-644, D-664, D-671 (3); layout study line 722 (UNVERIFIED until measured) |
| Hand driving | While the trackside signals are lit, a train is driven by hand only from the Pi's Throttle, not the CSB1 console or another hand throttle; how the others are kept out is not designed yet (UNVERIFIED) | D-626, D-635 |
| When the hatches cycle | Whether the wellness room is on every lap or on routed runs only waits for the D-525 report | D-532 (2) |

## 2. Answers to the packet's nine questions

### 2.1 Command and interlock path (Q-155)

| Path | Covers | Does not cover | Source |
|---|---|---|---|
| A. Through the Pi: the hatch board reports OPEN/CLOSED to the Pi; the Pi starts no leg through the hatch until OPEN is proven and fresh, and refuses CLOSE while the path is reserved, occupied or unknown | Automated runs | A train driven from the CSB1 console or a route started by hand there; a leg already running when OPEN is lost | D-425 (the leg gate covers automated runs only); BOD 6.3; Ron's BOD check MAJOR 2 |
| B. A CSB1 input per hatch, checked by every leg route in EX-RAIL | Every route, whoever started it, Pi online or offline | Hand-throttle driving from the console. **And no CSB1 pin is free for it today**: with the 8874 shield all ten header pins are taken; without it about five are free and already contested by the stop beams (BC-301 needs 6 to 8). The CSB1 header is 3.3 V, not 5 V tolerant | D-511 (4) ("covers routes, not hand-throttle driving"); `docs/beer-delivery-runs.md:253-255`; audit line 1566 and BC-301 (line 2801) |
| C. Both | Automated runs and console routes | Hand-throttle driving, as B; B's pin problem | BOD 6.3; Ron advises C (Q-155) |
| D. A track cut-out on the section before each hatch, its relay closed only while the hatch is proven OPEN | Any loco however driven, Pi online or offline, debug mode included; needs no CSB1 pin | Momentum, keep-alive, a loco bridging the gap, and a stored speed when power returns (section 2.7); needs a section at least as long as the worst-case stopping distance (section 3 item 9) | D-506 (the elevator loading spot's cut-out, same pattern); D-257 (the track lift's series relay, allowed as an interlock: it can only cut what the CSB1 supplies; a hatch relay needs the same ruling); audit line 2815 (a cut-out needs no CSB1 pin) |
| E. A CSB1-side EX-RAIL handler that powers off the district when the block before a hatch reads occupied while the hatch is not OPEN | Any loco, Pi offline | It is software on the CSB1 (D-228, D-001), needs the OPEN state at the CSB1 (B's pin problem), and the BD20 cannot see a loco in a dead section | Ron's review hazard-10 (suggested as a weaker alternative) |

**Finding.** Sourced: options A, B and C do not stop a train driven by hand from the console (D-425, D-511 (4),
Ron's BOD check). D-626 and D-635 now allow hand driving only from the Pi's Throttle while the signals are lit,
and the Pi's Throttle could refuse a move toward a hatch that is not OPEN. That rule reduces console driving, but
it is a rule, not an interlock: nothing yet physically keeps the console or another throttle out (D-635,
UNVERIFIED). **Reasoning:** the only hardware means found here that stops any loco is D, a cut of track power
ahead of the hatch; E is a weaker software alternative. A track wiring change needs its own design and the
owner's approval (D-506).

**Who commands the motor (reasoning on sources).** `CLAUDE.md` says Pi services "never actuate motors or servos
directly"; a Pi-commanded station board needs its own SAFETY decision, as the elevator got D-265 and the fridge
D-437 (Ron's BOD check MINOR 2). The other pattern is a CSB1 command like a turnout (D-228), which meets the same
pin problem as B. In the design in section 3 the safety of a hand and a train does not depend on who sends OPEN
or CLOSE: the close is gated in hardware and the release is passive. This note recommends the Pi path with the
D-265 conditions.

### 2.2 Obstruction while closing (Q-156, question 13)

**Stop where it is, or stop and reopen.** D-413 stops a turnout in place because points that reverse can derail
a train already on them. A hatch is different: a stop in place can hold a hand or a car between the panel and the
frame. D-482 asks, for the unloader, that the plates "release or stop", and says "a stop that only cuts power is
not enough: with power cut a hand can stay trapped"; D-511 (2) then made the unloader's safe state "plates open".
**Reasoning:** no decision names the hatch; applying that reasoning, the hatch must **release, that is stop and
reopen**, for a rising and for a sideways panel alike. D-540 (as amended by D-671) points the same way if it
covers the hatches.

Published standards for powered doors and gates. None covers a model railway hatch; they are used for their
principles, not as compliance claims.

| Standard and scope | What it says (as read) | How it is used here |
|---|---|---|
| US 16 CFR part 1211 (incorporates UL 325); automatic **residential garage door** operators | 1211.7(b)(1)(i): the inherent entrapment system "shall initiate reversal of the door within 2 seconds of contact with the obstruction". 1211.7(b)(7)(i): applies to an operator that measures or monitors the **actual position** of the door (in increments of 1 inch or less, as Ron's re-check read it). 1211.7(b)(8)(i): for an operator that does **not**, reversal when the lower limit is not reached within 30 s of the start of the close. 1211.8(a): an external photoelectric or edge sensor makes the door reverse and return to "the fully open position", with no time in seconds. 1211.8(c): the operator monitors an external device "at least once during each close cycle"; on an open or short circuit in its wiring a closing vertical door opens, and a **horizontally sliding door shall not move** in either direction | (b)(1)(i): reverse on **contact** within 2 s (test H4). (b)(8)(i): source for the close time-out; the hatch has only two end switches, so it is the non-monitoring kind, and 30 s is an upper bound that the hatch's much shorter timer stays under. The end-switch plausibility check is this note's own reasoning, not (b)(7)(i). 1211.8(a): reverse to fully open on a sensor trip (test H3, no time from the source). 1211.8(c): source for checking the curtain and edge every close. For a wiring fault this note chooses **reopen** for both a rising and a sideways panel, on D-482's reasoning, not on 1211.8(c). Read at [16 CFR 1211.7](https://www.law.cornell.edu/cfr/text/16/1211.7) and [1211.8](https://www.law.cornell.edu/cfr/text/16/1211.8) through summarizing fetches; the amendment at 91 FR 68459 (2026-10-30) was not read |
| EN 12453:2017; power operated doors, gates and barriers in reach of persons, **primarily for vehicular use** | The UK HSE describes the force limits as "basically 400 N for crushing and 1400 N for impact", as maxima | An upper bound only; the full table was not read (paid standard) ([HSE bulletin](https://hse.gov.uk/safetybulletins/revision-standards-powered-doors.htm)) |
| ANSI/BHMA A156.19 (2026 edition current); **power assist and low energy power operated swing doors** | 15 lbf (67 N), 1 in from the latch edge, as the force required to prevent a **stopped** door from opening or closing | A holding-force figure, **not** a crush limit, and for swing doors, not sliding or rising panels ([BHMA summary](https://buildershardware.com/ANSI-BHMA-Standards/Hardware-Highlights/A15619-2026-Power-Assist-and-Low-Energy-Power-Operated-Doors)) |
| ISO 13854; **safety of machinery**, minimum gaps to avoid crushing (crushing only) | A gap of at least **25 mm** for a finger and **100 mm** for a hand, wrist or fist | What gap avoids crushing. Read from the 1996 edition's table; the 2017 edition replaced it and was not read ([ISO 13854:1996 sample](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)) |

**Principles taken (reasoning):**

1. Reverse to fully open on a sensor trip (1211.8(a)), and start reversal within 2 s of contact (1211.7(b)(1)(i)).
2. A close time-out (1211.7(b)(8)(i) as the source, far shorter than 30 s) and an end-switch plausibility check
   (this note's reasoning), both enforced also by a hardware timer (section 3).
3. Check the curtain and edge every close and treat a wiring fault as a trip (1211.8(c)).
4. **A closing-force figure of 20 N or less** at the closing edge, over the whole travel. This figure is **this
   note's judgement**: none of the four standards read gives a figure for this case, and no search was made for
   one that does (for example power-window or body-region contact-force limits, UNVERIFIED). The owner sets the
   figure; it is measured with a force gauge (test H2). The holding magnet and the opening spring get their own
   figures (section 3 item 3, force budget).
5. A closing edge cannot keep ISO 13854's 25 mm finger gap, so the force limit, the curtain, the contact edge and
   the release are the protection there, not the gap.

**People in the room while trains run (D-751).** Trains may run with people in the wellness room, so nothing in this
note may assume the room is empty. The panel's protection (curtain on each face, contact edge, 20 N figure, release,
pocket guard) already works with a person at either face, and the person at a switch cannot see a hand on the other
side of the wall, so the 20 N figure must hold on both faces and also when the program or the motor board fails.
**Not covered yet:** a hand reaching into an open opening while a train passes through it. The curtains stop the
panel, not the train. This is for the rewrite and the owners (reasoning).

**How an obstruction is detected** (reasoning, on the sources named):

| Method | Sees | Fails safe? | Verdict |
|---|---|---|---|
| A **light curtain on each wall face** covering the whole area the panel's closing edge sweeps, with self-checking safety outputs (UNVERIFIED that one this small exists) | A hand, car or can anywhere in the swept area, before contact | If it self-checks and its outputs drop on any internal or wiring fault (UNVERIFIED per part); a plain break-beam receiver may read clear on a broken wire (audit PA-9) | **Primary for what is in the sweep before the edge gets there.** It shortens contact; it cannot stop the panel ahead of a fast hand that reaches the edge, where the force limit, the contact edge and the release protect (principle 5; S267-P-10). One beam per face is a line, not a curtain (Ron's review hazard-07) |
| A **monitored contact edge** on the **fixed jamb** that the panel's closing edge meets (a pressure-sensitive safety edge with an end-of-line resistor and its own evaluation unit), whose safety output is in K1 and K2's coil chain (section 3 items 4 and 6) | Contact anywhere along the edge, including what the curtains miss | Yes if its evaluation unit drops on an open or short circuit (UNVERIFIED per part); no firmware involved | **The contact detector** (R267-D-01). UNVERIFIED that an edge and unit this small exist; if none fits, see the fallback below |
| Slip clutch or magnetic coupling in the drive train | Anything, at contact | A part that can seize or be set too tight; no code involved | **The firmware-independent force limit**, checked at every commissioning (test H2). It limits force; it does not detect contact or reverse |
| Stall force of the drive | Anything, at contact | **Not firmware-independent on Rev H**: the TMC2209's phase current is set by its Vref trimmer only because the current firmware never writes its UART; firmware could raise it (audit P-35, PA-50). Below the clutch setting, the clutch slips before the motor stalls | Not a protection; H2 is run at the driver's highest current to show the clutch still limits |
| ~~Firmware stall trip~~ | — | **Not possible on Rev H as made**: the TMC2209's UART is write-only from GP43 through 1 k, no DIAG pin is wired and there is no motor current sense (Rev H, per Ron's re-check). Reading StallGuard back over the UART pin would need a firmware change and a datasheet check (UNVERIFIED) | **Removed** as a layer (R267-D-01) |

**Fallback if no contact edge fits (owner question 8).** Without the edge, contact outside the curtains is limited
only by the clutch force and lasts until the close timer runs out (normal travel time plus a margin), not 2 s.
That does not meet 1211.7(b)(1)(i)'s principle; the owner would have to accept it with the clutch figure, or the
hatch waits for a contact detector.

### 2.3 Power loss (question 15)

| Option | A hand in the opening | A train in or near the opening | Privacy |
|---|---|---|---|
| Stays where it is (lead screw or worm; riley316's first concept) | **Held** if power fails mid-close on it | A hatch stopped part-way blocks the path | Kept |
| **Opens by spring (or counterweight)** | **Released** | Path never blocked by a dead hatch | Lost until power returns |
| Closes by its own weight (riley316's low-headroom concept, as far as the audit's summary goes) | Struck, unless the weight alone is under the force figure | Struck, unless the close is prevented while a train is present | Kept |
| Free to push open by hand | Released by the person, if they can reach | A loco cannot push it | Kept, until pushed |

**Answer:** opens by a spring, and can also be pushed open by hand from either side. Sources: D-540 (as amended by
D-671, if it covers the hatches), D-482 and D-511 (2) by analogy, BOD 6.4; Ron advised "open by spring or weight"
(Q-156). It is the only option that releases a hand and clears the train path on power loss. Both of riley316's
concepts on #173 differ from it (section 5, question 2). The drive must be back-drivable, the spring must beat the
drive's detent, friction and the magnet's residual hold (force budget, section 3 item 3), and the hatch needs power
to stay closed (section 3 item 4 holds it).

### 2.4 What gates CLOSE

A CLOSE is refused unless all of these hold (BOD 6.3, Q-155's wording; D-001, D-249 and D-400 by analogy):

1. No leg through the hatch is reserved or running (Pi run state).
2. The occupancy of the hatch section and the blocks either side reads clear and fresh; unknown counts as
   occupied (D-001, D-213). A dead district or dead cut-out section reads unknown, so CLOSE is refused after a trip.
   **Limits (D-506's design points and reasoning):** a BD20 sees only current-drawing vehicles, so unpowered tail
   cars read clear, and a BD20 upstream of a dead cut-out section cannot see a train in that section. BD20 alone
   does not prove the tail has cleared (section 5, question 7).
3. Both curtains and the contact edge read clear, the curtains have read clear continuously for a set time (longer
   than a coupler gap takes to pass; **a firmware time check, not a proof**: D-001 treats unknown as occupied, so
   this needs the tail proof of item 2 as well), and they passed their check at the start of this close (1211.8(c)).
4. The hatch reads OPEN on both OPEN switches, fresh (section 2.5). The CLOSE request then drops the cut-out
   relays K4 first, and the close starts only once both read at rest and the fixed delay t_d has run (section 3
   item 4); this is a step of the close, not a condition for accepting it (S267-D-4).
5. No e-stop is pressed and the board's STOP line reads run (D-509, D-265).

**In hardware** (section 3 item 4): the curtains' and edge's safety outputs and the e-stop act on the motor supply
directly, and any trip during a close ends that close in hardware and blocks a new one until OPEN is proven again;
items 1, 2 and the time part of 3 are firmware and Pi checks only. A refused or interrupted CLOSE leaves the hatch
OPEN or reopening and is not retried by firmware (D-413 by analogy); the hardware hold-off of section 3 item 4
limits how often a faulty firmware could retry.

### 2.5 Proof of OPEN and CLOSED

- **Two positions, each proven by the panel itself** (BOD 6.2, the D-395 turnout pattern), with a **hard stop**
  that defines CLOSED independent of seal compression (R267-P3): the CLOSED contacts make only when the panel is on
  the hard stop.
- **Contact schedule** (R267-P5). Each circuit gets its own contact, so the 24 V safety circuit, the Rev H 3.3 V
  inputs and the CSB1's 3.3 V domain do not share a contact (audit PA-42 lists the isolation domains):

  | Position | Circuit | Contact | Domain |
  |---|---|---|---|
  | OPEN-A | Rev H IN1 | NO, closes to ground (volt-free) | Rev H 3.3 V |
  | OPEN-A | K4 coil chain (2.7) | NO | Safety 24 V |
  | OPEN-A | Close timer arm (section 3 item 4) | NO | Safety 24 V |
  | OPEN-A | CSB1 input, option B only | NO | CSB1 3.3 V |
  | OPEN-B | Rev H IN5 (2.6) | NO, closes to ground (volt-free) | Rev H 3.3 V |
  | OPEN-B | K4 coil chain, in series with OPEN-A | NO | Safety 24 V |
  | OPEN-B | Close timer arm, in series with OPEN-A | NO | Safety 24 V |
  | CLOSED | Rev H IN2 | NO, closes to ground (volt-free) | Rev H 3.3 V |
  | CLOSED | K4 coil chain | NC | Safety 24 V |
  | CLOSED | Holding magnet feed | NO | Safety 24 V |
  | CLOSED | Close timer end (through the off-delay) | NO | Safety 24 V |
  | CLOSED | CSB1 input, option B only | NO | CSB1 3.3 V |

  That is 3 isolated poles on OPEN-A, 3 on OPEN-B and 4 at CLOSED (one more on OPEN-A and CLOSED with option B).
  **Recommended (reasoning):** OPEN-A and CLOSED each have a switch that carries the K4 contact directly on the
  panel, and a force-guided interposing relay per position multiplies the other safety contacts; the Rev H and CSB1
  contacts come from a separate small switch at the same position. **OPEN-B** is a second, independent switch with
  its own actuator, worked by a different part of the panel and wired in its own leads (S267-P-3). Stacked switches
  are the alternative if a small enough multi-pole one exists. UNVERIFIED either way (section 6); the switches'
  operating forces go into the force budget (section 3 item 3). **Where the interposing relays' read-backs go**
  (S267-D-3, S267-P-7), so each weld is caught in hardware with no Rev H input: the CLOSED relay should be at rest at
  OPEN, so its NC read-back is in series in the close timer's arm path (checked at the start of every close); the
  OPEN-A relay should be at rest at CLOSED, so its NC read-back is in series in K3's coil chain, and a weld leaves K3
  unable to pick up, the magnet unfed and the hatch springing open at CLOSED (checked at every close).
- **Wiring:** each contact closes a current loop at its position, so an open circuit reads **not proven** (D-265's
  fail-safe pattern; D-001).
- **Two proofs for OPEN, in hardware too** (S267-P-3, correcting revision 3). The CLOSED NC contact in the K4
  chain covers only a stuck OPEN contact with the panel **at CLOSED**; part-way, that NC contact is closed, so it
  is no second proof there. The second proof is **OPEN-B**: the K4 coil chain and the timer arm path run through
  OPEN-A **and** OPEN-B in series, so with either switch stuck made and the panel jammed part-way, the other is
  open and neither the reset button nor anything else can pick up K4. A stuck switch is a NO contact that fails to
  open, which direct-opening action does not prevent (it only forces an NC contact open), so the second switch is
  what covers it. Firmware compares IN1 with IN5: a difference outside the travel time is FAULT. In firmware, every
  move must also show the OPEN contacts break and the CLOSED contact make (or the reverse) within the travel time,
  or the hatch goes to FAULT and no train is let in (this note's plausibility check, reasoning).
- **States:** OPEN-A and OPEN-B made and CLOSED not = OPEN. CLOSED made and neither OPEN = CLOSED. Neither =
  MOVING or UNKNOWN. OPEN-A and OPEN-B disagreeing past the travel time, or an OPEN and CLOSED together, = FAULT.
  Only OPEN lets a train in.
- **Freshness:** the hardwired OPEN contacts into the cut-out are levels, as fresh as the wire. The copy the Pi reads
  over J5 includes a heartbeat; older than its expiry it is UNKNOWN (D-400, D-441 by analogy).

### 2.6 Boards, links and power

- **One controller per hatch** (D-527; audit PA-34, L-77: one Rev H has one TMC2209 and cannot drive two hatches).
- **Rev H per hatch, with a separate safety circuit.** Rev H as made has inputs IN1 to IN6 with **IN5 not
  connected** (JP3 bridged 1-2: GP9 drives the fan), one stepper driver, 2 LED outputs (5 V logic through a
  74AHCT125, 330 R in series, 10 k pull-downs, so low through a reset), 1 fan output (**on through a reset**: R36
  holds the fan switch's gate high while the ESP32 boots or GP9 is not driven, PR #160 README), J2 "MOTOR SW" (a break
  between the 24 V rail after F1 and D1 and the driver's motor supply, with C1 470 uF on the driver side), and J6
  STOP read by firmware only. Its inputs are 3.3 V with a 10 k pull-up and 4.7 k in series and **no clamp**
  (Rev H, per Ron's re-check; audit lines 277, 279, 1368, 1496, 1568, 2829). It cannot hold the whole design, so the
  safety functions live in a **separate hardwired safety circuit per hatch** (section 3 item 4), and Rev H runs the
  motor and reports. Rev H I/O per hatch (R267-D-09, R267-P9):

  | Rev H pin (as made) | Use |
  |---|---|
  | IN1 | OPEN position (volt-free contact to ground) |
  | IN2 | CLOSED position (volt-free contact to ground) |
  | IN3 | Curtains and edge clear: a volt-free status contact from the safety circuit, separate from the safety outputs. Never a curtain's 24 V output wired straight in: with no clamp, (24 - 3.6) / 4.7 k is about 4.3 mA into the pin protection |
  | IN4 | K1 and K2 at rest: a second NC read-back contact of each, in series (the first pair is in the hardware timer arm path, section 3 item 4) |
  | IN5 | OPEN-B (volt-free contact to ground), compared by firmware with IN1 (2.5). Needs JP3 re-bridged 2-3, which is possible because the fan output now carries nothing |
  | IN6 | Both K4 relays at rest: an NC read-back contact of each, in series, compared by firmware with the OPEN state (section 3 item 4) |
  | LED output 1 | CLOSE request, through a level and input stage into the close timer |
  | LED output 2 | Hold pulses into the K3 watchdog driver (section 3 item 4); stops pulsing to drop the magnet |
  | Fan output | **Not used, and nothing is ever wired to it**: it is on through a reset, so it cannot carry a safety signal (S267-D-1, S267-P-1). No fan is fitted; the motor current is set at or under 1.2 A, above which the TMC2209 needs cooling (audit line 1371) |
  | J2 MOTOR SW | Motor supply break: e-stop contacts, K1 and K2 in series (section 3 item 4) |
  | J3 stepper | Drive motor, nothing in series |
  | J6 STOP | Local STOP (firmware) from an auxiliary e-stop contact, in addition to the hardwired break |
  | J5 | Link to the Pi (D-333) |

  The LED outputs are 5 V logic of a few mA: they cannot drive a 24 V relay coil, so the K3 driver and the CLOSE
  request's input stage are part of the safety circuit's parts list (section 6). With JP3 re-bridged 2-3 for IN5,
  the fan output runs all the time; with no fan fitted and nothing on it, that is harmless. If a fan is ever needed,
  OPEN-B needs another input or another controller (section 5, question 5). Whether the firmware can pulse an LED
  output as a plain GPIO is UNVERIFIED.
- **Supply:** each hatch's Rev H and its safety circuit run from that hatch's own 24 V supply (D-333, D-242), with
  the e-stop contacts directly in the motor and safety-circuit supply (section 3 item 4). **24 V load per hatch**
  (R267-P11; every figure a placeholder until parts are chosen, UNVERIFIED):

  | Load | Current |
  |---|---|
  | Rev H logic and LEDs | from PR #160 (UNVERIFIED) |
  | Motor at up to 1.2 A phase (supply current is lower) | about 1 A allowance |
  | Holding magnet | magnet datasheet |
  | Two light curtains, emitter and receiver | curtain datasheet |
  | Contact edge evaluation unit | unit datasheet |
  | Relay coils K1, K2, K3, K4a, K4b, the reset relay KR, the monitor relay KM, the CLOSE request stage's relay and the two interposing relays | relay datasheet |
  | Timer, latch, hold-off, enable delay TE, ready lamp and driver stages (fed after the e-stop contacts, 2.7) | circuit design |

  The supply's rating is the sum plus a margin, at most Rev H's F1 (3 A) for what runs through it; where each supply
  plugs in is set with the station layout.
- **Where:** both boards **outside the room**, with the motor, switch, curtain, edge and magnet leads, and the ES5
  leads from inside the room, through a channel in the **fixed** hatch frame, never the moving leaf. The contact
  edge is on the fixed jamb for this reason (section 3 item 6); every switch is on the frame, worked by the panel. This is Ron's
  advice (a) for PAQ-8, used here as the note's assumption; the cable route is parked under Q-184 for the D-525
  report (audit PA-38).
- **Link to the Pi:** at 8.6 m and 7.7 m the J5 link is beyond one USB segment, so the USB-to-serial adapter sits at
  the board with a short J5 lead and a station hub is fed through an active repeater, or the enclosure moves, or a
  station bus is chosen (audit PA-16; D-501; PAQ-6 parked under Q-184). The hatch's safety does not use the link.
- **Power-up:** de-energized, the hatch is open, K4a and K4b are **latched off** and the trip and run-out latches
  come up **set** (2.7, section 3 item 4). The hatch does not move after
  power-up or RESET until the Pi has confirmed the train state (D-510 (2)), and reads UNKNOWN until both positions
  are read (BOD 6.4).

### 2.7 E-stop and the cut-out

D-509: each hatch's e-stop removes its motor power directly; none runs through the Pi; D-518 adds ES5 inside the
room. In this design the e-stop's contacts sit **directly in the J2 motor supply loop and in the safety-circuit
supply that feeds the holding magnet and the relay coils**, not only on a relay coil, so a welded relay contact
cannot defeat it. With power removed the spring opens the hatch.

**What is fed before and after the e-stop contacts** (S267-D-5, S267-P-2). Rev H's logic is fed ahead of J2 and is
not cut by the e-stop (PR #160 README), so firmware can still hold CLOSE through an e-stop. Everything in the safety
circuit (K1 to K4 coils, the magnet, the close timer, the trip latch, the run-out latch, the hold-off and the CLOSE
request stage) is fed **after** the e-stop contacts. Each latch is built so that it **comes up set** (tripped) when
its supply returns, and the hold-off restarts then. So an e-stop, or a 24 V loss, leaves the circuit as if it had
tripped: the trip latch clears only by OPEN proven through the hold-off and a new CLOSE edge (section 3 item 4), the
run-out latch and K4 only by a person's reset (a press once the ready lamp has lit, 2.7 item 2). A CLOSE level that firmware holds through
the e-stop is not an edge and starts nothing.

**E-stop contacts** (R267-D-13, R267-P2; all UNVERIFIED, section 6):

| Button | Poles (NC, direct-opening) | Circuits |
|---|---|---|
| ES3 (hatch 1) | 2, plus 1 auxiliary | Hatch 1 J2 loop; hatch 1 safety-circuit supply; auxiliary to hatch 1 J6 |
| ES4 (hatch 2) | 2, plus 1 auxiliary | The same for hatch 2 |
| ES5 (in the room) | 4, isolated in pairs, plus 2 auxiliary | Both hatches' J2 loops and safety-circuit supplies, which are separate 24 V supplies; auxiliaries to both J6 |

Each pole is rated for 24 V DC with an inductive load (DC-13) and the J2 make onto C1 (audit L-62). If one button
cannot carry six poles, ES5 works two contact blocks on one actuator, so one weld still leaves the other hatch's
poles to open; a single weld then defeats the stop of one circuit only, and the other pole of the same hatch still
removes motor or coil power. The ES5 leads run through the frame channels (2.6).

Consequences (reasoning):

1. **Motion on an e-stop.** The panel moves open, with its force and speed limited (section 3 item 3). Owner
   question 5.
2. **K4 latches off; it comes back only by a person** (S267-D-1, S267-P-1; R267-D-05, R267-P6). There is one
   cut-out relay per side of the hatch, **K4a** and **K4b** (section 3 item 8; S267-P-6); in this note a bare
   "K4" means both together. Each is a self-holding
   (seal-in) relay whose de-energized state is off. Their common coil chain runs through the e-stop supply, the
   OPEN-A and OPEN-B NO contacts, the CLOSED NC contact and the CLOSE request stage's NC contact (S267-D-4); each
   relay then has its own seal-in contact. So both **drop** whenever OPEN is lost on either switch, a CLOSE request
   is accepted, an e-stop is pressed or the hatch's 24 V is lost, and they **stay off** until a person's reset:
   the reset button, mounted on the hatch board's enclosure with its leads inside it, at hand height outside the
   room, not at the 2.3 m track. **A reset counts only as a press made once the ready lamp has lit**, and the lamp
   lights only after the chain has been complete, K4 off, the button released and KM at rest, all together, for a
   whole enable delay (N267-1, N267-4, N267-7, N267-10). It works through a small force-guided
   **reset relay KR**, a force-guided **monitor relay KM** and an **enable delay TE**:
   - **Node N0.** KR's feed is the output of K4's common chain (the e-stop supply, the OPEN-A and OPEN-B NO
     contacts, the CLOSED NC contact and the request stage's NC contact, above), then an NC contact of each of K4a
     and K4b. This note calls that point N0.
   - **Enable delay TE**, an on-delay of about 1 s, fed from N0 **through the button's NC contact and KM's NC
     contact, in series** (N267-10); its output feeds KR's coil. It times only while N0 is alive, the button is
     released and KM is at rest, and it starts again from zero whenever its feed has been lost, so it is held at zero
     for as long as KM is in or the button is held. It is also held at zero while N0's voltage is below a threshold
     V_TE set above KM's must-operate voltage, so it can time only while KM is able to pick up. It is timed from KR's
     own feed, not from OPEN or the supply. So every way N0 can be completed (a close and reopen, an e-stop release,
     24 V return, the request stage's NC contact closing when an accepted CLOSE ends after a refused start or a trip,
     a Rev H reset that drops an accepted CLOSE, a short break in any contact of the chain, a K4 relay dropping) gives
     KM the whole delay first. The OPEN hold-off of section 3 item 4 is no longer in KR's chain; it stays for the
     request stage and the trip latch.
   - **KR's coil** is fed from TE's output, with KR's own seal-in NO contact from N0 across the button's NC contact,
     KM's NC contact and TE. So KR picks up only once N0 has been alive, the button released and KM at rest, all
     together, for the whole delay. A **ready lamp** at the button, fed from the safety 24 V after the e-stop contacts
     through a spare KR NO contact (not across KR's coil, so it does not load whatever gives KR its drop-out delay),
     shows when a press will count (N267-8, N267-14). KM has an indicator across its coil for the tests; KM's release
     time below is measured with it fitted.
   - **Three paths.** The button has three NO contacts, one each for K4a, K4b and the run-out latch clear (section 3
     item 4). **Where the paths join:** each is fed from the output of K4's common chain (after the request stage's NC
     contact, not from N0) and runs through its own KM NO contact and its own KR NO contact. The K4a and K4b paths end
     on their relay's coil, in parallel with that relay's seal-in contact; the third ends on the run-out latch's clear
     input. So OPEN-A, OPEN-B, CLOSED, the CLOSE request and the e-stop supply gate a reset directly, as well as
     through KR. The three nodes between each button contact and its KM contact are joined by diodes onto KM's coil,
     so KM picks up whenever any button NO contact is closed and the chain is complete, and a path feeds its load only
     once KM has picked up.
   - **A press.** The button's NC contact opens first (KR holds by its seal-in), the NO contacts close, KM picks up,
     and only then are K4a, K4b and the run-out clear fed through KM and KR. K4 picks up on the press; the release is
     a condition seen before it, not part of it. As soon as K4a and K4b pick up, their NC contacts drop KR. KR drops
     out with a short delay (tens of ms, UNVERIFIED), longer than K4's pick-up and seal-in time, for two reasons: each
     K4 relay's own NC contact in N0 opens before its seal-in NO contact closes, and the first of K4a and K4b to pick
     up must not cut the other's feed before it seals in. The delay is much shorter than t_d, so an accepted CLOSE
     request has KR at rest well before the timer's start check. A press released before KM picks up does nothing.
   - **On release**, the NO contacts open and KM drops; the NC contact closes, but K4a's and K4b's NC contacts are
     open, so KR stays off until the next close drops K4.
   - **Stuck button.** A taped-down or jammed button holds its NC contact open, so KR never picks up. A **welded** NO
     contact with the actuator sprung back may let the NC contact close again on a button with separate contact
     blocks; the weld is then caught by KM, which it picks up within KM's pick-up time of the chain completing, long
     before TE could end, and KM's NC contact holds TE at zero and KR off. Revision 5 timed this from the OPEN hold-off instead, which
     left a race whenever the chain completed with the hold-off already run (N267-4).
   - **A failed KM shows itself.** A KM that never picks up leaves every path open (ready lamp lit, a press does
     nothing); a KM held in, or with a welded NO contact (which holds its NC contact open), holds KR off (ready lamp
     never lights). The run-out latch is set-dominant, so a run-out sets it even while its clear is held (parts
     UNVERIFIED, section 6).
   - KR's NC read-back is in series in the timer's arm path. KR is always at rest when the timer arms, because an
     accepted CLOSE request opens its chain, so a weld in KR blocks the next close (H9).

   **Timing that the closure rests on** (N267-10; every figure is to be measured, UNVERIFIED):
   - t_KM,pick, KM's pick-up time to its NC contact opening, and t_KM,rel, its shortest release time to its NC contact
     closing, both measured at the NC contact with a scope, KM's indicator fitted.
   - t_TE,reset, the time within which TE is back at zero after its feed is lost or N0 falls below V_TE. Required:
     t_TE,reset at most half of t_KM,rel.
   - t_TE,det, the shortest break in its feed that TE is sure to notice: any break at least that long restarts TE
     from zero, however often repeated (TE counts only feed with no break of t_TE,det or longer). A dip of N0 below
     V_TE counts as a break in its feed here. Required: as short as the part allows, a small fraction of a millisecond
     (figure UNVERIFIED). No real timer notices every break, so breaks shorter than t_TE,det are a limit, below; the
     chatter case rests on this figure.
   - How the two TE figures relate: t_TE,reset is how long TE's output takes to go off and its count to be back at
     zero once its feed is lost; t_TE,det, far shorter, is how short a break can be and still be noticed, so that the
     count starts from zero when the feed returns.
   - T_TE, TE's delay: at least ten times t_KM,pick measured at V_TE (KM picks up slowest near its must-operate
     voltage, and TE may time from V_TE), and 0.5 to 2 s so a person is not kept waiting long.
   - V_TE: measured at N0 and set so that KM's coil, which sees N0 less a button contact and a diode drop, is then
     above its must-operate voltage by a margin (about 10 % of the nominal 24 V; figure UNVERIFIED) and below
     the lowest supply voltage in normal running.
   H17 measures each one.

   **What the trace covers** (every contact that can open and remake KR's or KM's feed, with each button NO contact
   welded in turn, its actuator back and its NC contact closed again, and the supply level). KM's feed: the common
   chain's contacts and the welded contact with its diode. KR's and TE's feed: the common chain's contacts (e-stop
   poles, the hatch's 24 V, OPEN-A, OPEN-B, the CLOSED NC contact, the request stage's NC contact), the K4a and K4b NC
   contacts in N0, the button's NC contact, KM's NC contact, TE and KR's seal-in. Results:
   - With the weld present and the chain complete, KM is in, so KM's NC contact holds TE at zero.
   - A break in any common-chain contact: one too short to release KM leaves KM's NC contact open and TE at zero. One
     long enough to release KM leaves N0 dead for at least t_KM,rel, so TE is back at zero (t_TE,reset is at most half
     of it). On the remake TE starts from zero while the weld picks KM up within t_KM,pick, far less than T_TE, so KM's
     NC contact opens and holds TE at zero again: KR stays off. This covers a close and reopen, an e-stop release,
     24 V return, an accepted CLOSE that ends after a refused start or a trip (N267-4 (a), (b)), a Rev H reset that
     drops it ((c)) and a break in the CLOSED NC lead ((d)).
   - **Repeated short breaks** (a chattering contact): with KM in when the chatter starts, KM releases only after a
     dead time of at least t_KM,rel, which returns TE to zero, and each spell in which TE is fed lasts only until KM
     picks up again. With KM already out (after a longer break), fast chatter whose duty cycle keeps KM from picking
     up feeds TE in short spells. Each break of t_TE,det or longer restarts TE, so it never reaches T_TE. If TE added
     the spells up instead, it would run out, KR would seal in and ride through the breaks on its drop-out delay, and
     K4 would pick up when the chatter stopped. So this case rests on t_TE,det, a pass figure of its own in H17, not on
     t_TE,reset; chatter with every break shorter than t_TE,det is **not** covered (limits, below).
   - **A supply dip** that sags rather than breaks: KM drops below its release voltage, but N0 is then below V_TE, so
     TE is held at zero. As the supply comes back KM can pick up from its must-operate voltage, below V_TE, so KM is
     in before TE starts: KR stays off, for a dip of any length.
   - A K4 NC contact in N0 remaking (a K4 relay dropping on its own) feeds TE only through KM's NC contact, which the
     weld holds open.
   - Once KR is sealed in (ready lamp lit, KM at rest), a contact can only weld on a press, which is a person's reset.
     A short arising across one contact's leads in that window is a limit, below.
   - **The held contact itself opening and making again** (N267-11) is **not** covered. If it opens for longer than
     t_KM,rel plus T_TE, KM releases, TE runs out, KR arms (the lamp lights) and the contact's making again counts as
     a press: that K4 picks up alone, or the run-out latch clears, with no actuator movement. An opening shorter than
     that ends with KM back in and TE at zero. This is the armed window below, reached through a contact that lets go
     for at least a whole TE delay.
   So with one button contact held closed, K4a and K4b stay off and the run-out latch stays set in every case above
   except the last, and except chatter with every break shorter than t_TE,det (H17). This holds only while the timing figures above are met; TE failing them is listed below.

   **Limits and latent faults** (N267-7). Each latent fault is found by repeating H16 and H17 at an interval the
   owner sets:
   - **Armed window.** While KR is sealed in (ready lamp lit), any closing of one NO path counts as a press: a short
     across one contact's leads picks up that K4 alone or clears the run-out latch. A held contact that lets go for a
     whole TE delay and makes again reaches the same window (trace, last case). This is why the button sits on the
     board's enclosure with short leads inside it. A stage that acts on the release of the button would remove this
     window; it is not used here.
   - **Chatter below TE's detection time.** With a button contact held closed and KM already out, a chain contact
     chattering with every break shorter than t_TE,det, at a duty cycle low enough to keep KM out, for longer than
     about T_TE divided by that duty cycle, would let TE run out as if fed steadily; when the chatter stopped, KM
     would pick up through the held contact and feed its load. It needs two faults at once (the held contact and a
     contact that keeps chattering, such as a chain relay buzzing on a low coil voltage or a vibrating switch, or a
     supply that keeps dipping through V_TE in the same way). Keeping t_TE,det very short narrows it; it is a limit,
     not a closed case.
   - **Faults that nothing shows at once:** the button's NC contact stuck closed (a taped button is then held off by
     KM alone); TE stuck on, not restarting on a break of t_TE,det or longer, still timing below V_TE, or with a delay
     shorter than ten times t_KM,pick (the race returns with a welded contact; H17's timing steps show each); a failed
     ready lamp (the reset still works with a dark lamp, which teaches people to press without it; checked at each
     interval); one diode open (a weld on that contact is not
     caught by KM, but a press is still needed, because KM's NO contact is in series); KR's seal-in stuck open (the
     stage works on KR's drop-out delay); a K4 NC contact in N0 bridged (harmless alone). A welded KR is caught at the
     next close (H9); until then the reset is a plain level through the button and KM.
   - A button whose NC contact is direct-opening is asked for (UNVERIFIED that one exists with three NO contacts on
     the same actuator).

   **When a press does nothing** (N267-8): during TE's delay after every open, e-stop release, power-up or ended
   CLOSE request (wait for the ready lamp), and after a press held through the delay, since TE starts again only
   when the button is released; while an accepted CLOSE is held (lamp off); and as a second press after
   only one of K4a and K4b picked up, because the live relay's NC contact in N0 holds KR off (lamp off). Recovery from
   a one-sided pick-up: press and release the e-stop, which drops the live relay; then wait for the lamp and reset. A
   lamp that stays off with the hatch at OPEN, no CLOSE held and K4 off is a fault (a stuck button, KM held in, TE or
   KR), and the button and KM are checked first; the sections stay dead and read unknown meanwhile, the safe
   direction. Firmware has no input for the button.
   One button doing both is intended: a person clearing a run-out is at the hatch and also restores track power,
   so they set the throttle to 0 first (item 3). Separate buttons are the owner's alternative (question 4).
   The request stage's relay carries **only** that NC contact in K4's chain; clearing the trip latch, the t_d
   delay and the timer start (section 3 item 4, steps 1, 3 and 4) are driven by the edge stage itself, not by this
   relay. So a weld in it holds its NC contact open, which only keeps K4 off: the safe direction, so it need not be
   force-guided; H9 shows it.

   Revision 3's automatic re-arm by a Pi permit on Rev H's fan output is **dropped**. Its claim that a reset Rev H
   cannot re-arm was wrong: the fan output is on while the ESP32 boots, so a reset after a normal close would have
   given track power back with no Pi check and no person. Re-arm by a person only is also Ron's preference. So every
   close, power-up, 24 V loss, e-stop, broken OPEN wire or stuck switch needs a person at each hatch, every time.
   No Rev H output, state or fault can pick up K4 by itself (test H16); a Rev H reset that drops an accepted CLOSE
   completes N0 and restarts TE, so it cannot either (H17). If only one of K4a and K4b picks up, its side is live
   and the other stays dead; IN6 cannot tell this from both, so the dead side reads unknown and stops trains
   (2.4 item 2), the safe direction.
3. **Stored speed (D-441 principle, applied by reasoning).** When a dead section is powered again, a DCC decoder
   may resume its last speed. EX-RAIL can set speed 0 only for a loco it knows the address of; for a loco on a hand
   throttle it has none (Ron's review hazard-10). For a person's reset the rule is procedural: the person at the
   throttle sets speed 0 before the reset. No hardware means of preventing a resumed speed was found.

The master e-stop drops track power too (D-509).

**Debug mode** (`CLAUDE.md`; D-510 (3)). Debug may bypass software interlocks, never the e-stop, the stop sequence or
power-off on a fault; a station's own debug mode never bypasses the hand and pinch protections. The curtains,
contact edge, e-stop, timer, trip latch, relays, clutch, holding-magnet watchdog and K4 latch are hardware and no
mode reaches them. The firmware time-out and plausibility check stay on in debug (D-510 (3)). The Pi's software
CLOSE gates (leg reserved, occupancy) are software interlocks that track debug mode could bypass, so this note asks
that hatch CLOSE be refused in every debug mode. There is no K4 permit for any mode to reach.

### 2.8 A stand-in on the test oval

Two stages, each waiting for the power rules (D-215, D-451) and, for any loco, D-481:

1. **Interlock stand-in, no motor.** One test oval block becomes the hatch section. A hand-moved flap has the OPEN
   and CLOSED contacts, wired as in 2.5; the safety circuit's K4 relays, reset stage and latches feed the block before it, and its close
   timer with K1 and K2 runs as in section 3 item 4 but drives no motor; its edge input is a dummy that reads clear,
   and a run-out in a test where nobody moves the flap is expected and is reset afterwards (D-506
   pattern); a light curtain or beam pairs sit on each side of the flap. It proves the interlock, the broken-wire,
   stuck-switch and welded-relay cases, the latches, the reset, the console bypass and the stopping distance, without a moving panel. A reversing section is not on the test oval; the reverser cases wait for its
   design (D-577).
2. **Mechanism on the bench, off the track.** Panel, spring, damper, drive, clutch, contact edge, holding magnet,
   curtains and safety circuit on a bench frame with a force gauge. H1 (passive safe state) first (section 4).

### 2.9 The wall

The record says W1 is **not rated** (D-546 (5): "D-399's 'rating known' reads as not rated"), and the host has
confirmed that neither wellness room wall is fire-rated (D-792). So no separation is breached and a spring-open
hatch is acceptable in both walls; the earlier condition for a rated wall falls away, and the cable holes through
the fixed frames need no firestop. The owner **disregarded** the landlord consent and
code consultant question (D-546 (4)) and engaged no structural engineer for this scope (D-546 (2)), so the design
states how the frames are fixed and who checks them. Wall backing is not in the fit-out (D-542). Nothing is cut
under this task.

## 3. Recommended design

**"Powered closed, held closed by a watched magnet, spring open, released by removing power."** Reasoning
throughout, built on section 2; for Ron's review and the owner's decision. The mechanism is riley316's area; this
section sets what it must do. Every named part is UNVERIFIED until its datasheet is read (section 6).

1. **Panel: slide sideways** (R267-P7). A light panel in a surface-mounted frame, moving sideways in the wall's
   plane, so gravity can neither close it nor open it. A spring biases it to OPEN, with a hard stop at CLOSED
   (2.5). At hatch 1 there is about 216 mm above the rail (or 316 mm; L-87), against riley316's 220 mm for a 95 mm
   lift, which points the same way; the site measurements (D-600) and the widened outline (D-671 (3)) set the
   opening. **A rising panel only if a sideways one cannot fit**, and then with two independent springs or cords,
   each able to hold the panel alone, or a fall arrester. Mass alone does not make a falling panel safe: a 20 N
   peak on a test object as stiff as 10 N/mm (a placeholder) allows only F² / 2k = 20² / (2 x 10 000) = 0.02 J,
   which a panel falling the 95 mm lift reaches at about 21 g (0.02 / (9.81 x 0.095)). A broken spring or cord on a
   sideways panel shows as the panel not reaching OPEN in time: FAULT, no train let in.
2. **Drive.** A small motor (a NEMA 17 on Rev H J3, model UNVERIFIED, current set at or under 1.2 A) that can only
   **pull the panel closed** (cord or belt), back-drivable, through a slip clutch. The driver's motor supply is
   broken at **J2** (item 4); nothing is switched in the J3 phase leads (R267-D-06, R267-P2). Back-drive by the
   spring into an unpowered driver: a clamp on the driver's motor supply (UNVERIFIED, TMC2209 datasheet). After J2
   opens, C1 holds about 0.5 x 470 uF x 24² = 0.135 J; its decay time is measured in H3 and H9.
3. **Force budget** (R267-D-14, R267-P8). Symbols, with values to be filled in by calculation, then by H1, H2 and
   H15 (all UNVERIFIED):

   | Symbol | Meaning |
   |---|---|
   | F_s(x) | Spring force at panel position x, from OPEN to CLOSED (a constant-force spring keeps it nearly flat) |
   | F_f | Friction in guides and cord |
   | F_d | Stepper detent torque at the cord: T_d / r (example: 20 mN.m on a 10 mm pulley radius is 2 N) |
   | F_seal | Seal force at the hard stop |
   | F_sw | Operating force of the position switches |
   | F_c | Clutch slip force at the cord |
   | F_m, F_r | Magnet hold at zero gap; residual hold after power-off |
   | F_lim | Closing-edge figure (owner; 20 N proposed) |
   | F_hold | Net hold figure at CLOSED (owner; proposed equal to F_lim) |
   | F_open, v_open | Opening edge force and speed limits (owner; proposed F_open at or under F_lim and v_open at or under 100 mm/s) |
   | m, v_close, k | Moving mass on the panel side of the clutch; closing speed (owner; proposed at or under 50 mm/s); stiffness of the agreed test object (10 N/mm placeholder) |
   | g | Gap at CLOSED between the panel's closing edge and the contact edge on the jamb (section 3 item 6; owner) |

   Conditions that must all hold:
   1. Opens unpowered, at every x: F_s(x) > F_f + F_d + F_r + F_sw.
   2. Closes, at every x up to the hard stop: F_c > F_s(x) + F_f + F_seal + F_sw.
   3. Edge force, at every x: F_c - F_s,min <= F_lim (conservative, friction ignored). With 2, this leaves the
      window F_s + F_f + F_seal + F_sw < F_c <= F_lim + F_s,min, so friction, seal and switches together must stay
      well under F_lim; a constant-force spring makes the window widest.
   4. Holds closed: F_m > F_s(CLOSED) + F_seal, and F_m + F_f + F_d - F_s(CLOSED) <= F_hold, so a person can push
      the panel open against the energized magnet. Friction and detent resist the push, so they are counted
      (Ron's review, 2026-12-25); this assumes the driver is disabled at CLOSED, or the clutch slip force F_c takes
      the place of F_d. The seal force is left out of the push as a margin, since it helps the panel open.
   5. Opening: edge force at or under F_open and speed at or under v_open, by a rotary damper or a constant-force
      spring with a damper (UNVERIFIED). The pulleys, spring and damper are guarded, and so is the **pocket mouth**
      where the opening panel draws back into the frame (a brush or a guard lip), because the panel opens without
      warning near the face of a person on a stepladder (L11).
   6. Closing impact (S267-P-8): with the drive at constant speed and the clutch slipping once the push reaches
      its setting, the peak force on a test object of stiffness k is about the static push plus the panel side's
      momentum term, (F_c - F_s,min) + v_close x sqrt(m x k) <= F_lim. With m = 0.2 kg and k = 10 N/mm,
      sqrt(m x k) = sqrt(2 000) = 44.7 N.s/m, so at the proposed v_close of 50 mm/s the momentum term is about
      2.2 N and the static push must stay at or under about 17.8 N; this condition, not condition 3, then sets the
      top of the clutch window. Kinetic energy alone would allow v_close up to F_lim / sqrt(m x k) = 0.45 m/s. H4
      records the **peak** force on a gauge of stiffness k, which must be at or under F_lim (this note's estimate,
      an elastic model; values UNVERIFIED).
4. **Safety circuit, per hatch, hardwired, on the hatch's 24 V supply** (all parts UNVERIFIED):
   - **E-stop contacts** (ES3 or ES4, and ES5, per 2.7) directly in the J2 loop and in the safety-circuit supply.
     Everything below is fed after them, and every latch comes up set when that supply returns (2.7).
   - **K1 and K2**, two force-guided relays whose NO main contacts are in series with the e-stop contacts **in the
     J2 loop** (R267-P2). Each has two NC read-back contacts: one pair in series in the close timer's start path, one
     pair in series to Rev H IN4. Each close switches J2 onto C1 (470 uF), so the relays are rated for that make or
     an inrush limiter is fitted (audit L-62). Their coils are fed only while: the close timer runs, the trip latch
     is clear, both curtains' safety outputs and the edge's safety output read clear, and the safety-circuit supply
     is on.
   - **CLOSE request and close timer, in order** (S267-D-4, S267-P-2, S267-P-5). The CLOSE request from Rev H LED
     output 1 is a **level** that firmware holds for the whole close. The request stage accepts it only on a
     **rising edge that arrives after the hold-off has run**; a level already present when the hold-off ends or when
     the supply returns is ignored until it goes low and high again. An accepted request, in this order: (1) clears
     the trip latch; (2) opens the request stage's NC contact in K4's coil chain, so K4a and K4b drop and the track
     ahead is dead before the panel moves; (3) once both K4 read-backs show rest, waits a **fixed delay t_d**, at
     least the worst-case stopping time measured in S2, so a train already inside a cut-out section when power goes
     has stopped before the panel moves (owner figure, question 1); (4) starts the timer, if it is armed. The timer
     **arms** only while: OPEN-A and OPEN-B are made; the run-out latch is clear; the curtains and edge read clear;
     and the NC read-backs of K1, K2, K3, K4a, K4b, KR and the CLOSED interposing relay all show rest, in series. These
     arm conditions are a **start check only**: once the timer has started it runs until CLOSED plus the off-delay,
     run-out, or a trip, although K1 and K2 then open their own read-backs and the OPEN contacts break as the panel
     moves. If any condition fails, or the request goes low, before the timer starts, nothing moves and K4a and K4b
     stay off until a person's reset. The request stage's NC contact in K4's chain is open only while an accepted
     request is held, and closes again when the request goes low; firmware drops CLOSE once CLOSED is made or the
     close has ended, and a firmware that holds CLOSE for ever only keeps K4 off. Once started, the timer ignores the
     request's level and further edges for the rest of that close. **Every close**, including the first after a
     run-out reset, an e-stop or a power-up, **needs a fresh rising edge after the hold-off**; an accepted level
     held over is never counted again; firmware starts the LED 2 pulses for K3 only after IN4 shows K1 and K2 picked up. It runs for the
     normal travel time plus a margin. It ends at CLOSED through a fixed **off-delay of about 100 to 200 ms**
     (R267-P10; timing UNVERIFIED), so the magnet has built its hold before the motor lets go, while a trip or
     e-stop still drops K1 and K2 at once. If it runs out before CLOSED, it sets the **run-out latch**, which holds
     the timer unarmed until a person's reset with OPEN proven and no accepted CLOSE request held (2.7 item 2;
     Ron's review V-hazard-13); the latch comes up set
     after an e-stop or 24 V loss, so a power cycle does not clear it.
     **Weld check in hardware** (R267-D-03, R267-P1, S267-D-3): a weld in K1, K2, K3, K4a, K4b or the CLOSED
     interposing relay, or in the reset relay KR, keeps its read-back open, so the timer cannot arm and the next close cannot start, with no
     firmware involved; a weld in the OPEN-A interposing relay blocks K3 at CLOSED, so the hatch springs open (2.5).
     IN4 and IN6 report the K1, K2 and K4 cases; the others show only as a close that does not start or a hatch that
     will not hold, which firmware reports as FAULT.
   - **Trip latch** (R267-D-02, S267-D-5, S267-P-2): a curtain trip or an edge trip during a close **ends the timer
     and sets the trip latch**, which holds K1 and K2 off; an e-stop or 24 V loss removes its supply, and it comes up
     set. The spring reopens the panel. The latch clears only when OPEN has been proven continuously for a hardware
     hold-off (a few seconds, UNVERIFIED) **and** a new CLOSE edge arrives after it; that one edge clears the latch
     and then starts the close, in the order above. Firmware does not retry by itself (2.4). So a hand that moves away, or a curtain that clears as the panel
     reopens, does not let the panel close on it again; a faulty firmware can at most start one fresh, fully gated
     close per hold-off. The owner may instead want every trip to need a person's reset (owner question 4).
   - **Holding magnet, energize-to-hold** (R267-D-04, R267-P3, R267-P4): at CLOSED a small electromagnet on the
     frame holds the panel on its hard stop. Its feed runs through the safety-circuit supply (so the e-stop drops
     it), the CLOSED NO contact and a **NO contact of K3**. K3 is held in by a hardware watchdog (a retriggerable
     one-shot or charge pump) that needs **continuous pulses** from Rev H LED output 2, and K3's coil chain also runs
     through the OPEN-A interposing relay's NC read-back (2.5). **Each pulse is toggled by the firmware's main control
     loop after its own checks pass** (Pi heartbeat fresh, state machine alive), never by a free-running timer, PWM or
     RMT peripheral, which could keep pulsing while the program is hung (S267-P-9; ESP32 peripheral behaviour
     UNVERIFIED). When the pulses stop, K3 drops and the spring opens the hatch: an OPEN request, a lost Pi heartbeat or link (firmware stops pulsing,
     D-267), hung or reset firmware, a dead Rev H, a broken LED 2 lead or an open K3 coil. The curtains do not act on
     the magnet, so a person reaching near a closed hatch does not make it spring open in their face. Its net hold is
     limited to F_hold (item 3), and CLOSED makes only on the hard stop, so the magnet does not pull at full force
     on a finger or a cord caught in the seal (test H7). A welded K3 contact keeps the hatch held closed until the
     e-stop or 24 V loss; K3 is force-guided and its NC read-back is in the timer's arm path, so a weld blocks the
     next close (UNVERIFIED part).
   - **K4a and K4b, the cut-out relays**, one per side of the hatch (S267-P-6), force-guided, each breaking **both
     rails** of its cut-out section, rated at or above the feeding booster's or reverser's trip current (R267-V3;
     figure UNVERIFIED until the D-577 reverser design), with the latch and reset of 2.7. **Contacts per relay:**

     | Circuit | Contact | Domain |
     |---|---|---|
     | Rail 1 of its cut-out section | NO | Track (DCC) |
     | Rail 2 of its cut-out section | NO | Track (DCC) |
     | Seal-in | NO | Safety 24 V |
     | Close timer arm path, in series with the other relay's | NC read-back | Safety 24 V |
     | Reset relay KR's coil chain, in series with the other relay's (2.7 item 2) | NC | Safety 24 V |
     | Rev H IN6, in series with the other relay's | NC read-back | Rev H 3.3 V |

     Firmware compares IN6 with the OPEN state and with the CLOSE request: IN6 not at rest while OPEN is not made,
     or still not at rest a set time after a CLOSE edge that firmware sent once it had seen OPEN for longer than the
     hold-off (firmware cannot see whether the stage accepted it), is a weld, FAULT, and no leg starts (the
     hardware already blocks the close: the timer cannot arm). Firmware has no input for the reset button, so a failed pick-up looks like no reset yet; the section
     stays dead and reads unknown, the safe direction.
5. **Curtains** (R267-P11, R267-V2). One light curtain on each wall face, covering the whole area the closing edge
   sweeps. The **near** curtain is on the room side of the panel's plane, as close to the closing edge's plane as
   the frame allows (distance recorded in H3, with no pass figure: it shortens contact and does not outrun a fast
   hand, S267-P-10); the **far** curtain is across the opening on the other wall face, about 117 mm
   (the wall) plus the frame depth away. The frame encloses the gap between the near curtain and the panel, and the
   panel's pocket, so a finger cannot reach the edge unseen. An object wholly inside the wall thickness is not in
   the sweep; it is shut in with K4 dead, and the tail-clear proof (item 10) covers it. Safety curtains have
   semiconductor safety outputs with test pulses, so their outputs are not wired in series like contacts: each
   curtain feeds its own interface (a safety relay or a cascade input), whose contacts go in K1 and K2's coil chain,
   within its rating. They are checked at the start of each close (1211.8(c)). Housing length against the frame and
   the 216 mm headroom may force mounting across the longer axis. UNVERIFIED that a curtain this small exists
   (section 5, question 6).
6. **Contact edge** (R267-D-01, S267-D-2, S267-P-4): a monitored safety edge on the **fixed jamb** that the panel's
   closing edge meets (the sill, for a rising panel), so its lead runs in the frame channel and nothing is wired to
   the moving panel. Its evaluation unit's safety output is in K1 and K2's coil chain and its status is in series
   with the curtains' on IN3. A trip ends the close (item 4).
   - **End of travel without a trip.** The hard stop acts on another part of the panel (for example a tab on the
     guide rail against a stop block in the frame), set so that at CLOSED the closing edge stands a gap g clear of
     the contact edge's face. The closing edge runs into a **rebate** in the jamb, with the contact edge at the
     rebate's bottom; the privacy and sound seal is a brush strip on each side of the rebate bearing on the panel's
     faces, not on the closing edge, so g does not open a sight line. Anything in the rebate thicker than g is pushed
     onto the contact edge. The shear line where the panel enters the rebate, and the panel's top and bottom guides, are
     the next hazard: the rebate mouth can be reached only through one of the two curtains, the brush gap is too narrow for a finger
     (figure UNVERIFIED; ISO 13857 not read), and the guides run in a track enclosed by the frame (test H3 breaks
     the curtains at the rebate mouth). The edge is never pressed by a normal close and is never
     muted near CLOSED. g is an owner figure (question 8); a few millimetres is proposed (UNVERIFIED).
   - **What g means for a trapped object.** An object thinner than g is not loaded at all; CLOSED makes and it can
     be taken out. A thicker object presses the edge before the hard stop: either the edge trips, or (within the
     edge's actuation travel) CLOSED does not make and the timer runs out; the force on it is at most F_lim (test
     H7). In that second case contact lasts until the timer runs out, which may be more than 2 s (principle 1); an
     edge with a short actuation travel narrows that band, and the owner accepts or rejects the limit (question 8).
   - **Alternative:** the edge on the panel's closing edge, with a trailing lead in a cable carrier whose break reads
     as a trip (end-of-line resistor), added to section 6. Not preferred, because it puts a lead on the moving leaf.
   If no edge fits, the fallback of 2.2 applies.
7. **Release.** Every fault removes motor power and the spring opens the hatch: a curtain trip, an edge trip, an
   e-stop, timer run-out, 24 V loss, and FAULT (firmware stops stepping at once; mid-close, J2 opens when the
   timer runs out, since the timer ignores the request's level). At CLOSED the magnet is released by the e-stop, 24 V loss or the
   watchdog (item 4); a hung or dead Rev H opens the hatch. The cases that leave the hatch **held closed** are a
   welded K3 contact (until an e-stop or 24 V loss; the next close is blocked), a K3 watchdog or driver stage that
   fails with its output on (N267-2; the start check cannot see it, because at OPEN K3's coil chain is open at the
   OPEN-A relay's read-back), and a firmware main loop that keeps pulsing after it should stop. In the first two,
   firmware reports FAULT when CLOSED does not break within the travel time after it stops pulsing; a closed
   hatch has K4 dead, so no train is let in. The panel can be pushed open by hand from either side against the
   magnet (item 3, condition 4).
8. **Train hold.** (a) **Cut-out K4a and K4b**, one on each side of each hatch, since a train may run through the
   reversing section either way (D-554), and every part of the layout is driven either way (D-701). The fixed delay t_d (item 4) covers a train already inside a section when
   the CLOSE request drops it; the Pi's occupancy gate (2.4 item 2) is the first protection there, and the curtains
   the last (S267-P-5). (b) Pi run logic (option A), and the Pi's Throttle refuses a move toward a hatch that
   is not OPEN (D-635). (c) A CSB1 input (option B) only if a pin plan frees a pin (audit line 1566). EX-RAIL sets
   speed 0 only for a route's loco (2.7).
9. **Cut-out sections, stopping distance and the reverser** (R267-V1; D-554; design waits for D-577; all
   UNVERIFIED). **Rule:** each cut-out section is at least the measured worst-case stopping distance plus a margin
   set by the owner. The worst case is measured from each side with: the roster loco that runs on longest after
   power is cut (a keep-alive loco if any on the roster has one), the heaviest train, the steepest approach and the
   highest speed the signals allow on that approach (D-626). A keep-alive can make that distance impossibly long, so
   the owner chooses: no keep-alive loco runs the wellness route, or the sections are sized for it (owner question
   1). Each cut-out section is fed from the reverser's output through its K4, with its own insulated gaps that are not
   the reverser's. The section between hatch 2 and the reverser gap south of it may be too short; gap positions and
   lengths are set with the reverser design. Points to check then: a loco bridging a cut-out gap while the reverser
   swaps polarity (the dead side has no polarity to clash with, reasoning); the reverser's trip leaving a train
   stopped in an opening (the section reads unknown, so CLOSE is refused, 2.4 item 2); the longest train against
   the section length (no train length is recorded).
10. **Trains in the opening.** Revision 4's rule "no propelling (pushing) through a hatch" is withdrawn: it
    conflicts with D-701 (see "Two-way running" at the top). CLOSE needs a tail-clear proof beyond the BD20 (2.4
    item 2): end-of-train detection beyond the hatch, resistor wheelsets, or an axle counter. D-702 (3) gives every
    car resistive wheelsets, which points to the second. A pushed train is stopped by D-702 (3)'s beams, not by K4
    alone; not designed here.

## 4. Tests

H tests on the bench mechanism, S tests on the test oval stand-in. **H1 runs first, before any motor run.** That is
this note's own order, stricter than D-540 as amended by D-671 (2), which requires it before connecting to the Pi
and before integrated live testing; the hand hazard is the reason. H1 must in any case pass before J5 is
connected (H10) and before any live test. Every test waits for the power rules (D-215, D-451), D-333 for any Rev H
motor run, and the yes of the person at the hardware; S tests with a locomotive wait for D-481.

| Id | Test | Pass |
|---|---|---|
| H1 | **Passive safe state, 24 V removed.** Release the panel from CLOSED and from points part-way; measure the opening edge force and speed | The spring opens it fully every time, at or under F_open and v_open; it can be pushed open by hand from either side; condition 1 of the force budget holds with the measured detent and friction |
| H2 | Static closing force with a force gauge at three points along the edge **and** at three points along the travel (start, middle, end), with the TMC2209 at its highest current setting | Clutch slips at or under F_lim everywhere (20 N proposed); condition 3 holds |
| H3 | Break each curtain at the top, middle and bottom of the swept area and at the rebate mouth while closing; then clear it at once with firmware still stepping and CLOSE still requested; hold CLOSE until the panel has been back at OPEN for longer than the hold-off; drop CLOSE; wait for the ready lamp; then send a new CLOSE edge (N267-13). Record the near curtain's distance from the closing edge's plane, the panel's stopping time, and the motor supply decay after J2 opens | K1 and K2 drop in hardware; trip latch sets; panel returns to fully open and stays there; while CLOSE is held the ready lamp stays off; when CLOSE is dropped, K4a and K4b stay off and the ready lamp lights only a full TE delay after that moment (N267-4); K1 and K2 stay off until the hold-off has passed and the new CLOSE edge arrives (1211.8(a); time recorded). The distance and stopping time are recorded for the owner, not passed against a figure |
| H4 | Curtains bypassed with a test jumper; close on a soft and on a rigid test object at three points along the edge, with firmware running, then with firmware halted mid-close; then close on a force gauge of stiffness k at v_close | The contact edge trips; K1 and K2 drop in hardware; reversal starts within 2 s of contact (1211.7(b)(1)(i)) in both cases; peak force on the gauge at or under F_lim (force budget condition 6) |
| H5 | Hold the firmware halted mid-close until the timer runs out. Then make firmware send repeated CLOSE edges; then raise one CLOSE edge after the hold-off with OPEN proven and hold it high; check the ready lamp is off and press the reset; drop CLOSE, wait for the ready lamp and press again; then send a fresh CLOSE edge after the hold-off (N267-5) | Timer runs out once and latches the circuit off; repeated edges start nothing; with the accepted CLOSE held the lamp is off and the press does nothing (K4a and K4b off, run-out latch set); after CLOSE is dropped and the lamp lights, the press clears the latch and picks up K4a and K4b and starts nothing; only the fresh edge after the hold-off starts a close |
| H6 | Reach CLOSED; wait past the timer; break each curtain. Repeat 20 times; measure g at CLOSED | Panel stays closed on the magnet on the first attempt every time (the off-delay works); the contact edge reads clear at CLOSED, the trip latch is never set and IN3 reads clear over all 20; g as set; no spring-open in a face; no motor current after the off-delay |
| H7 | Graded test pieces of 1, 3, 5, 8, 12 and 25 mm, soft and rigid, at several points along the edge, and a cord, in the gap during a close (R267-D-10, R267-P3) | Pieces thinner than g: the edge stays clear, CLOSED makes and the piece is not loaded. Thicker pieces: the edge trips and the panel reopens, or CLOSED does not make and the timer runs out; force on the piece at or under F_lim. Record which happens for each piece |
| H8 | Cut the hatch 24 V, then press each e-stop, mid-close and at CLOSED; measure the residual hold after power-off. Release each e-stop with CLOSE still requested and firmware stepping. Restore 24 V after a timer run-out. Reset with one K4 held from picking up | Panel opens at or under F_open and v_open; on release and on 24 V return the trip and run-out latches are set and the panel stays open: a standing CLOSE starts nothing, a new CLOSE edge after the hold-off is needed for the trip latch, and the reset button for the run-out latch; K4a and K4b stay off until a person's reset; with one held, its side stays dead and a second press does nothing; after the held relay is let go, an e-stop press and release, then a reset once the lamp lights, recovers both (N267-8); residual hold within condition 1 |
| H9 | **Weld K1** by holding its armature in mechanically (or a test relay with a manual actuator; a jumper across a main contact does not move the read-back), then K2, K3, the reset relay KR and the CLOSED interposing relay, each at OPEN, and request CLOSE; then hold the OPEN-A interposing relay in and close. Hold the request stage's relay in and press reset; then break a curtain mid-close with that relay held. Separately, jumper a K1 main contact and press the e-stop mid-close | Request relay held: K4 does not pick up; a curtain trip still sets the trip latch and no new close starts. Each weld at OPEN: the timer does not arm and the close does not start (IN4 reports K1 and K2). OPEN-A relay held: K3 does not pick up and the hatch springs open at CLOSED; FAULT. Jumper: the e-stop contacts remove motor power; motor supply decay time recorded |
| H10 | At CLOSED: halt the firmware; hang the main loop with interrupts and peripherals still running; power Rev H off with the safety circuit's 24 V still on; unplug the LED 2 lead; stop the Pi heartbeat; unplug J5. Then, at CLOSED, force the watchdog output on with a test lead and request OPEN | Each time K3 drops and the spring opens the hatch; the Pi reads UNKNOWN on the link cases. Watchdog forced on: the hatch stays held closed and only the e-stop, 24 V loss or a push opens it; firmware reports FAULT when CLOSED does not break (N267-2) |
| H11 | Unplug each position, curtain and edge wire in turn; short each status contact to "clear" | Not proven or tripped; the safety outputs still drop K1 and K2; no CLOSE; no train let in |
| H12 | Make both positions at once. Then stick OPEN-A made and jam the panel part-way, and press the reset button; repeat with OPEN-B stuck | FAULT (IN1 and IN5 disagree, or OPEN and CLOSED together); K4a and K4b do not pick up on the reset, because the other OPEN switch is open; no train let in |
| H13 | Power up with the panel held part-way | No motion until the Pi confirms the train state (D-510 (2)); UNKNOWN until both positions read; K4a and K4b latched off; trip and run-out latches set |
| H14 | Rising panel only: remove one spring or cord, then the other, with the panel open, a test object of the agreed stiffness under the edge | The second member or the arrester holds the panel; peak force on the object at or under F_lim; FAULT |
| H15 | Opening force and speed at the leading edge, the pulleys and the pocket mouth; force to push the panel open against the energized magnet, from each side | At or under F_open, v_open and F_hold; no exposed pinch point |
| H16 | After a normal close, with the hatch then opened and OPEN proven and K4 not reset: reset Rev H; hold it in reset; power-cycle its logic with the safety circuit's 24 V on; drive the fan output and LED output 2 on and off by a test lead, with LED output 1 (CLOSE) held low throughout so no close can start (S267-D-1, S267-P-1). Then, with the lamp lit, press the button and tape it down at that press (a person's reset); keep it taped through, in this order, a full close and open, a timer run-out, a fresh CLOSE edge after the hold-off, an e-stop press and release, and a 24 V loss and return; then release it, wait for the ready lamp and press once. Repeat the taped part with the button's NC contact bridged (bridge fitted with the e-stop pressed, tape at a valid press). Separately, a power-up case: tape the button with the e-stop pressed, then release the e-stop (N267-1, N267-6, N267-12) | Rev H part: K4a and K4b stay off every time; only a press once the ready lamp has lit picks them up. Taped: one pick-up at the taping press and none after; after the run-out the latch stays set, shown by a fresh CLOSE edge after the hold-off not starting the timer (IN4 does not change); after release and the lamp, one press picks them up. NC bridged: the same, with KM's indicator lit at each chain completion and the ready lamp never lit again after the taping press. Power-up case: the lamp never lights and K4a and K4b stay off |
| H17 | Fit, move and remove every test lead and test switch only with the e-stop pressed. First fit a timed test switch in the CLOSED NC lead of K4's chain and a variable supply on the safety 24 V; every timed break and dip below is made with them. Measure, at KM's NC contact with a scope and KM's indicator fitted, t_KM,pick (at the nominal supply and with N0 at V_TE) and t_KM,rel; measure T_TE, t_TE,reset and the voltage at which TE stops being held at zero against KM's must-operate voltage. Then measure t_TE,det, as the shortest single break in TE's feed that restarts TE, and check that a dip of N0 below V_TE of that length also restarts it. Fit an open test switch across one button NO contact; release the e-stop, reset normally, and close the switch across the contact only while K4a and K4b are both in and the lamp is off. For the run-out-clear contact, then run a timer run-out. With each of the three contacts in turn: for contacts a and b, a close and open, and (b) trip a curtain mid-close, hold CLOSE past the hold-off with the panel back at OPEN, drop it (no close starts with the run-out latch set, so not for the third); (a) with OPEN proven past the hold-off, send a CLOSE edge with a curtain blocked (KM's indicator goes out, showing it was accepted), hold it, drop it; (c) reset Rev H while it holds an accepted CLOSE at OPEN; (d) open the timed switch in 1 ms steps up to twice t_KM,rel, then for 200 ms and 2 s; a chatter of 2 ms open and 2 ms closed for 2 s; then, after a break longer than t_KM,rel, a chatter at duty cycles that keep KM out (its indicator dark), with open times stepped down from t_TE,reset to t_TE,det, each run for longer than T_TE; repeated dips of N0 below V_TE, each of t_TE,det, at the same duty cycles and for longer than T_TE; a supply dip held below KM's release voltage for longer than T_TE, then restored; an e-stop press and release; a 24 V loss and return. Separately, a power-up case: fit a lead across one contact with the e-stop pressed and release it. Then, with no switch or lead: repeat (a) to (c) and the timed breaks and time the ready lamp after each; hold KM in by hand and press after waiting; disconnect KM's coil and press (N267-4, N267-6, N267-10, N267-12, N267-13) | Figures: t_TE,reset at most half of t_KM,rel; T_TE at least ten times t_KM,pick at V_TE and 0.5 to 2 s; TE held at zero below V_TE, with KM's coil then above its must-operate voltage. t_TE,det within its required figure. Chatter with KM out and open times down to t_TE,det, and repeated dips below V_TE of t_TE,det: the ready lamp never lights. A dip below V_TE of t_TE,det restarts TE. Switch or lead closed: the ready lamp never lights, K4a and K4b stay off after each case, and for the run-out-clear contact the latch stays set (a fresh CLOSE edge after the hold-off does not start the timer; IN4 unchanged). No switch or lead: after a break shorter than KR's drop-out delay the lamp stays lit; after a longer break, and after (a) to (c), the lamp goes out and lights again a full T_TE after the chain is complete, never sooner. KM held in: the lamp stays off and the press does nothing. KM coil off: the lamp lights and the press does nothing |
| S1 | Hatch flap not OPEN; start the leg route | Route refuses or holds before the section |
| S2 | Hatch flap not OPEN; drive the worst-case loco (section 3 item 9) by hand toward it at the highest speed the signals allow, with the heaviest train, from each side | Loco stops in the dead section with at least the owner's minimum clear distance to the flap; the section lengths are then confirmed or changed |
| S3 | With the flap OPEN and no close running, break the OPEN wire, then (separately) press the e-stop, with a loco approaching on a hand throttle with a speed set | K4a and K4b drop and latch; stay off after the flap is opened again, until a person resets; the loco does not move after the reset when the throttle was set to 0 first |
| S4 | Normal close and open cycle five times, with a loco stopped in the cut-out section on a hand throttle with a speed set | K4a and K4b stay off after each open until a person resets; the loco does not move after a reset when the throttle was set to 0 first. Repeat one cycle with the reset button taped at a valid press, made with the hand throttle set to 0 first; and one with a test switch across one button NO contact, fitted open with the e-stop pressed, then the e-stop released, the hatch reset normally (throttle at 0) and the switch closed only while K4a and K4b are in and the lamp is off: after the open K4a and K4b stay off and the loco does not move (N267-1, N267-12) |
| S5 | Weld K4a by holding its armature in, then request CLOSE; repeat for K4b | IN6 stays not at rest after the request and firmware reports FAULT; the timer does not arm; the flap stays open; no leg starts |
| S6 | Request CLOSE with the section occupied, unknown, stale or dead, with a leg reserved, and with an unpowered car standing in the opening | All refused |
| S7 | Stale Pi status | Pi reads UNKNOWN; no new leg through the hatch |
| S8 | With the flap OPEN, remove and restore the hatch 24 V with a loco standing in the cut-out section with a speed set on a hand throttle | The section stays dead until a person's reset |
| S9 | The worst-case loco moving inside a cut-out section toward the flap when CLOSE is requested, with the Pi's occupancy gate bypassed by the test set-up and the bypass logged (S267-P-5) | The loco has stopped before the close timer starts (K1 and K2 pick up, IN4 changes; N267-3); record the time from K4 at rest to that moment against t_d, where the loco stops against the flap, and whether a curtain trips first |

## 5. Owner questions that remain

These feed Q-155 and Q-156; Ron frames them for the owner.

1. **Command path (Q-155):** a cut-out (K4a, K4b) on both sides of each hatch, plus Pi run logic (A). Option B's CSB1
   input only if a pin plan frees a pin; Ron's option C as written needs one. The cut-out needs its own design and
   approval (D-506) and a D-257-type ruling. Its sections are sized from the measured worst-case stopping distance
   plus your margin: what margin, and does any keep-alive loco run the wellness route? The panel waits t_d, at least
   the measured worst-case stopping time, after the sections go dead. Pi-commanded hatch board on the D-265
   conditions?
2. **Obstruction and power loss (Q-156):** stop and **reopen** on an obstruction; **spring open** on power loss.
   Ron raises whether D-540, as amended by D-671, covers the hatches. Both of riley316's #173 concepts (a slab that
   holds with power off; one that closes by its own weight) differ from it.
3. **Hold closed:** a holding magnet that the curtains do not act on, held by a watchdog that needs a live board,
   limited so a person can push the panel open against it (F_hold). Accept, and set F_hold?
4. **Cut-out re-arm and trip reset:** K4 re-arms only by a person's reset at each hatch, after every close,
   power-up, e-stop or fault (Ron's preference; the automatic permit is dropped). Accept that a person re-arms each
   hatch after every close? One reset button that also clears a timer run-out, or separate buttons? And after a
   curtain or edge trip: a new CLOSE after the hold-off, or a person's reset?
5. **Controller:** one Rev H per hatch with the hardwired safety circuit, with JP3 re-bridged so IN5 reads OPEN-B,
   nothing on the fan output and no fan (motor at or under 1.2 A); another controller if that does not work.
   And the e-stop motion:
   the hatch moves open on an e-stop.
6. **Curtains:** a light curtain on each face covering the whole swept area, each with its own interface. Accept the
   cost and size question?
7. **Trains in the opening:** with the no-propelling rule withdrawn (D-701), are resistive wheelsets on every car
   (D-702 (3)) the tail-clear proof that gates CLOSE?
8. **Contact detection and force figures:** a monitored contact edge on the fixed jamb, with the closing edge
   standing a gap g clear of it at CLOSED (or, if none fits, accept contact limited only by the clutch until the
   timer runs out). Closing-edge figure F_lim (20 N or less, this note's judgement), closing speed v_close (50 mm/s
   or less proposed), gap g (a few millimetres proposed; an object pressed within the edge's actuation travel is
   held at F_lim or less until the timer runs out, possibly over 2 s), opening figures F_open and v_open (proposed at or under
   F_lim and 100 mm/s).
9. **Panel:** sideways slide preferred; a rising panel only with two independent springs or cords or a fall
   arrester.
10. **Debug:** hatch CLOSE refused in every debug mode.
11. **Reverser (D-554, D-577):** accept that the cut-out sections and their gaps are designed with the reverser
    after the D-525 report, and that no hatch design is final before then.
12. **For riley316 with the site measurements:** hatch 1 headroom (216 or 316 mm, against 220 mm), hatch 2 track
    count, and the opening size from the train outline with the can on its side, measured by the owner (D-644,
    D-664, D-671 (3)).

Already parked, not asked again: when the hatches close (every lap or routed runs only) under D-532 (2); the cable
route and links (PAQ-6, PAQ-8) under Q-184 for the D-525 report, with Ron's advice (a) as this note's assumption.

## 6. What was not checked (UNVERIFIED, with the check each needs)

| Item | Check needed |
|---|---|
| Rev H facts used in 2.6 (IN5 not connected as made, JP3 re-bridged 2-3 frees it, IN6 free, LED stage, pull-downs, fan output on through a reset, input stage, J2 and C1, UART write-only, no DIAG) | Taken from Ron's re-checks and the audit rows; re-read PR #160 `revH/README.md` and `board.py` before any build; whether JP3 is a jumper or a solder bridge |
| Rev H firmware pulsing LED output 2 from its main control loop as a watchdog, holding LED output 1 as the CLOSE level, and whether a hung loop can leave a peripheral pulsing | Firmware task; ESP32 documentation |
| TMC2209: back-drive into an unpowered driver, behaviour with VM removed and VIO present, whether StallGuard can be read back over PDN_UART, cooling at the chosen current | TMC2209 datasheet; BTT module notes |
| NEMA 17 model, rated current and detent torque | riley316's choice; datasheet |
| Force-guided relays K1, K2 (1 NO and 2 NC each), K3 (1 NO, 1 NC), K4a and K4b (3 NO and 3 NC each, per the table in section 3 item 4), the reset relay KR (5 NO, 1 NC), the monitor relay KM (3 NO, 1 NC) and the interposing relays: coil voltage and current, contact ratings, the J2 make onto C1 470 uF, K4's rating against the district or reverser trip current | Relay datasheets; the booster and reverser trip currents (D-577) |
| Inrush limiter or pre-charge for C1 if the relays are not rated for the make | Circuit design (audit L-62) |
| E-stop contact blocks: poles per button (2.7), direct-opening, 24 V DC-13 rating, isolation between the two hatch supplies in ES5 | E-stop datasheet |
| A light curtain small enough for the opening, with self-checking safety outputs (for example to IEC 61496; that standard was not read): resolution, protective height, housing length, output type and test pulses, interface or cascade, output rating | Curtain and safety relay datasheets |
| A monitored contact edge and evaluation unit small enough for the jamb, its actuation travel and force, and the gap g it allows at CLOSED | Edge and unit datasheets; H6, H7 |
| Plain beams in place of a curtain: 38 kHz carrier and TSSP4038 input | Pins and a timer on the hatch controller; D-416 places these on the turnout Mega |
| Holding magnet: hold force against gap, residual hold, coil current, build-up time against the off-delay | Magnet datasheet; H6, H7, H8 |
| Hardware one-shot timer, off-delay, CLOSE request edge stage and its relay, fixed delay t_d, trip and run-out latches that come up set (the run-out latch set-dominant), hold-off, K3 watchdog, K4 latches and the reset stage (KR and its drop-out delay; KM and its indicator; the enable delay TE fed through the button's and KM's NC contacts, back at zero within half KM's release time and held at zero below V_TE; the ready lamp; 2.7 item 2), drivers for the 5 V logic outputs | A circuit design and parts list |
| KM's pick-up and release times at its NC contact (indicator fitted), TE's reset time, detection time t_TE,det and delay, and the threshold V_TE against KM's must-operate voltage | Scope measurements in H17; relay and timer datasheets |
| Reset button with three NO contacts and one NC contact, the NC contact direct-opening if such a button exists; the three diodes onto KM's coil | Button datasheet; circuit design |
| Position switches OPEN-A, OPEN-B and CLOSED and the interposing relays per the 2.5 contact schedule: poles, separate actuators for OPEN-A and OPEN-B, operating force | Switch and relay datasheets |
| Force budget values (section 3 item 3): spring force over the travel, friction, detent, seal, switch forces, clutch setting, damper | Calculation, then H1, H2, H15 |
| Constant-force spring, rotary damper, slip clutch | Datasheets |
| 24 V load per hatch and the supply rating | The load table in 2.6 once the parts are chosen |
| Worst-case stopping distance and stopping time (for t_d), keep-alive locos on the roster, train lengths and grades | S2, S9; the roster; the D-525 report |
| Moving mass m and closing speed v_close; panel stopping time against the near curtain's distance (a hand speed of about 2 m/s, ISO 13855, not read) | Weighing; H3, H4 |
| Hatch 1 headroom; hatch 2 track count; train outline with the can on its side | Site measurements (D-600); the owner's D-644 measurements; Figure 8 of the layout study |
| EN 12453 full table; UL 325 text; A156.19 clause; ISO 13854:2017 table; 16 CFR 1211.7(b)(7) and (b)(8) and 1211.8(c) in full; the 2026 amendment (91 FR 68459) | The paid or full texts |
| A standard giving a contact-force figure for a small powered closure | A search; none was made |
| EX-RAIL on the replacement CSB1: speed 0 for an unknown address; district power-off on an input | The replacement firmware |
| How the CSB1 console and other hand throttles are kept out while the signals are lit | The D-635 design |
