# Wellness room wall hatches: command, interlock, obstruction, power loss and a test oval stand-in

Task `R-wall-hatch` (issue #253, packet `family/R-wall-hatch.md` on `coordination`, D-502). SAFETY research and
design note. **Nothing here is built, bought, powered or cut** (D-215 as amended by D-451, D-481). Ron reviews;
the owner decides. This note feeds the owner's questions Q-155 (command and interlock path) and Q-156
(obstruction, power loss, test oval stand-in). Revision 2 answers Ron's review (`review/pr267-review-2026-12-23.md`
on `coordination`).

How to read it. **Source** means a decision, issue, repo file, review record or published standard says it.
**Reasoning** means it is this note's own inference or proposal and needs the owner's decision or a measurement.
**UNVERIFIED** (D-527) marks a hardware fact or part that has not been checked against its datasheet or the part
itself; section 6 lists each with the check it needs. Decision numbers are from `decisions.md` on `coordination`
as read on 2026-12-23 UTC. "Audit" means the physical connection audit in `system-review.md` on `coordination`.

## 1. What is known

| Item | Value | Source |
|---|---|---|
| Count and job | Two hatches, one where the track enters and one where it leaves the wellness room; each closes its wall opening for privacy and sound and lifts when a train comes | #190; L6 confirmed by D-522 |
| Required behaviour | A motor, proof of OPEN and of CLOSED, an interlock so a train does not enter before OPEN is proven and the hatch never closes on a train; power-loss and fault state to be decided | #190; basis of design (BOD) 6.1 |
| Passive safe state | Every machine has a passive safe state, proven with power removed, under rated load with 24 V removed, before any motor run. Affects the Rev H stations. The hatches are not named in it; this note reads them as covered (question for Ron, section 5) | D-540 |
| Wall | 3-5/8 in steel stud at 16 in, 1/2 in gypsum each side, batt insulation, full height to the underside of slab; **not rated** | #190; layout study table at line 119; D-546 (5) |
| Route | Combined route revision 2: the wellness route leaves the north straight at T-L, runs up through the lounge, through hatch 1, the room and hatch 2, into the east leg at T-E. It is a **reversing section with an auto-reverser**: insulated gaps just north of T-L and **between hatch 2 and T-E**, about 34 ft (10.5 m) between them. A train may run through it in either direction. No reversing hardware is fixed until the D-525 report | D-549, D-554; layout study 6.3b (lines 559-575); D-577 |
| Hatch 1 | In W1 under the grid 8 beam, within about 0.75 ft of the pier face: about 216 mm above the rail for leaf, frame and motor, less at the haunch. The study gives about 316 mm elsewhere with no reason for the difference | Layout study (hatch 1 note); audit L-87 (line 1518) |
| Hatch 2 | In the wellness south wall. Revision 2 puts the station sidings on the east leg, which suggests one track through hatch 2; not confirmed against Figure 8 | Layout study 6.3b; Ron's review, "Not checked" |
| Height | Rail at about 2.30 m; a wall opening near the ceiling is acceptable if riley316 reviews it; headroom is evaluated after the site measurements | D-523; D-536; D-600 |
| riley316's hatch concepts | A lead-screw slab that lifts 95 mm and needs 220 mm above the rail, holding with power off (#173 comment 7936992884 item 5); a low-headroom slab that closes by its own weight and holds open with power off (#173 comment 7939025114 item 4) | Audit P-47 (line 1388) and line 2667 |
| Wall backing | Not in the fit-out scope; frames are surface-mounted if the walls close first | D-542 |
| E-stop | An e-stop at every station, hatches named, removing that station's motor power directly; none through the Pi; one inside the wellness room (ES5); ES3 and ES4 at the hatches | D-509; D-518; audit line 2680 |
| Cables | No cable route into the wellness room exists; cables cannot run through a moving leaf. Ron's advice for PAQ-8: through the fixed hatch frames, boards outside the room | Audit PA-38 (line 1702), PAQ-8 (line 1873) |
| Link length | Hatch 1 is 8.6 m and hatch 2 7.7 m from a print-area Pi by track route, beyond one USB segment | Audit L-20, PA-16 |
| Opening size | Set by the train outline with a can; not measured (D-511 (3) uses 45 x 80 mm, unmeasured) | #190 |
| When the hatches cycle | Whether the wellness room is on every lap or on routed runs only waits for the D-525 report | D-532 (2) |

## 2. Answers to the packet's nine questions

### 2.1 Command and interlock path (Q-155)

| Path | Covers | Does not cover | Source |
|---|---|---|---|
| A. Through the Pi: the hatch board reports OPEN/CLOSED to the Pi; the Pi starts no leg through the hatch until OPEN is proven and fresh, and refuses CLOSE while the path is reserved, occupied or unknown | Automated runs | A train driven from the CSB1 console or a route started by hand there; a leg already running when OPEN is lost | D-425 (the leg gate covers automated runs only); BOD 6.3; Ron's BOD check MAJOR 2 |
| B. A CSB1 input per hatch, checked by every leg route in EX-RAIL | Every route, whoever started it, Pi online or offline | Hand-throttle driving from the console. **And no CSB1 pin is free for it today**: with the 8874 shield all ten header pins are taken; without it about five are free and already contested by the stop beams (BC-301 needs 6 to 8). The CSB1 header is 3.3 V, not 5 V tolerant | D-511 (4) ("covers routes, not hand-throttle driving"); `docs/beer-delivery-runs.md:253-255`; audit line 1566 and BC-301 (line 2801) |
| C. Both | Automated runs and console routes | Hand-throttle driving, as B; B's pin problem | BOD 6.3; Ron advises C (Q-155) |
| D. A track cut-out on the section before each hatch, its relay closed only while the hatch is proven OPEN | Any loco however driven, Pi online or offline, debug mode included; needs no CSB1 pin | Momentum, keep-alive, a loco bridging the gap, and a stored speed when power returns (section 2.7); needs stopping room | D-506 (the elevator loading spot's cut-out, same pattern); D-257 (the track lift's series relay, allowed as an interlock: it can only cut what the CSB1 supplies; a hatch relay needs the same ruling); audit line 2815 (a cut-out needs no CSB1 pin) |
| E. A CSB1-side EX-RAIL handler that powers off the district when the block before a hatch reads occupied while the hatch is not OPEN | Any loco, Pi offline | It is software on the CSB1 (D-228, D-001), needs the OPEN state at the CSB1 (B's pin problem), and the BD20 cannot see a loco in a dead section | Ron's review hazard-10 (suggested as a weaker alternative) |

**Finding.** Sourced: options A, B and C do not stop a train driven by hand from the console (D-425, D-511 (4),
Ron's BOD check). **Reasoning:** the only hardware means found here that does is D, a cut of track power ahead of
the hatch; E is a weaker software alternative. A track wiring change needs its own design and the owner's approval
(D-506).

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
reopen**. D-540 (a passive safe state proven with power removed) points the same way if it covers the hatches.

Published standards for powered doors and gates. None covers a model railway hatch; they are used for their
principles, not as compliance claims.

| Standard and scope | What it says (as read) | How it is used here |
|---|---|---|
| US 16 CFR part 1211 (incorporates UL 325); automatic **residential garage door** operators | 1211.7(b)(1)(i): the inherent entrapment system "shall initiate reversal of the door within 2 seconds of contact with the obstruction". 1211.7(b)(7)(i): an operator that monitors actual door position must reverse and return to full open if the operating profile "differs from the originally set parameters". 1211.7(b)(8)(i): a 30 s rule, for operators that do **not** monitor position. 1211.8(a): an external photoelectric or edge sensor makes the door reverse and return to "the fully open position", with no time in seconds. 1211.8(c): the operator monitors an external device "at least once during each close cycle" and treats an open or short circuit in its wiring as a fault (a closing vertical door opens) | (b)(1)(i): reverse on **contact** within 2 s (test H4). (b)(7)(i): source for this note's move plausibility check and close time-out. 1211.8(a): reverse to fully open on a sensor trip (test H3, no time from the source). 1211.8(c): source for monitoring the curtain every close. The 30 s rule does not apply (the hatch monitors position). Read at [16 CFR 1211.7](https://www.law.cornell.edu/cfr/text/16/1211.7) and [1211.8](https://www.law.cornell.edu/cfr/text/16/1211.8); the pages note an amendment at 91 FR 68459 (2026-10-30), not read |
| EN 12453:2017; power operated doors, gates and barriers in reach of persons, **primarily for vehicular use** | The UK HSE describes the force limits as "basically 400 N for crushing and 1400 N for impact", as maxima | An upper bound only; the full table was not read (paid standard) ([HSE bulletin](https://hse.gov.uk/safetybulletins/revision-standards-powered-doors.htm)) |
| ANSI/BHMA A156.19 (2026 edition current); **power assist and low energy power operated swing doors** | 15 lbf (67 N), 1 in from the latch edge, as the force required to prevent a **stopped** door from opening or closing | A holding-force figure, **not** a crush limit, and for swing doors, not sliding or rising panels ([BHMA summary](https://buildershardware.com/ANSI-BHMA-Standards/Hardware-Highlights/A15619-2026-Power-Assist-and-Low-Energy-Power-Operated-Doors)) |
| ISO 13854; **safety of machinery**, minimum gaps to avoid crushing (crushing only) | A gap of at least **25 mm** for a finger and **100 mm** for a hand, wrist or fist | What gap avoids crushing. Read from the 1996 edition's table; the 2017 edition replaced it and was not read ([ISO 13854:1996 sample](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)) |

**Principles taken (reasoning):**

1. Reverse to fully open on a sensor trip (1211.8(a)), and start reversal within 2 s of contact (1211.7(b)(1)(i)).
2. A close time-out and a move plausibility check (1211.7(b)(7)(i)), enforced also by a hardware timer (section 3).
3. Monitor the sensor every close and treat a wiring fault as a trip (1211.8(c)).
4. **A closing-force figure of 20 N or less** at the closing edge. This figure is **this note's judgement**: none of
   the four standards read gives a figure for this case, and no search was made for one that does (for example
   power-window or body-region contact-force limits, UNVERIFIED). The owner sets the figure; it is measured with a
   force gauge (test H2).
5. A closing edge cannot keep ISO 13854's 25 mm finger gap, so the force limit, the curtain and the release are
   the protection there, not the gap.

**How an obstruction is detected** (reasoning, on the sources named):

| Method | Sees | Fails safe? | Verdict |
|---|---|---|---|
| A **light curtain on each wall face** covering the whole area the panel's closing edge sweeps, with self-checking safety outputs (UNVERIFIED that one this small exists) | A hand, car or can anywhere in the swept area, before contact | If it self-checks and its outputs drop on any internal or wiring fault (UNVERIFIED per part); a plain break-beam receiver may read clear on a broken wire (audit PA-9) | **Primary.** One beam per face is a line, not a curtain: a hand above or below it reaches the edge unseen (Ron's review hazard-07, V-sources-new-1) |
| Stall force of the drive | Anything, at contact | **Not firmware-independent on Rev H**: the TMC2209's phase current is set by its Vref trimmer only because the current firmware never writes its UART; firmware could raise it, and Rev H's boot output reaches the driver's UART pin at every reset (audit P-35, PA-50) | A layer, not the guarantee. Test H2 is run with the driver at its highest current |
| Slip clutch or magnetic coupling in the drive train | Anything, at contact | A part that can seize or be set too tight; no code involved | **The firmware-independent force limit**, checked at every commissioning (test H2) |
| Firmware stall or current detection | Contact, after force has built | No: firmware | Third layer |
| Contact edge strip with an end-of-line resistor | Contact along the edge | Yes if monitored | Optional; UNVERIFIED that one small enough exists |

### 2.3 Power loss (question 15)

| Option | A hand in the opening | A train in or near the opening | Privacy |
|---|---|---|---|
| Stays where it is (lead screw or worm; riley316's first concept) | **Held** if power fails mid-close on it | A hatch stopped part-way blocks the path | Kept |
| **Opens by spring (or counterweight)** | **Released** | Path never blocked by a dead hatch | Lost until power returns |
| Closes by its own weight (riley316's low-headroom concept, as far as the audit's summary goes) | Struck, unless the weight alone is under the force figure | Struck, unless the close is prevented while a train is present | Kept |
| Free to push open by hand | Released by the person, if they can reach | A loco cannot push it | Kept, until pushed |

**Answer:** opens by a spring (or a guided counterweight), and can also be pushed open by hand from either side.
Sources: D-540 (a passive safe state proven with power removed, if it covers the hatches), D-482 and D-511 (2) by
analogy, BOD 6.4; Ron advised "open by spring or weight" (Q-156). It is the only option that releases a hand and
clears the train path on power loss. Both of riley316's concepts on #173 differ from it (section 5, question 2).
The drive must be back-drivable, and the hatch needs power to stay closed (section 3 item 4 holds it).

### 2.4 What gates CLOSE

A CLOSE is refused unless all of these hold (BOD 6.3, Q-155's wording; D-001, D-249 and D-400 by analogy):

1. No leg through the hatch is reserved or running (Pi run state).
2. The occupancy of the hatch section and the blocks either side reads clear and fresh; unknown counts as
   occupied (D-001, D-213). A dead district or dead cut-out section reads unknown, so CLOSE is refused after a trip.
   **Limits (D-506's design points and reasoning):** a BD20 sees only current-drawing vehicles, so unpowered tail
   cars read clear, and a BD20 upstream of a dead cut-out section cannot see a train in that section. BD20 alone
   does not prove the tail has cleared (section 5, question 7).
3. Both curtains read clear, have read clear continuously for a set time (longer than a coupler gap takes to pass;
   **a firmware time check, not a proof**: D-001 treats unknown as occupied, so this needs the tail proof of item 2
   as well), and passed their check at the start of this close (1211.8(c)).
4. The hatch reads OPEN, fresh (section 2.5).
5. No e-stop is pressed and the board's STOP line reads run (D-509, D-265).

**In hardware** (section 3): the curtains' safety outputs and the e-stop act on the motor supply directly; items 1,
2 and the time part of 3 are firmware and Pi checks only. A refused or interrupted CLOSE leaves the hatch OPEN or
reopening and is not retried by itself (D-413 by analogy).

### 2.5 Proof of OPEN and CLOSED

- **Two position switches per hatch**, one made only at OPEN and one only at CLOSED, each worked by the panel
  itself (BOD 6.2, the D-395 turnout pattern). Each has **separate contact poles for each circuit it feeds**
  (Rev H input, cut-out relay coil, and the CSB1 if B is used), so the 24 V safety circuit, the Rev H inputs and
  the CSB1's 3.3 V domain do not share a contact (audit PA-42 lists the isolation domains). UNVERIFIED that a
  multi-pole switch of this size exists.
- **Wiring:** each contact closes a current loop at its position, so an open circuit reads **not proven** (D-265's
  fail-safe pattern; D-001).
- **Two proofs for OPEN, in hardware too:** the cut-out coil is fed through the OPEN switch's normally open pole
  **and** the CLOSED switch's normally closed pole, so a stuck OPEN contact with a panel jammed part-way does not
  power the section unless the CLOSED switch also fails (Ron's review hazard-11, V-sources-new-3). In firmware, every
  move must show the OPEN contact break and the CLOSED contact make (or the reverse) within the travel time, or the
  hatch goes to FAULT and no train is let in (1211.7(b)(7)(i)).
- **States:** OPEN made and CLOSED not = OPEN. CLOSED made and OPEN not = CLOSED. Neither = MOVING or UNKNOWN.
  Both = FAULT. Only OPEN lets a train in.
- **CLOSED means sealed:** the CLOSED switch makes only at full seal, so a finger in the last few millimetres keeps
  it open (reasoning).
- **Freshness:** the hardwired OPEN contact into the cut-out is a level, as fresh as the wire. The copy the Pi reads
  over J5 includes a heartbeat; older than its expiry it is UNKNOWN (D-400, D-441 by analogy).

### 2.6 Boards, links and power

- **One controller per hatch** (D-527; audit PA-34, L-77: one Rev H has one TMC2209 and cannot drive two hatches).
  Owner question 5 of revision 1 is withdrawn.
- **Rev H per hatch, with a separate safety circuit.** Rev H as made has 5 inputs (6 if JP3 is re-bridged, losing
  the fan), one stepper output, 2 LED outputs and 1 fan output, and its J6 STOP is read by firmware only (audit line
  1568; Ron's review V-hazard-14). It cannot hold the whole design. So the safety functions live in a **separate
  hardwired safety circuit per hatch** (section 3 item 4), and Rev H runs the motor and reports. Rev H I/O per hatch
  (all UNVERIFIED against PR #160's schematic for level, drive and pin use):

  | Rev H pin (as made) | Use |
  |---|---|
  | IN1 | OPEN switch (Rev H pole) |
  | IN2 | CLOSED switch (Rev H pole) |
  | IN3 | Both curtains clear (the safety circuit's status output, a separate contact from its safety output) |
  | IN4 | Safety circuit healthy: the read-back contacts of K1, K2 and the cut-out relay K4 in series, all at rest |
  | IN5 (shared with fan via JP3) | Cut-out latched off |
  | LED output 1 | CLOSE request into the safety circuit's timer |
  | LED output 2 | OPEN request: drops the holding magnet |
  | J3 stepper | Drive motor, through K1 and K2 |
  | J6 STOP | Local STOP (firmware) in addition to the hardwired e-stop |
  | J5 | Link to the Pi (D-333) |

  Rev H's fan output is then unused for a fan; whether the board needs it is UNVERIFIED. If Rev H's LED outputs
  cannot switch the safety circuit's inputs, or the pin levels do not fit, Rev H is not possible here and another
  controller is needed (section 5, question 5).
- **Supply:** each hatch's Rev H and its safety circuit run from that hatch's own 24 V supply (D-333, D-242), with
  the e-stop contacts directly in the motor and magnet supply (section 3 item 4). Supply model UNVERIFIED (audit
  line 2667, Rev H README).
- **Where:** both boards **outside the room**, with motor, switch, curtain and magnet leads through a channel in
  the **fixed** hatch frame, never the moving leaf (PAQ-8 option (a), Ron's advice; audit PA-38). Owner question.
- **Link to the Pi:** at 8.6 m and 7.7 m the J5 link is beyond one USB segment, so the USB-to-serial adapter sits at
  the board with a short J5 lead and a station hub is fed through an active repeater, or the enclosure moves, or a
  station bus is chosen (audit PA-16; owner question PAQ-6; D-501). The hatch's safety does not use the link.
- **Power-up:** de-energised, the hatch is open. It does not move after power-up or RESET until the Pi has
  confirmed the train state (D-510 (2)), and reads UNKNOWN until both switches are read (BOD 6.4).

### 2.7 E-stop and the cut-out

D-509: each hatch's e-stop removes its motor power directly; none runs through the Pi; D-518 adds ES5 inside the
room. In this design the e-stop's contacts sit **directly in the motor and holding magnet supply**, not only on a
relay coil, so a welded relay contact cannot defeat it (Ron's review V-hazard-14). With power removed the spring
opens the hatch. Consequences (reasoning):

1. **Motion on an e-stop.** The panel moves open, with its force and speed limited (section 3 item 7). Owner question.
2. **An e-stop or a fault must not let a train in, and a normal close must not need a person.** The cut-out relay
   K4 follows the two-proof OPEN (2.5) and the e-stop loop. It **latches off** when OPEN is lost **while no close is
   in progress** (that is, while the safety circuit's close timer is not running), or when an e-stop is pressed.
   A normal close starts the timer first, so OPEN is lost during a close and K4 drops without latching, and re-arms
   when OPEN is proven again. A broken OPEN wire, a stuck or failed switch, or an e-stop with the hatch open latches
   K4 off until a person resets it (test S3). The timer is hardware and starts only from OPEN (section 3 item 4),
   so firmware cannot keep the latch from setting by sending CLOSE without a real close starting. The reset button
   is at hand height beside the hatch's board, outside the room, not at the 2.3 m track.
3. **Stored speed (D-441 principle, applied by reasoning).** When a dead section is powered again, a DCC decoder
   may resume its last speed. EX-RAIL can set speed 0 only for a loco it knows the address of (a route's loco); for
   a loco on a hand throttle it has no address to act on (Ron's review hazard-10). So for hand driving the rule is
   procedural: the person at the throttle sets speed 0 before the reset. No hardware means of preventing a resumed
   speed was found. Owner question.

The master e-stop drops track power too (D-509).

**Debug mode** (`CLAUDE.md`; D-510 (3)). Debug may bypass software interlocks, never the e-stop, the stop sequence or
power-off on a fault; a station's own debug mode never bypasses the hand and pinch protections. The curtains,
e-stop, timer, relays, clutch and holding magnet are hardware and no mode reaches them. The firmware stall trip and
time-out stay on in debug (D-510 (3)). The Pi's software CLOSE gates (leg reserved, occupancy) are software
interlocks that track debug mode could bypass, so this note asks that hatch CLOSE be refused in every debug mode.

### 2.8 A stand-in on the test oval

Two stages, each waiting for the power rules (D-215, D-451) and, for any loco, D-481:

1. **Interlock stand-in, no motor.** One test oval block becomes the hatch section. A hand-moved flap has the OPEN
   and CLOSED switches, wired as in 2.5; the safety circuit's cut-out relay K4 and its latch feed the block before
   it (D-506 pattern); a light curtain or beam pairs sit on each side of the flap. It proves the interlock, the
   broken-wire, stuck-switch and welded-relay cases, the latch and re-arm, the console bypass and the stopping
   margin, without a moving panel. A reversing section is not on the test oval; the reverser cases wait for its
   design (D-577).
2. **Mechanism on the bench, off the track.** Panel, spring, drive, clutch, holding magnet, curtains and safety
   circuit on a bench frame with a force gauge; **H1 (passive safe state, D-540) first**, before any motor run.

### 2.9 The wall

The record says W1 is **not rated** (D-546 (5): "D-399's 'rating known' reads as not rated"). On the record no
firestop is needed; if a hatch ends up in a rated wall, its opening needs a listed firestop system for that wall
(reasoning; packet item 9). The owner **disregarded** the landlord consent and code consultant question (D-546 (4))
and engaged no structural engineer for this scope (D-546 (2)), so the design states how the frames are fixed and
who checks them. Wall backing is not in the fit-out (D-542). Nothing is cut under this task.

## 3. Recommended design

**"Powered closed, held closed by a magnet, spring open, released by removing power."** Reasoning throughout,
built on section 2; for Ron's review and the owner's decision. The mechanism is riley316's area; this section sets
what it must do. Every named part is UNVERIFIED until its datasheet is read (section 6).

1. **Panel.** A light panel in a surface-mounted frame, moving in the wall's plane. At hatch 1 there is about
   216 mm above the rail (or 316 mm; L-87), against riley316's 220 mm for a 95 mm lift, so the panel may need to
   **slide sideways** or fold; set by the site measurements (D-600). A spring biases it to OPEN; a counterweight
   only where the panel rises and only in a closed guide tube.
2. **Panel mass.** Light enough that its own weight, or a broken spring or cord, cannot put more than the force
   figure on a hand or a car. A broken spring shows as the panel not reaching OPEN in time: FAULT, no train let in.
3. **Drive.** A small motor (a NEMA 17 on Rev H J3, model UNVERIFIED) that can only **pull the panel closed**
   (cord or belt), back-drivable, through a slip clutch set under the force figure. Whether the spring
   back-driving an unpowered TMC2209 and stepper generates a harmful voltage into the driver is UNVERIFIED; if it
   does, K1 and K2 break the motor phases rather than the driver supply, or a clamp is fitted.
4. **Safety circuit, per hatch, hardwired, on the hatch's 24 V supply** (all parts UNVERIFIED):
   - **E-stop contacts** (ES3 or ES4, and ES5 in the room, D-509, D-518) directly in series with the motor supply
     and the holding magnet supply.
   - **K1 and K2**, two force-guided relays in series in the motor path, each with a read-back contact. Their coils
     are fed only while: both curtains' safety outputs read clear, the close timer is running, and the e-stop loop
     is closed. A weld in one still leaves the other to drop; a weld shows on Rev H IN4 and blocks the next close.
   - **Close timer:** a hardware one-shot started by Rev H's CLOSE request **only while the OPEN switch is made**;
     further CLOSE edges are ignored until the panel has been proven OPEN again. It runs for the normal travel time
     plus a margin. If it runs out before CLOSED, it **latches the safety circuit off** until a person resets it, so
     a firmware loop that keeps sending CLOSE gets one limited attempt, not a series (Ron's review V-hazard-13).
   - **Holding magnet** (Ron's review hazard-02): at CLOSED the motor is switched off (the timer ends) and a small
     electromagnet on the frame holds the sealed panel. Its supply runs through the e-stop contacts, the CLOSED
     switch's own pole and a normally closed contact of an OPEN-request relay K3 (worked by Rev H LED output 2). The
     curtains do not act on it, so a person reaching near a closed hatch does not make it spring open in their
     face. A holding magnet's force falls steeply with the gap, so it cannot clamp a finger left in the gap
     (reasoning; magnet force-gap curve UNVERIFIED). Power loss, an e-stop or an OPEN request drops it and the
     spring opens the hatch.
   - **Cut-out relay K4**, force-guided with read-back, per 2.7: coil through the OPEN switch's NO pole, the CLOSED
     switch's NC pole and the e-stop loop, with the latch and reset of 2.7.
5. **Curtains.** One light curtain (or a set of beams) on each wall face, just outside the panel's plane, covering
   the whole area the closing edge sweeps, with self-checking safety outputs into K1 and K2's coil supply and a
   separate status output to Rev H IN3. They are checked at the start of each close (1211.8(c)). The panel's pocket
   is enclosed so a finger cannot reach the edge from inside the frame. Whether a curtain this small with such
   outputs exists is UNVERIFIED (section 5, question 6).
6. **Release.** Every fault removes motor and magnet power and the spring opens the hatch: a curtain trip, e-stop,
   timer run-out, board power loss, missed Pi heartbeat or lost link (firmware drops the magnet and the CLOSE
   request, D-267), firmware stall trip, FAULT. No fault path holds the panel where it is. The panel can be pushed
   open by hand from either side (a jam).
7. **Opening motion.** The spring's opening force and speed are limited and the pulleys, spring and any
   counterweight are guarded, because the panel opens without warning near the face of a person on a stepladder
   (L11).
8. **Train hold.** (a) **Cut-out K4** before each hatch, on **both sides** of each hatch, since a train may run
   through the reversing section either way (D-554). (b) Pi run logic (option A). (c) A CSB1 input (option B) only
   if a pin plan frees a pin (audit line 1566). EX-RAIL sets speed 0 only for a route's loco (2.7).
9. **Cut-out sections and the reverser** (D-554; design waits for D-577; all UNVERIFIED): each cut-out section is
   fed from the reverser's output through K4, with its own insulated gaps that are not the reverser's gaps. The
   section between hatch 2 and the reverser gap south of it may be too short to stop a loco; the gap positions and
   lengths are set with the reverser design. Points to check then: a loco bridging a cut-out gap while the reverser
   swaps polarity (the dead side has no polarity to clash with; a live-to-live bridge across a cut-out gap is the
   same polarity inside the section, reasoning); the reverser's trip leaving a train stopped in an opening (the
   section reads unknown, so CLOSE is refused, 2.4 item 2); the longest train against the section length (no train
   length is recorded).
10. **Trains in the opening.** No propelling (pushing) through a hatch. CLOSE needs a tail-clear proof beyond the
    BD20 (2.4 item 2): end-of-train detection beyond the hatch, resistor wheelsets, or an axle counter.

## 4. Tests

H tests on the bench mechanism, S tests on the test oval stand-in. **H1 runs first, before any motor run (D-540).**
Every test waits for the power rules (D-215, D-451) and the yes of the person at the hardware; S tests with a
locomotive wait for D-481.

| Id | Test | Pass |
|---|---|---|
| H1 | **Passive safe state (D-540), 24 V removed, before any motor run.** Release the panel from CLOSED and from points part-way | The spring opens it fully every time, within the opening force and speed limits; it can be pushed open by hand from either side |
| H2 | Static closing force at the closing edge, force gauge, three points along the edge, with the TMC2209 at its highest current setting | Clutch slips at or under the owner's figure (20 N proposed) |
| H3 | Break each curtain at the top, middle and bottom of the swept area while closing | K1 and K2 drop in hardware; panel returns to fully open (1211.8(a); no time in the source; the time is recorded) |
| H4 | Curtains bypassed with a test jumper; close on a soft test object | Reversal starts within 2 s of contact (1211.7(b)(1)(i)) by clutch slip and firmware stall trip |
| H5 | Hold the firmware halted mid-close; then make firmware send CLOSE repeatedly | Timer runs out once, latches the circuit off; repeated CLOSE starts nothing until a person resets and OPEN is proven |
| H6 | Reach CLOSED; wait past the timer; break each curtain | Panel stays closed on the magnet (no spring-open in a face); no motor current |
| H7 | Put a 25 mm test rod in the gap and run a close | CLOSED does not make; magnet cannot hold the rod; panel reopens on the timer |
| H8 | Cut board power, then press each e-stop, mid-close and at CLOSED | Panel opens within the opening limits; K4 latches off |
| H9 | Weld (bridge) K1, then K2, then press the e-stop mid-close | Motor power is removed by the e-stop contacts; IN4 reports the weld; next CLOSE refused |
| H10 | Stop the Pi heartbeat, then unplug J5 | Magnet and CLOSE request dropped; panel opens; Pi reads UNKNOWN |
| H11 | Unplug each switch and curtain wire in turn; short each curtain status output to "clear" | Not proven or tripped; the safety output still drops K1 and K2; no CLOSE; no train let in |
| H12 | Make both switches at once; stick the OPEN switch made and jam the panel part-way | FAULT; K4 stays off (CLOSED NC pole); no train let in |
| H13 | Power up with the panel held part-way | No motion until the Pi confirms the train state (D-510 (2)); UNKNOWN until both switches read |
| H14 | Remove the spring or cord with the panel open | Panel's fall stays under the force figure on a test object; FAULT |
| H15 | Opening force and speed at the leading edge and the pulleys | Within the design figures; no exposed pinch point |
| S1 | Hatch flap not OPEN; start the leg route | Route refuses or holds before the section |
| S2 | Hatch flap not OPEN; drive a loco by hand from the console toward it at its top speed, from each side | Loco stops in the dead section short of the flap, with the measured margin |
| S3 | With the flap OPEN and no close running, break the OPEN wire, then (separately) press the e-stop, with a loco approaching | K4 drops and latches; stays off after the flap is opened again, until reset |
| S4 | Normal close and open cycle five times | K4 drops during each close and re-arms on OPEN with no reset |
| S5 | Bridge K4's main contact | Read-back shows FAULT on IN4; no leg starts |
| S6 | Request CLOSE with the section occupied, unknown, stale or dead, with a leg reserved, and with an unpowered car standing in the opening | All refused |
| S7 | Stale Pi status | Pi reads UNKNOWN; no new leg through the hatch |

## 5. Owner questions that remain

These feed Q-155 and Q-156; Ron frames them for the owner.

1. **Command path (Q-155):** a cut-out (K4) on both sides of each hatch, plus Pi run logic (A). Option B's CSB1
   input only if a pin plan frees a pin; Ron's option C as written needs one. The cut-out needs its own design and
   approval (D-506) and a D-257-type ruling. Pi-commanded hatch board on the D-265 conditions?
2. **Obstruction and power loss (Q-156):** stop and **reopen** on an obstruction; **spring open** on power loss.
   If D-540 covers the hatches this is already decided. Both of riley316's #173 concepts (a slab that holds with
   power off; one that closes by its own weight) differ from it.
3. **Hold closed:** a holding magnet that the curtains do not act on, so a closed hatch does not spring open when
   someone reaches near it; the e-stop and power loss still open it. Accept?
4. **Cut-out latch and stored speed:** K4 latches off only on an abnormal loss of OPEN or an e-stop, re-arms by
   itself after a normal close, and needs a person to reset otherwise. A hand-throttle loco may resume its speed
   when power returns: accept the procedural rule (speed 0 before reset)?
5. **Controller:** one Rev H per hatch with the hardwired safety circuit, if its pins fit the list in 2.6; another
   controller if not. And the e-stop motion: the hatch moves open on an e-stop.
6. **Curtains:** a light curtain (or several beams) on each face covering the whole swept area, in place of one beam
   per face. Accept the cost and size question?
7. **Trains in the opening:** no propelling through a hatch; which tail-clear proof gates CLOSE?
8. **Closing force figure:** 20 N or less, this note's judgement.
9. **Cable route (PAQ-8):** boards outside the room, leads through the fixed hatch frames (Ron's advice (a)).
10. **Debug:** hatch CLOSE refused in every debug mode.
11. **Reverser (D-554, D-577):** accept that the cut-out sections and their gaps are designed with the reverser
    after the D-525 report, and that no hatch design is final before then.
12. **For riley316 with the site measurements:** hatch 1 headroom (216 or 316 mm, against 220 mm), hatch 2 track
    count, the opening size and the train outline with a can.

When the hatches close (every lap or routed runs only) is already parked under D-532 (2).

## 6. What was not checked (UNVERIFIED, with the check each needs)

| Item | Check needed |
|---|---|
| Rev H pin levels and LED output drive for the 2.6 list | PR #160 schematic and README: IN1 to IN5 input type and pull-ups, LED output current and voltage |
| TMC2209 current with firmware writing the UART; back-drive into an unpowered driver | TMC2209 datasheet (PDN_UART, IHOLD/IRUN, VM loss); BTT module notes |
| NEMA 17 model and rated current for the hatch | riley316's choice; datasheet |
| Force-guided relays K1, K2, K4 and the OPEN-request relay K3 at this size and coil voltage | A relay datasheet with mechanically linked contacts |
| A light curtain small enough for the opening, with self-checking safety outputs (for example to IEC 61496; that standard was not read) | Datasheet: resolution, height, output type, wiring-fault behaviour |
| Plain beams in place of a curtain: 38 kHz carrier and TSSP4038 input on Rev H | Pins and a timer on the hatch controller; D-416 places these on the turnout Mega |
| Holding magnet: hold force against gap | Magnet datasheet force-gap curve |
| Hardware one-shot timer and latch | A circuit design and parts list |
| Multi-pole position switches | A switch datasheet |
| Constant-force spring, edge strip | Datasheets |
| Hatch 1 headroom; hatch 2 track count | Site measurements (D-600); Figure 8 of the layout study |
| EN 12453 full table; UL 325 text; A156.19 clause; ISO 13854:2017 table; the 2026 amendment to 16 CFR 1211 (91 FR 68459) | The paid or full texts |
| A standard giving a contact-force figure for a small powered closure | A search; none was made |
| EX-RAIL on the replacement CSB1: speed 0 for an unknown address; district power-off on an input | The replacement firmware |
