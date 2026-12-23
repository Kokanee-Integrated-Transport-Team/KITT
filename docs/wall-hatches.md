# Wellness room wall hatches: command, interlock, obstruction, power loss and a test oval stand-in

Task `R-wall-hatch` (issue #253, packet `family/R-wall-hatch.md` on `coordination`, D-502). SAFETY research and
design note. **Nothing here is built, bought, powered or cut** (D-215 as amended by D-451, D-481). Ron reviews;
the owner decides. This note feeds the owner's questions Q-155 (command and interlock path) and Q-156
(obstruction, power loss, test oval stand-in).

How to read the sources column. **Source** means a decision, issue, repo file or published standard says it.
**Reasoning** means it is this note's own inference or proposal and needs the owner's decision or a measurement.
Decision numbers are from `decisions.md` on `coordination` as read on 2026-12-23 UTC.

## 1. What is known

| Item | Value | Source |
|---|---|---|
| Count and job | Two hatches, one where the track enters and one where it leaves the wellness room; each closes its wall opening for privacy and sound and lifts when a train comes | #190; L6 confirmed by D-522 |
| Required behaviour | A motor, proof of OPEN and of CLOSED, an interlock so a train does not enter before OPEN is proven and the hatch never closes on a train; power-loss and fault state to be decided | #190; basis of design (BOD) 6.1 |
| Wall | 3-5/8 in steel stud at 16 in, 1/2 in gypsum each side, batt insulation, full height to the underside of slab; **not rated** | #190; layout study table at line 119; D-546 (owner: "15 not rated") |
| Positions | Hatch 1 in W1 (the wellness west wall, under the grid 8 beam, within about 0.75 ft of the pier face): **about 216 mm above the rail for the hatch leaf, frame and motor, less at the haunch**. Hatch 2 in the solid part of the wellness south wall; in Phase I it may pass two tracks (main and the east siding) unless the turnout moves south of the wall. Positions wait for the site measurements | Layout study (L6 row and the hatch 1 note under 6.1); D-600 |
| Height | Rail at about 2.30 m; a wall opening near the ceiling is acceptable if riley316 reviews it | D-523; D-536 |
| Wall backing | Not in the fit-out scope; hatches need surface-mounted frames if the walls close first | D-542 |
| E-stop | An e-stop at every station, hatches named, removing that station's motor power directly; none through the Pi; an e-stop button inside the wellness room | D-509; D-518 |
| Opening size | Set by the train outline with a can; not measured | #190 |
| Trains per lap | Every Phase I lap passes through the wellness room, so both hatches cycle on every lap. In candidate C2 a run passes the room only when routed that way, and the hatches stay closed otherwise | Layout study, Phase I table and C2 |

## 2. Answers to the packet's nine questions

### 2.1 Command and interlock path (Q-155)

What each path covers:

| Path | Covers | Does not cover | Source |
|---|---|---|---|
| A. Through the Pi: the hatch board reports OPEN/CLOSED to the Pi; the Pi starts no leg through the hatch until OPEN is proven and fresh, and refuses CLOSE while the path is reserved, occupied or unknown | Automated runs | A train driven from the CSB1 console or a route started by hand there; any leg already running when OPEN is lost | D-425 (the leg gate covers automated runs only); BOD 6.3; Ron's check MAJOR 2 |
| B. A CSB1 input per hatch, checked by every leg route in EX-RAIL | Every route, whoever started it, Pi online or offline | **Hand-throttle driving from the console**: an EX-RAIL route check does not stop a loco driven by hand | D-511 (4) says this of the same pattern for the unloader: "covers routes, not hand-throttle driving"; `docs/beer-delivery-runs.md:253-255` (DR8 claims routes only) |
| C. Both | Automated runs and console routes | Hand-throttle driving, as B | BOD 6.3; Ron advises C (Q-155) |
| D. A track cut-out on the section before each hatch, its relay closed only while the hatch's OPEN contact is made | **Any loco however driven**, Pi online or offline, debug mode included | Momentum, keep-alive and a loco bridging the gap (D-506's design points); needs stopping room | D-506 (the elevator loading spot's cut-out, same pattern); D-257 (the track lift's relay allowed as an interlock in series: it can only cut what the CSB1 supplies; a hatch relay would need the same ruling) |

**Finding (source):** neither A nor B nor C protects against a train driven by hand from the CSB1 console. Only a
hardware cut of track power ahead of the hatch does, and the owner has already accepted that pattern once (D-506)
and allowed a series relay as an interlock for the track lift (D-257). A track wiring change needs its own design and the owner's
approval of it (D-506).

**Who commands the motor (reasoning on sources):** `CLAUDE.md` says Pi services "never actuate motors or servos
directly"; a Pi-commanded station board needs its own SAFETY decision, as the elevator got D-265 and the fridge
D-437 (Ron's check MINOR 2). The other pattern is a CSB1 command like a turnout (D-228). Either is workable,
because under the design in section 3 the safety of a hand and a train does not depend on who sends OPEN or
CLOSE: the close is gated in hardware (beam and cut-out) and the release is mechanical. This note recommends the
Pi path (the hatch is a station on a Rev H board, like the elevator) with the D-265 conditions, and leaves the
CSB1 path as the owner's alternative.

### 2.2 Obstruction while closing (Q-156, question 13)

**Stop where it is, or stop and reopen.** D-413 stops a turnout in place because points that reverse can derail
a train already on them. A hatch is different: a stop in place can hold a hand or a car pinched between the
panel and the frame. D-482 asks, for the unloader, that the plates "release or stop", and says "a stop that only
cuts power is not enough: with power cut a hand can stay trapped"; D-511 (2) then made the unloader's safe state
"plates open". This note applies that reasoning to the hatch (reasoning: no decision names the hatch): the hatch
must **release, that is stop and reopen**.

The published standards for powered doors and gates point the same way. None of them covers a model railway
hatch; they are used for their principles, not as compliance claims.

| Standard | What it says (as read) | How it is used here |
|---|---|---|
| US 16 CFR part 1211 (incorporates UL 325), automatic residential garage door operators | A closing door that meets an obstruction must **initiate reversal within 2 s** and return to the full open position. A separate 30 s back-up that reopens a door that has not closed applies to operators that do **not** monitor door position | Source for "reverse, not stop" and for the 2 s figure. The hatch monitors position, so the 30 s back-up does not apply to it as such; the close time-out below is this note's own measure, borrowed in spirit ([16 CFR 1211.7](https://www.law.cornell.edu/cfr/text/16/1211.7); [Federal Register 2018-14909](https://www.federalregister.gov/documents/2018/07/13/2018-14909/safety-standard-for-automatic-residential-garage-door-operators/)) |
| EN 12453:2017, safety in use of power operated doors and gates (doors primarily for vehicular use) | The UK HSE describes the force limits as "basically 400 N for crushing and 1400 N for impact" | An upper bound only, for large doors; far above what a hand in a small gap should meet. The full table was not read (paid standard) ([HSE bulletin](https://hse.gov.uk/safetybulletins/revision-standards-powered-doors.htm)) |
| ANSI/BHMA A156.19 (2026 edition current), power assist and low energy power operated doors | 15 lbf (67 N), measured 1 in from the latch edge, as the force required to prevent a **stopped** door from opening or closing | The nearest published figure for a small, slow powered door that people touch. It is a holding-force limit, **not** a crush limit and not a limit for stopping a moving door ([BHMA summary](https://buildershardware.com/ANSI-BHMA-Standards/Hardware-Highlights/A15619-2026-Power-Assist-and-Low-Energy-Power-Operated-Doors)) |
| ISO 13854, minimum gaps to avoid crushing | A gap of at least **25 mm** for a finger and **100 mm** for a hand, wrist or fist | What gap avoids crushing. Read from the 1996 edition's table; the 2017 edition replaced it and was not read ([ISO 13854:1996 sample](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)) |

**Principles taken (reasoning):**

1. Reverse on obstruction; start the reversal within 2 s (16 CFR 1211). This note's tests ask for more: the panel
   back at OPEN within 2 s (test H2), which is stricter than the source.
2. A close time-out: a close that has not reached CLOSED within its normal travel time plus a margin reopens.
   This note's own measure; it is also enforced by a hardware timer, not only firmware (section 3).
3. **A closing-force figure.** This note proposes **20 N or less** of static force at the closing edge. That figure
   is **this note's judgement, not from any standard**: it is well under the A156.19 holding figure (67 N), which is
   itself not a crush limit, and a light panel only has to close an opening and seal it for sound. The owner sets
   the figure; it is measured with a force gauge on the bench (test H1).
4. The panel's closing edge is a crushing point however low the force, because a closing edge cannot keep
   ISO 13854's 25 mm finger gap. So the force limit and the release are the protection there, not the gap.

**How an obstruction is detected.** Compared (reasoning, on the sources named):

| Method | Sees | Fails safe? | Verdict |
|---|---|---|---|
| Beams across the opening, 38 kHz modulated (D-416 type) | A hand, car or can in the opening **before contact**; also a train standing in it | A broken wire or dead emitter reads blocked (D-416). A receiver output shorted to "clear" does **not**: covered by a self-test before each close (pulse the emitter off; the receiver must read blocked) | **Primary.** Gates the close. Placement in section 3: one beam on each wall face, outside the panel's plane, so the panel never breaks its own beam |
| Inherent stall force of the drive (motor, gearing and a hardware current limit chosen so that even fully stalled the edge force is under the figure) | Anything, at contact | Yes, as long as the supply limit holds: no code involved | **Primary at contact** |
| Slip clutch or magnetic coupling | Anything, at contact | It is a part and can seize or be set too tight | Second layer behind the stall force, not the only one |
| Motor current or stall detection in firmware | Contact, after force has built | No: firmware | Third layer |
| Contact edge strip with an end-of-line resistor | Contact along the edge | Yes if monitored | Optional; a strip small enough for this panel was not found or checked |

### 2.3 Power loss (question 15)

| Option | A hand in the opening | A train in or near the opening | Privacy |
|---|---|---|---|
| Stays where it is (lead screw or worm, not back-drivable) | **Held** if the power fails mid-close on it; fails the D-482 reasoning | A hatch stopped part-way blocks the path | Kept |
| **Opens by spring (or counterweight)** | **Released**: the panel moves away from the hand | Path never blocked by a dead hatch | Lost until power returns |
| Closes by spring or weight | Struck and held | Struck | Kept |
| Free to push open by hand | Can be released by the person, if they can reach | A loco cannot push it | Kept, until pushed |

**Answer (reasoning on D-482, D-511 (2) and BOD 6.4):** opens by a spring or counterweight, and is also free to
push open by hand from either side (for a jam, section 3 item 5). It is the only choice that releases a hand and
clears the train path on power loss. Privacy and sound are lost only while power is off. The drive must be
back-drivable (no worm, no lead screw) and the hatch needs power to stay closed. Ron advised "open by spring or
weight" (Q-156).

### 2.4 What gates CLOSE

A CLOSE is refused unless all of these hold (BOD 6.3 and Q-155's wording, with D-001, D-249 and D-400 by analogy):

1. No leg through the hatch is reserved or running (Pi run state).
2. The occupancy of the hatch section and the blocks either side reads clear and fresh; unknown counts as
   occupied (D-001, D-213). **Limits of the BD20 here (from D-506's design points and reasoning):** a BD20 sees
   only current-drawing vehicles, so unpowered cars at a train's tail read clear; and a BD20 upstream of a dead
   cut-out section cannot see a train standing in that section. So BD20 alone is not enough to know the tail has
   cleared (owner question 7).
3. Both opening beams read clear, and have read clear continuously for longer than a coupler gap takes to pass
   (figure to set on the stand-in), and the beams' self-test has just passed.
4. The hatch reads OPEN and not CLOSED, fresh (section 2.5).
5. No e-stop is pressed and the board's STOP line reads run (D-509, D-265).

Items 3 and 5 are also enforced **in hardware**, not only in firmware (section 3 item 3). A CLOSE that is refused
or interrupted leaves the hatch OPEN or reopening; it is not retried by itself. A new CLOSE needs a new command
after the beams read clear (D-413 by analogy: no automatic resume).

### 2.5 Proof of OPEN and CLOSED

- **Two contacts per hatch**, one made only at OPEN and one only at CLOSED, each actuated by the panel itself
  (BOD 6.2, the D-395 turnout pattern).
- **Wiring:** each contact closes a current loop at its position, so an open circuit (broken wire, unplugged
  connector, failed switch) reads **not proven** (D-265's fail-safe pattern; D-001 unknown = not lined).
- **What wiring cannot catch (reasoning):** a contact stuck mechanically in its made position. So OPEN for a train
  needs **two independent proofs**: the OPEN contact made **and** the CLOSED contact not made, plus a plausibility
  check on every move: the OPEN contact must break and the CLOSED contact make (or the reverse) within the travel
  time, or the hatch goes to FAULT and no train is let in. The beams (outside the panel's plane, section 3) prove the
  opening is clear, not where the panel is.
- **States:** OPEN contact made and CLOSED not made = OPEN. CLOSED made and OPEN not = CLOSED. Neither = MOVING
  or UNKNOWN. Both = FAULT. A move that does not show both changes in time = FAULT. Only OPEN lets a train in.
- **CLOSED means sealed:** the CLOSED contact makes only in the last fraction of a millimetre of travel at full
  seal, so a finger in the last few millimetres keeps it from making (reasoning).
- **Freshness:** the hardwired OPEN contact that feeds the cut-out relay and the CSB1 input is a level, as fresh as
  the wire. The copy the Pi reads over J5 carries a heartbeat; older than its expiry it is UNKNOWN (D-400, D-441
  by analogy). The expiry figure belongs to the board's protocol.
- **Beams:** D-416 type (38 kHz modulated, broken wire or dead emitter reads blocked), with the self-test above.

### 2.6 Boards and power

- **Board:** a Rev H board (#160, approved as noted for the Pi link, D-333) on its own 24 V supply, J5 as the only
  link to the Pi through the isolated UART and a USB-to-serial adapter, never the Pi's header (D-267, D-333), a
  local STOP (D-267, Ron's advice), and the firmware stop on a missed heartbeat (D-267). On a lost link the board
  does not stop in place: it removes drive power and the spring opens the hatch (reasoning; D-511 (2) set release
  as the unloader's state on link loss, which settled Ron's check SAFETY 1 for that station).
- **One board for both hatches or one each (reasoning):** both hatches sit on the same through route a few metres
  apart in one room, and a fault in either closes the same route, so one board for both loses no availability.
  It needs two drives, four position contacts, two beam pairs per hatch, two e-stop inputs and two cut-out relay
  drives. **Rev H's free I/O was not checked against that list** (its README is on PR #160, not on `main`).
  Recommend one board for both if the I/O fits, otherwise one each. Ron's #153 reply of 2026-12-21 03:35 ("one
  Rev H board per machine") is about separate machines and does not decide this.
- **Station bus (D-501):** the owner's open question on CAN or Cat cable for BOS-1 may move station links off USB
  later. It does not change the hatch's safety, because the cut-out, the hardware close enable and the release do
  not use the link (reasoning).
- **Power-up:** de-energised, the hatch is open. It does not move after power-up or RESET until the Pi has
  confirmed the train state (D-510 (2)), and reads UNKNOWN until both contacts are read (BOD 6.4).

### 2.7 E-stop

D-509 settles that each hatch has an e-stop that removes its motor power directly and that none runs through the
Pi; D-518 adds a button inside the wellness room. With the design in section 3, removing the drive's power lets
the spring **open** the hatch, which releases a hand (the D-482 reasoning applied to the hatch). Two consequences
the owner should accept knowingly (reasoning):

1. **Motion on an e-stop.** The panel moves open. It moves away from the opening, with its force and speed limited
   (section 3 item 6), but it is motion after a stop is pressed (owner question 3).
2. **An e-stop must not let a train in.** Opening makes the OPEN contact, which would otherwise power the cut-out
   section and let a loco with a stored speed roll into the room. So the hatch e-stop loop is **also in series
   with the cut-out relay coil**, and the cut-out **latches off** whenever OPEN is lost or an e-stop is pressed,
   until a person resets it; and EX-RAIL sets the approaching loco's speed to 0 when the OPEN input drops. This
   follows D-441's principle that a release must not restore stored speeds (D-441 is about the TRACK POWER STOP;
   applying it here is reasoning).

The master e-stop drops track power too (D-509), so a train stops whatever the hatch does.

**Debug mode (CLAUDE.md, D-510 (3)).** `CLAUDE.md` lets debug mode bypass software interlocks, but never the
e-stop, the stop sequence or power-off on a fault; D-510 (3) says a station's own debug mode never bypasses the
hand and pinch protections. In this design the beam gate, the force limit, the hardware close timer and the
release are hardware and no mode reaches them. The firmware stall trip and time-out are pinch protections under
D-510 (3) and stay on in debug. The Pi's software CLOSE gates (leg reserved, occupancy clear) are software
interlocks that track debug mode could bypass; this note asks that hatch CLOSE be refused in every debug mode
(owner question 8).

### 2.8 A stand-in on the test oval

Proposed in two stages, each waiting for the power rules (D-215, D-451) and, for any loco, D-481 (no live laps
with locomotives until the train interlock exists):

1. **Interlock stand-in, no motor.** One test oval block becomes the "hatch section". A hand-moved flap carries
   the OPEN and CLOSED contacts, wired as in 2.5. The OPEN contact drives the latching cut-out relay on the block
   before it (D-506 pattern) and a CSB1 input that the leg route checks; beam pairs sit on each side of the flap.
   This proves the interlock, the broken-wire and welded-relay cases, the console bypass and the stopping margin,
   without a moving panel.
2. **Mechanism on the bench, off the track.** Drive, spring, panel and frame on a bench frame with a force gauge,
   to set and prove the closing and opening forces, the reversal, the hardware timer and power-loss opening (tests
   H1 to H12) before anything goes near the track or a wall.

### 2.9 The wall

The record says W1 is **not rated** (D-546 (5): "D-399's 'rating known' reads as not rated"; the layout study's
wall table). So on the record no firestop is needed. If a hatch ends up in a different wall that is rated, its
opening needs a listed firestop system for that wall and that penetration (reasoning; the packet's item 9). The
owner **disregarded** the landlord consent and code consultant question (D-546 (4)); no structural engineer is
engaged for this scope (D-546 (2)), so how the hatch frames are fixed and who checks them is for the design to
state. Wall backing is not in the fit-out (D-542), so the frames are surface-mounted or the boards are opened
later. Nothing is cut under this task.

## 3. Recommended design

**"Powered closed, spring open, released by removing power."** Reasoning throughout, built on the sources in
section 2; for Ron's review and the owner's decision. The mechanism itself is riley316's area; this section sets
what it must do.

1. **Panel.** A light panel in a surface-mounted frame, moving in the wall's plane. At hatch 1 there is only
   about 216 mm above the rail under the beam soffit (layout study), which may not hold a panel that rises by its
   own height plus a counterweight, so the panel may need to **slide sideways** along the wall or fold; the
   direction is set by the site measurements (owner question 6). A spring (constant-force or similar) biases it to
   OPEN. A counterweight is acceptable only where the panel rises and only in a closed guide tube.
2. **Panel mass (reasoning).** Light enough that its own weight, or a broken spring or cord, cannot put more than
   the force figure on a hand or a car: if the panel falls or slides under its own weight, it is still within the
   limit. A broken spring is detected (the panel does not reach OPEN in time: FAULT, no train let in).
3. **Hardware close enable.** The drive's power passes through a force-guided safety relay whose NC auxiliary
   contact is read back (a welded contact shows as FAULT). Its coil is fed only while all of these hold: the hatch
   e-stop loop and the local STOP are closed; **both beams read clear**; and a **hardware close timer** (started by
   a new CLOSE command, not by firmware keeping it alive) has not run out. Any one of them drops the relay, the
   drive loses power and the spring opens the hatch. This covers a firmware hang with the drive energised.
4. **Beams.** One beam on each wall face, just outside the panel's plane and across the full opening, so the
   panel never breaks its own beams and no muting at CLOSED is needed. A hand reaching into the panel's path from
   either room crosses a beam first. The panel's pocket or slot is enclosed so a finger cannot reach the closing
   edge from inside the frame. Before each close the board pulses each emitter off and checks its receiver reads
   blocked (self-test).
5. **Drive.** A small motor that can only **pull the panel closed** (cord or belt, not a screw), back-drivable,
   with a hardware current limit chosen so that even fully stalled the edge force is under the figure; a slip
   clutch as the second layer. At CLOSED it holds with a force at or under the figure. The panel can also be pushed
   open by hand from either side against the drive (manual release for a jam).
6. **Opening motion.** The spring's opening force and speed are limited too, because the panel opens on every
   power loss and e-stop without warning, near the face of a person on a stepladder (L11 puts every hatch within
   stepladder reach). Pulleys, springs and any counterweight are guarded (reasoning).
7. **Release is de-energising.** Every fault path removes drive power and the spring opens the hatch: either beam
   blocked or failing its self-test, e-stop or local STOP, the hardware close timer, board power loss, missed Pi
   heartbeat or lost link, firmware stall trip or time-out, a FAULT state. No fault path holds the panel where it
   is.
8. **Proof.** OPEN and CLOSED contacts with the move plausibility check (2.5). OPEN for a train = OPEN contact
   made, CLOSED not made, no FAULT.
9. **Train hold, three layers.**
   - **Track cut-out (hardware; covers hand driving):** the feed to the section before each hatch, in each
     direction a train enters, passes through a force-guided relay with a monitored NC contact, closed only while
     that hatch's OPEN contact is made and its e-stop loop is closed, and **latched off** after any loss of OPEN
     until a person resets it. A broken wire, a dropped coil or a lost OPEN leaves the section dead; a welded
     contact shows as FAULT. The section must be long enough that a loco with momentum or keep-alive stops short of
     the panel, and the D-506 points apply (a loco bridging the gap can feed itself from the live side; the BD20
     upstream cannot see it). Lengths are measured on the stand-in.
   - **CSB1 input (EX-RAIL):** each leg route through a hatch refuses to start, or stops at the block before it,
     unless the hatch's OPEN input reads made; EX-RAIL sets the approaching loco to speed 0 when it drops (D-511 (4)
     pattern; Ron's option B).
   - **Pi run logic:** no leg through a hatch starts until the Pi has a fresh OPEN; CLOSE only after the leg has
     cleared and the gates of 2.4 hold (Ron's option A).
10. **Trains in the opening.** No propelling (pushing) through a hatch: a pushed train puts cars into the opening
    before its loco reaches the dead section (reasoning; owner question 7). The tail-clear proof for CLOSE needs
    more than the BD20 (2.4 item 2): end-of-train detection beyond the hatch, resistor wheelsets on the cars, or an
    axle counter.
11. **Board:** one Rev H for both hatches if its I/O fits (2.6), own 24 V supply, J5 only, local STOP, the D-265
    conditions as a Pi-commanded station.

## 4. Tests

H tests on the bench mechanism (stage 2), S tests on the test oval stand-in (stage 1 and later). Every test waits
for the power rules (D-215, D-451) and the yes of the person at the hardware; S tests with a locomotive wait for
D-481.

| Id | Test | Pass |
|---|---|---|
| H1 | Static closing force at the closing edge, force gauge, at three points along the edge, with the clutch locked solid (stall force alone) and then normal | Both at or under the owner's figure (20 N proposed) |
| H2 | Block either beam while closing | Drive relay drops in hardware; panel back at OPEN within 2 s (stricter than 16 CFR 1211's "initiate reversal within 2 s") |
| H3 | Close on a soft test object below the beam line with the firmware halted (simulated hang) | Hardware close timer drops the drive; panel opens |
| H4 | Cut board power mid-close | Panel opens, within the opening force and speed limits |
| H5 | Press the hatch e-stop, then the local STOP, mid-close | As H4; the cut-out latches off and stays off until a person resets it |
| H6 | Stop the Pi heartbeat, then unplug J5 | Drive stops; panel opens; status UNKNOWN at the Pi |
| H7 | Unplug each contact and each beam wire in turn; short each beam receiver output to "clear" | Reads not proven or blocked; the shorted receiver fails the self-test; no CLOSE; no train let in |
| H8 | Make both contacts at once; stick the OPEN contact made and run a close | FAULT; no train let in |
| H9 | Power up with the panel held part-way | No motion until the Pi confirms the train state (D-510 (2)); UNKNOWN until both contacts read |
| H10 | Opening force and speed at the leading edge and at the pulleys | Within the figures the design sets; no exposed pinch point |
| H11 | Break the spring or cord (simulated by removing it) with the panel open | Panel does not exceed the force figure on a test object below it; FAULT reported |
| H12 | Jam the panel part-way and push it open by hand from each side | Opens by hand |
| S1 | Hatch flap not OPEN; start the leg route | Route refuses or holds before the section |
| S2 | Hatch flap not OPEN; drive a loco by hand from the CSB1 console toward it, at its top speed | Loco stops in the dead section short of the flap, with the measured margin |
| S3 | Break the OPEN wire, then press the hatch e-stop, with a loco approaching | Section goes dead and stays dead after the flap is opened again, until reset |
| S4 | Weld (bridge) the cut-out relay's main contact | Monitored NC contact shows FAULT; no leg starts |
| S5 | Request CLOSE with the section occupied, unknown or stale, with a leg reserved, and with an unpowered car standing in the opening | All refused (the last by the beams or the tail proof) |
| S6 | Stale Pi status (stop the board's reports) | Pi reads UNKNOWN; no new leg through the hatch |

## 5. Owner questions that remain

These feed Q-155 and Q-156; Ron frames them for the owner.

1. **Command path (Q-155):** Ron's option C (Pi run logic plus a CSB1 input), **plus a latching track cut-out
   before each hatch**, because C alone does not stop a train driven by hand from the console. The cut-out is a
   track wiring change that needs its own design and approval (D-506) and a D-257-type ruling for a hatch relay.
   And: a Pi-commanded hatch board on the D-265 conditions (recommended), or CSB1-commanded like a turnout (D-228)?
2. **Obstruction and power loss (Q-156):** stop and **reopen** on an obstruction (not stop in place), and **open by
   spring** on power loss, so that removing power is the release. Confirm.
3. **E-stop motion:** with this design an e-stop makes the hatch move open, and latches the cut-out off. Accept,
   or require the panel to stop in place on e-stop and be free to push open by hand?
4. **Closing force figure:** 20 N or less at the closing edge, this note's judgement (no standard gives a figure
   for this case), measured on the bench. Accept, or set another figure?
5. **One board or two:** one Rev H for both hatches if its I/O fits, otherwise one each.
6. **Fit at hatch 1 and two tracks at hatch 2:** about 216 mm above the rail under the grid 8 soffit; a sliding
   or folding panel may be needed. Hatch 2 may pass the main and the east siding. For riley316 with the site
   measurements (D-600).
7. **Trains in the opening:** no propelling through a hatch; and which tail-clear proof (end-of-train sensor,
   resistor wheelsets, axle counter) gates CLOSE?
8. **Debug:** hatch CLOSE refused in every debug mode, so no mode can close a hatch with its software gates off.
9. **When do the hatches close?** Every Phase I lap passes through the room; in C2 the hatches stay closed except
   for runs routed that way (layout study). Closing only when no run is active cuts the number of close cycles
   near people. A service rule, not a design need.
10. **Opening size and the train outline with a can:** to be measured (#190; D-511 (3) uses 45 x 80 mm,
    unmeasured). For riley316.

## 6. What was not checked

- The full EN 12453 force table (paid standard); only the HSE summary was read.
- The current UL 325 text; the 2 s figure is from the US regulation that incorporates it.
- The ANSI/BHMA A156.19 clause text; the 15 lbf figure and its wording are from the BHMA's own summary.
- The ISO 13854:2017 table; the figures are from the 1996 edition.
- Rev H's free I/O (PR #160 README).
- Whether an edge strip, a force-guided relay or a constant-force spring small enough for this hatch exists.
- The checker's reading of this note's draft was used to correct it (section 2.2 wording of 16 CFR 1211 and
  A156.19; beam placement; welded relays; firmware hang; e-stop letting a train in; tail detection; D-546 (4)).
