# Wellness room wall hatches: the Phase 1 motorized design

> **Status, 2026-12-27 (revision 10, PR #290): the motorized hatch design for Phase 1, not yet approved to build.**
> Revision 10 adds riley316's answers of 27 December (section 2A): two door types open until the site is measured,
> his belt drive with no spring, and the safety points that drive raises for the owners. Hatch 2 is frozen (D-819).
> Nothing here is built, bought, powered, printed, framed or cut, and nothing is before the owners approve it.
> Every size and force is an estimate (E) or an assumed value (A) until it is measured or riley316 confirms it;
> nothing is measured on site. The mechanics and the motor board are riley316's area (D-536): no agreement of riley316
> is recorded here until riley316 gives it in writing. No motor runs before the bench emergency stop is built and tested
> (D-756).

Task `R-wall-hatch` (issue #253, for #190). This is the **only hatch design** (D-795; Ron's answer on PR #267,
comment 8075238885). It owns the opening, panel, frame, forces, motion, drawings and hatch tests. The **wiring,
relay and pin names, stops and resets** are in Ron's designs on `coordination`, and this note only refers to them:
`review/lift-and-hatch-design-2026-12-25.md` (4.2 hatch circuit, 4.3 wires and sleeves, 5.3 shutting and opening a
hatch, B20) and `review/emergency-stop-design-2026-12-25.md` (2 every stop, 3 circuit). Where the motor needs
something from that wiring, section 7 states it as a requirement for Ron's design, not as a circuit.

The research of revisions 1 to 8 (standards read, the stop-and-reopen reasoning, the Rev H review, the hardwired
safety circuit and the KR, KM and TE reset stage) is in the history of PR #267, `docs/wall-hatches.md` at
170b0c4. The reset stage there is the fallback if the bought safety relay is not chosen.

How to read it: **(E)** estimate from drawings or decisions; **(A)** assumed part value, not yet confirmed by
riley316 or a datasheet; **source** a decision, review or repo file; **proposed** this note's design, for Ron's
review and the owners' decision.

## 1. What is decided, and what is still pending

| Item | Decision | Source |
|---|---|---|
| Count and job | Two motorized hatches, where the Phase 1 loop enters and leaves the wellness room; each closes its opening for privacy and sound | #190; L6 of D-522; D-795 |
| Phase | Phase 1, the wellness room loop | D-733 |
| Motors | From the start; the hand-pulled first version is dropped | D-795 |
| Walls | Not fire-rated; 3-5/8 in steel stud at 16 in, 1/2 in board each side, not built yet | D-792; D-546 (5); PR #289 |
| People | Trains may run with people in the room; a shut hatch stops the trains | D-751 |
| Track while a hatch is not proven open | **Pending (proposed in Ron's designs):** all track dead, by wire (K4a, K4b, then SR-T); owners to agree (open point 3) | Ron's stop design 3.1; lift and hatch design 5.3 |
| Running | A person starts every run and resets after every stop; deliveries run unattended after acceptance | D-750; D-752 |
| Stops at the hatches | ES3 and ES4 release the magnet (the panel springs open) and cut all track; ES5 in the room is a master stop | Ron's stop design 2 |
| Car outline | A loaded car about 66 mm wide and 80 mm above the rail, the can on its side, axis along the track (E until measured) | D-671 (3); D-644 |
| Approach beams | **Pending:** no separate beam relay in Phase 1, the dead track stops a pushed train too (owners to agree) | Ron's comment on PR #267; D-702 (3) |
| Door type at each location | **Pending:** type A (up into the wall) or type B (sliding), whichever fits once the site is measured | riley316, PR #290, 2026-12-27 (section 2A) |
| Drive | **Pending (riley316's proposal):** NEMA 17, smooth belt with a hand-set tensioner slipping at 20 N both ways, one Rev H each, no spring | riley316, PR #290; conflicts with D-540 and the spring in Ron's 4.2 (section 2A.4) |
| Reset stage | **Pending (proposed by Ron):** a bought safety relay (SR) in place of the KR, KM and TE stage; type not chosen (open point 7) | Ron's comment on PR #267 |

## 2. The design in brief (proposed)

1. **A panel that slides sideways** in a frame on the room face of the wall. Gravity can neither open nor close it.
2. **A spring opens it**; with no power the panel always opens (D-540 points the same way, D-671 (2)).
3. **A motor pulls it shut** through a cord or belt and a **slip clutch** set so the closing edge does not push with
   more than 20 N, on either face, also when the program or the motor board fails (section 5). A seized clutch is a
   single fault the clutch cannot cover; the contact edge and curtains catch it (section 5).
4. **A magnet holds it shut** while fed (Ron's K-MAG). It stays fed with the track dark; a curtain does not release
   it; the OPEN button, a stop, a push of 20 N or less, or loss of power opens the hatch.
5. **Before the panel moves, all track is dead and a wait has run**, and the panel then needs 75 mm of travel
   before its edge reaches the opening (section 6).
6. **Light curtains on both faces, a contact edge on the fixed jamb and a hardware close timer** remove the motor
   feed; the spring then reopens the panel (section 7).
7. **OPEN-A and OPEN-B** (two separate switches) and **CLOSED** report the panel to the safety relay and the hatch
   node (Ron's 4.2, 3.2).

## 2A. riley316's answers of 27 December, and what they change (revision 10)

riley316 answered the seven questions on PR #290 (comments 8111347068 and 8111483681, 2026-12-27), writing
that nothing is measured on site and **nothing is agreed for construction**. This section records only what riley316
wrote, then this note's check of it. Sections 2 to 9 stay as revision 9 until the owners settle the points in 2A.4.
Hatch 2 is frozen (D-819): nothing here changes its drawing, sizes or prices.

### 2A.1 What riley316 wrote

- **Two door types stay open until the site is measured; each location gets one door of whichever type fits.**
  Type A goes up and over into the wall, needs about 14 mm above the opening and closes down onto the sill round
  the rails (quieter, seals better at the track); riley316 drew it earlier for one track at 80 x 84 mm. Type B is this
  note's sliding panel, for where the beam or the wall leaves no room for type A. One location may have to be type
  B because of the beam.
- **Drive, both types:** a NEMA 17 moves the door open and closed through a smooth belt with a hand-set tensioner,
  set so the belt slips at 20 N in either direction. No spring, cord or lead screw. One Rev H board per stepper; 10
  boards are on order.
- **Rails:** no rail gap on either type. Type A has slots in its lower edge for the rails and a foam strip that
  lands on the sill. Type B stops above the rails with a brush below.
- **Values:** no opening spring; the slip value 20 N is a starting value, set and checked on the bench; a magnet
  only if the door has to be held shut with the driver off.
- **Type B:** the parking side can be set on site.
- **Site:** headroom at hatch 1 decides the type there; the loaded can car and the tallest locomotive are not
  measured.

### 2A.2 Type A checked at the hatch 1 opening (E, nothing measured)

Hatch 1 clear opening 125 mm wide, top 110 mm above the rail (section 8). Type A lands on the sill, the top of the
deck piece at about 2285 above the floor (PR #289), so its door is about 110 + 15 = 125 mm of clear height plus a
10 mm lap above: **about 135 mm tall (E)**. The beam is 291 mm above the rail, or 191 mm at the haunch (PR #289, not
measured). How much room the raised door needs depends on how it moves, which riley316's drawing would settle:

| If type A ... | Room it needs | At hatch 1 | Result |
|---|---|---|---|
| tilts up and lies flat in the stud cavity above the opening (how 14 mm above the opening is enough) | Cavity depth at least the door height, about 135 mm | The cavity is 92 mm (3-5/8 in stud); the whole wall 117.5 mm | **Does not fit.** It fits a door up to about 85 mm tall, as in the 80 x 84 mm drawing, which gives about 60 mm clear above the rail, under the 80 mm loaded car. A door in two folding leaves of about 68 mm each might fit: a question for riley316 |
| slides straight up inside the wall | About 135 + 14 = 149 mm above the opening's clear top, so to about 259 mm above the rail | 291 mm to the beam leaves about 32 mm, less the wall's head track and any deflection gap (not known); 191 mm at the haunch is about 68 mm short | **Fits only where the beam is at 291 mm, and only just**; not at the haunch. The opening's head track moves up above the raised door |

**Car overhang:** type A changes neither the clear width nor the height, so the finger gaps of section 8 stand:
29.5 mm each side on the straight, 23.5 mm on a curve near the wall (130 mm clear width then). The 80 x 84 mm
opening leaves about 7 mm each side of a 66 mm car, under the 25 mm finger gap, so it does not suit the
hand-in-opening fix.

**So at hatch 1, type A works only if it slides straight up and the beam there is the 291 mm part; otherwise type
B.** The site headroom (PR #289, section 8, item 9) decides it.

### 2A.3 Hatch 2 (no change, D-819)

Only as a note for later: type A spans the opening in one piece, so it suits one track as well as two; two tracks
need a wider door, so more room above it, which makes the headroom limit tighter. Nothing is drawn or sized for this.

### 2A.4 Safety points in riley316's drive, for riley316 and for the owners

These are questions, not a rejection; the drive is riley316's to choose (D-536). They conflict with recorded
designs, so **the owners decide, through Ron**:

1. **What opens the hatch when power fails or the board dies?** D-540 (SAFETY, owner) gives every machine a
   passive safe state shown with power removed; for this hatch, revision 9 (section 2, item 2) and Ron's design
   (4.2, 5.3; Ron's comment on PR #267 of 2026-12-25) use a spring that opens the panel, and ES3 and ES4 release the
   magnet so the panel springs open. With no spring:
   - **Type B** stays where it was, free to be pushed (an unpowered stepper back-drives). Trains are still safe,
     because all track is dead while the hatch is not proven open (K4a, K4b), but "no power means open" and "a stop
     springs the hatch open" no longer hold. The owners would have to accept "stays put, free to push" as type B's
     passive safe state, or keep a spring.
   - **Type A** tends to fall shut with no power: its weight, about 1.5 N (A: about 0.15 kg), against the
     stepper's detent of about 2 N on a 10 mm pulley (A, UNVERIFIED). That is not a passive safe state as D-540
     words it: it needs a counterweight, a self-locking stage or a brake that holds it open, shown with power off.
2. **Push to open with no power, 20 N or less** (Ron's start values). Type B: stepper detent about 2 N, friction 2,
   seal 1 and detent 2 (A) is about 7 N, inside 20 N if no magnet is fed. Type A must be **lifted**: weight 1.5 +
   stepper detent 2 + friction 2 is about 5.5 N (A), also inside 20 N. **With a magnet fed**, a push must overcome
   the magnet too: at 22 N (section 5) it is over 20 N for both types, so a magnet that must yield to a 20 N push
   would be about 13 N or less (A). Without a magnet, holding shut with the driver off rests on the detent alone.
3. **Can type A drop on a hand or a train?** Descending, the edge pushes with the belt slip force **plus** the
   door's weight: about 21.5 N at a 20 N slip, so the slip would be set lower going down, or the door
   counterweighted. Unpowered, the door may fall onto a hand or a car standing in the opening; the force is small
   (its weight), but it traps the hand until lifted. The curtains and the contact edge still cut the feed, but
   they cannot stop a fall.
4. **Can a hand-set belt tension be the force limit?** A smooth belt slips at a force that depends on its tension
   and on the belt-to-pulley friction, which changes with dust, wear, glazing and humidity (E). Tension set by
   hand has no upper bound except the motor's stall force, about 40 N (A, section 5): if the belt starts slipping
   in normal service, the natural fix is to tighten it, which raises the limit. In section 5 that is the "clutch
   set too high" case, but more exposed. Proposed for riley316: a fixed-preload spring tensioner, locked and
   marked, in place of a hand screw; BT2 at commissioning and at every interval; the contact edge and curtains
   kept as the cover for a slip set too high. Belt stretch lowers the slip force (the door may not close: safe;
   the close timer runs out).
5. **Opening is now driven, not sprung**, so the opening edge (toward the pocket at type B, upward at type A) is
   also limited by the belt slip; condition 8 of section 5 is then set by the slip, not by the spring.

### 2A.5 Still open

The door type at each location (site headroom first); type A's motion and size at 110 mm clear; the spring
question (2A.4, 1) for the owners; the magnet; the tensioner; the measured car outline and the tallest
locomotive. Section 5's numbers assume a spring and are kept until the owners decide 2A.4.

## 3. Wall openings, both hatches (every size an estimate)

The openings are urgent because the walls are not built yet: framed with the wall, not cut later. They must be
agreed with riley316 (D-536); the questions to riley316 are on PR #290.

Drawings, one per hatch, each with both wall faces, a plan section and a section through the track:
- [HW-1, hatch 1](wall-hatches/HW-1-hatch-1-opening.svg): north wall (W1), under beam 8, one track.
- [HW-2, hatch 2](wall-hatches/HW-2-hatch-2-opening.svg): south wall, two tracks after the turnout.
- Made by [make_openings.py](wall-hatches/make_openings.py) (needs matplotlib); the sizes are set at its foot.

**What the sizes are based on (E):**

| Input | Value | Source |
|---|---|---|
| Wall | 3-5/8 in (92.1 mm) steel stud at 16 in (406 mm), 1/2 in board each side: 117.5 mm | #190; D-546 (5) |
| Heights | Rail 2300, deck top 2285, deck underside 2267 above the floor | Track supports draft (PR #289), "Height stack" |
| Widest car | The can car: a 66 mm (2 5/8 in) can on its side, about 80 mm (3 1/8 in) above the rail; deck 13 mm above the rail | D-671 (3); rolling stock draft on `coordination`; to be measured (D-644) |
| Longest car | An 85 ft passenger car (PASS-01): about 0.30 m long, truck centres about 0.21 m, body about 37 mm wide (prototype figures scaled) | D-704; D-710 |
| Smallest curve near a hatch | 0.46 m (18 in), the smallest the makers allow for these cars | Rolling stock draft |
| Clear height | **110 mm (4 3/8 in) above the rail**: the 80 mm car plus a 25 mm finger gap plus 5 mm. Ron's start value was 100 mm; see section 8 | Proposed |
| Finger gap | At least 25 mm between the car outline and the frame, all round | ISO 13854 (1996 table, read for revision 2) |
| Overlap | The open panel parks 75 mm (3 in) beyond the opening edge | Ron's start value |
| Hatch 2 tracks | About 95 mm (3 3/4 in) apart at the panel, 120 to 200 mm at the other face, crossing on a slant; turnout moved 0.17 m (7 in) towards B | Ron's comment; turning design section 3 |

**Overhang of the longest car (E).** On a curve of radius R a car with truck centres L and body length B swings in
at its middle by (L/2)² / 2R and out at its ends by ((B/2)² - (L/2)²) / 2R. At R = 0.46 m the 85 ft car swings
about 12 mm each way, so its half-width becomes about 18 + 12 = 30 mm. The can lies between the can car's trucks
(0.14 m apart), so it swings in only, about 5.3 mm, taken as 6: half-width 33 + 6 = 39 mm. **The can car governs.**

**Sizes (E):**

| | Hatch 1 (HW-1) | Hatch 2 (HW-2) |
|---|---|---|
| Tracks | One, straight (PR #289) | Two, diverging from the turnout inside the room |
| Clear opening at the panel, width | **125 mm (5 in)** = 66 + 29.5 each side; 130 mm if a curve comes within a car length of the wall | **250 mm (10 in)** = 95 + 2 x 39 + 38.5 each side |
| Clear opening, height | **143 mm (5 5/8 in)**, from the deck underside (2267) to 110 above the rail (2410) | Same |
| Rough opening in the wall (framed) | **150 x 153 mm (6 x 6 in)**, sill 2262, head 2415 | **350 x 153 mm (14 x 6 in)**: 200 + 2 x 39 + 36 each side, for the spread through the wall |
| Panel | 165 mm (6 1/2 in) wide, laps the opening 20 mm each side | 290 mm (11 3/8 in) wide |
| Side room for the open panel | About 260 mm beyond the opening edge: 75 overlap + 165 panel + 20 jamb | About 385 mm: 75 + 290 + 20 |
| Frame on the room face, along the wall | **About 465 mm (18 1/4 in)**, with about 60 mm for drive, clutch and spring | **About 715 mm (28 in)** |
| Clear above the frame | To the beam: 191 mm at the haunch, 291 elsewhere (PR #289, E): 41 mm spare above a 40 mm top guide at the haunch | Not known: site list |

**Framing, studs and backing (E).** A stud on each side of the rough opening (the stud layout shifted to suit,
rather than a stud cut), steel track as sill and head, and backing between the studs from 2100 to 2500 above the
floor across the whole frame length plus one stud bay, on the room face (PR #289 asks for the same band). D-542
keeps backing out of the fit-out scope, so the owners would have to change it for these two openings. The other face
gets a 20 mm trim. Which side each panel parks on is set on site, clear of the track, the bypass turnout at hatch 1
and anything in the wall.

**Cable sleeves (E).** Three sleeves through the wall below the sill, inside the stud bay, as Ron's 4.3 names them:
**T** (track, 25 mm (1 in) trade size), **L** (12 V, 24 V, stops and alarm, 32 mm (1 1/4 in)), **D** (data,
25 mm). T at least 50 mm from the others; no 120 V. Nothing passes through the moving panel. The sizes are this
note's estimate from the cables Ron lists (W2, W4, W8, W9, W30, W71, W80).

**Not settled here:** what carries the track through the wall and how the panel passes the rails (section 4, open
for riley316); hatch 2's real track geometry (the drawing takes straight legs from a point 270 mm inside the room,
about 143 mm at the other face; the rough opening covers Ron's 200 mm); the bypass turnout about 0.2 m from hatch 1
(PR #289), which must clear the frame and the parked panel; the site checks, which the track supports task puts on
its site list (PR #289, section 8); the heights of locomotives and other cars, taken as under the can car's 80 mm
until measured (D-644).

## 4. Panel, frame and drive (proposed; the drive is riley316's to choose)

Drawing: [HW-3, motorized hatch, proposed layout](wall-hatches/HW-3-motorized-hatch-layout.svg), hatch 2 as the
example. It shows only what does not depend on riley316's answers; the drive, clutch, spring and damper are a box.

- **Panel:** a light flat panel, about 4 mm thick (A), lapping the opening 20 mm at each side and 10 mm above and below,
  running in a top and a bottom guide 40 mm deep. Moving mass with its carriage about 0.21 kg at hatch 1 and
  0.33 kg at hatch 2 (A: 4 mm sheet of density about 1.3, plus 0.05 kg).
- **Hard stop** at CLOSED: the panel stops on the frame, not on the magnet, so the magnet does not pull at full
  force on something caught in the seal. CLOSED makes only on the hard stop.
- **Seal:** a brush strip each side of the panel, for light and sound.
- **Contact edge on the fixed jamb**, with the panel's closing edge stopping a gap g (a few millimetres, A) short
  of it at CLOSED, so a normal close does not press it.
- **Pocket guard:** a brush or lip at the pocket mouth, where the opening panel draws back into the frame, because
  the panel opens without warning near the face of a person on a stepladder.
- **Switches:** OPEN-A and OPEN-B on separate actuators at the open end, each made only with the panel fully back;
  CLOSED at the hard stop (Ron's 3.5: OPEN-A 2 contacts, OPEN-B 2, CLOSED 1).
- **Curtains:** one on each wall face, covering the area the closing edge sweeps, with self-checking safety
  outputs (UNVERIFIED that one this small exists; plain beams are not enough, because a broken wire can read clear).
- **Drive (riley316):** a motor that can only pull the panel shut, back-drivable, through a slip clutch, with the
  spring opening it. Assumed for the numbers in section 5: a NEMA 17 stepper on the motor board's driver, a 10 mm
  radius pulley, current at or under 1.2 A (A). Its feed (J2 on Rev H, Ron's 3.3) is broken by the safety relay;
  nothing is switched in the motor phase leads.
- **Damper:** a one-way rotary damper acting on opening only, so the spring cannot slam the panel open; the motor
  sets the closing speed, so no closing damper is needed (A).
- **Track through the wall and the panel past the rails: open, for riley316.** The panel's plane crosses the rails
  just outside the room face. Options to weigh: a short rail gap at the panel plane with the panel's lower edge in a
  slot below the rail head; notches in the panel round the rails (light and sound leak); or the panel stopping just
  above the rails with a fixed brush below. A rail gap must not derail a car at speed and must not short a booster
  output; whichever is chosen is tested on the bench (BT13). What carries the track through the wall is a short
  deck piece on the sill, isolated from the shelf ends (which stop 20 mm short, PR #289); its fixing is riley316's.

## 5. Forces, with numbers (assumed values marked A)

The closing edge must not push with more than **20 N (4.5 lbf)**, on either face, also when the program or the
motor board fails (Ron's item 4; the figure was first proposed in this note's revision 2 as its own judgement). The
clutch holds this while it works; a seized clutch is caught by the contact edge and curtains (table below). Nobody at a switch can see a hand on the other side of the wall. A push of 20 N
or less must open a shut hatch, with and without power.

**Values (A), none confirmed by riley316 or a datasheet:**

| Symbol | Meaning | Hatch 1 | Hatch 2 | Basis |
|---|---|---|---|---|
| F_s | Spring, constant-force, opening direction, ±10 % over the travel | 10 N | 10 N | Ron's start value |
| F_f | Friction in guides, brushes and cord | 2 N | 2 N | A |
| F_d | Stepper detent at the cord, driver off: 20 mN.m on 10 mm | 2 N | 2 N | A |
| F_r | Magnet residual hold after power-off | 0.5 N | 0.5 N | A |
| F_sw | Switch operating forces met by the panel | 1 N | 1 N | A |
| F_seal | Seal force at the hard stop | 1 N | 1 N | A |
| F_c | Clutch slip force at the cord | **20 N** | **20 N** | Proposed. Ron's 25 N slip link was for the hand version; with a motor, 20 N gives margin both ways |
| F_m | Magnet hold at zero gap | 22 N | 22 N | Ron's start value |
| m | Moving mass on the panel side of the clutch | 0.21 kg | 0.33 kg | A, section 4 |
| v_close, v_open | Closing speed; opening speed | 50, 100 mm/s | 50, 100 mm/s | Ron's start values |
| k | Stiffness of the test object at the edge | 10 N/mm | 10 N/mm | Placeholder; the owner sets it |

**Conditions, with these values** (hatch 2, the heavier, shown; hatch 1 is the same or easier):

| # | Condition | Sum | Margin |
|---|---|---|---|
| 1 | Opens with no power, every position: F_s,min > F_f + F_d + F_r + F_sw | 9 > 2 + 2 + 0.5 + 1 = 5.5 | 3.5 N |
| 2 | Closes, every position up to the hard stop: F_c > F_s,max + F_f + F_seal + F_sw | 20 > 11 + 2 + 1 + 1 = 15 | 5 N |
| 3 | Static edge force: F_c - F_s,min <= 20 | 20 - 9 = 11 | 9 N |
| 4 | Closing impact on the test object: (F_c - F_s,min) + v_close x sqrt(m x k) <= 20 | 11 + 0.05 x 57.4 = 13.9 (hatch 1: 13.3) | 6.1 N |
| 5 | Holds shut: F_m > F_s,max + F_seal | 22 > 12 | 10 N |
| 6 | **Push to open, magnet fed** (friction and detent resist it): F_m + F_f + F_d - F_s,min <= 20 | 22 + 2 + 2 - 9 = 17 | 3 N |
| 7 | Push to open, no power: F_r + F_f + F_d - F_s,min <= 20 | below zero: it opens by itself | - |
| 8 | Opening edge force: (F_s,max - F_f) + v_open x sqrt(m x k) <= 20 | 9 + 0.1 x 57.4 = 14.7 | 5.3 N |

The driver is off at CLOSED (Ron's rule for machine boards that the feed is off at rest fits this); if it were
on, the clutch slip force would take the place of F_d in condition 6, and 20 + 22 + 2 - 9 would be far over 20.

**Allowed range of each value, the others as in the table** (the edge of each range is where a condition fails):

| Value | Assumed | Allowed | Condition that sets the edge |
|---|---|---|---|
| F_s | 10 N | 6.7 to 14.5 N (±10 % applied) | 6 (push) below; 2 (close) above |
| F_c | 20 N | 15 to 26 N | 2 below; 4 (impact) above |
| F_m | 22 N | 12 to 25 N | 5 below; 6 above |
| F_f | 2 N | up to 5 N | 6 (push), then 1 (opens unpowered) at 5.5 N |
| F_d | 2 N | up to 5 N | 6, then 1 at 5.5 N |
| v_close | 50 mm/s | up to about 155 mm/s for the force; 50 mm/s is kept for the run-on (section 6) | 4 |
| m | 0.33 kg | up to about 1.2 kg | 8 (opening edge); 4 alone would allow about 3 kg |

**What happens to the 20 N limit if a value is wrong:**

| If | Effect | Caught by |
|---|---|---|
| Spring too weak (under about 6.7 N) | The edge force stays under 20 N, but the push to open rises over 20 N; under about 6 N the panel may not open with no power | BT1, BT4; the panel not reaching OPEN in time is a FAULT and no train is let in |
| Spring too strong (over about 14.5 N) | The panel does not close; the close timer runs out (safe). Opening edge force rises: at a 20 N spring, condition 8 gives about 24 N | BT2, BT8 |
| Clutch set too high (over about 26 N) | **Edge force over 20 N** | BT2 at commissioning and at every interval; the contact edge and curtains still cut the motor feed on contact |
| Clutch seized | **Edge force up to the motor's stall force**, about 40 N for a 0.4 N.m motor on 10 mm (A): a single fault the clutch alone does not cover | Contact edge and curtains cut the feed; the spring reopens; BT11 shows it; BT2 at every interval finds a stiff clutch |
| Magnet too strong (over about 25 N) | Push to open over 20 N with power on; no effect without power | BT4 |
| Friction high (over about 5 N), for example a dirty brush | Push to open over 20 N; at 5.5 N the panel may stall part-way with no power | BT1, BT4 at every interval |
| Speed or mass higher than assumed | Closing: twice the mass or twice the speed still gives under 17 N. Opening: twice v_open gives about 20.5 N, so v_open stays at 100 mm/s or less | BT3, BT8 |
| Program or board fault: driver at full current, switches ignored, motor never stops | Force is still set by the clutch, not by the program; the close timer and the edge cut the feed | BT10 |
| Test object stiffer than 10 N/mm | The impact term grows with sqrt(k): at 40 N/mm it doubles, about 16.7 N closing; the opening edge then reaches about 20.5 N, so v_open would drop to about 90 mm/s | The owner sets k; BT3 and BT8 at that k |

**Motor and damper sizes (A).** At F_c = 20 N on a 10 mm radius the clutch slips at 0.2 N.m, so the motor needs
more than that at 50 mm/s (48 rpm on that pulley). A one-way damper holding opening to 100 mm/s against 9 N needs
about 90 N.s/m at the panel, 0.009 N.m.s per radian on the pulley. Ratings only; riley316 chooses the parts.

## 6. Motion, and keeping the panel from a rolling train (proposed)

**Closing**, after Ron's 5.3 steps 1 and 2 (trains stopped and held, every train at least D from a panel, "may
close" given, magnet fed):
1. The close request makes **all track dead first**, before the panel moves (requirement W2 in section 7).
2. A fixed **wait t_w = 1.5 s** runs from the track **proven** dead (the rest contacts of K4a, K4b and SR-T), not
   from the close request: the slower cut of all track takes up to 0.2 s at
   hatch 2 (turning design 6.2; stop design 3.4), and a train rolls on about 1 s with no stored power (E, Ron's
   review). The motor feed is enabled only after t_w (W3).
3. The panel closes at **50 mm/s or less**. It travels the **75 mm overlap** before its edge reaches the opening:
   another 1.5 s. From the track going dead to the edge entering the opening is therefore at least 3 s.
4. Travel to CLOSED: hatch 1 about 220 mm, 4.4 s; hatch 2 about 345 mm, 6.9 s. The **close timer** cuts the feed
   and latches if CLOSED is not reached within 1.5 times that: **6.6 s and 10.4 s** (A; far under the 30 s upper
   bound of 16 CFR 1211.7(b)(8)(i), read for revision 2).
5. At CLOSED the driver is switched off; the magnet holds.

Locomotives with stored power (keep-alive) are not covered by these figures and stay barred from the wellness loop
until their run-on is measured (Ron's review; S tests).

**Opening:** the OPEN button, a stop or loss of power releases the magnet, and a push of 20 N or less overcomes it
(Ron's 5.3 step 4); the spring
opens the panel at 100 mm/s or less (the damper); hatch 1 takes at least about 2.2 s and hatch 2 about 3.5 s. Then
a person looks and resets (Ron's 5.3 steps 5 and 6: RESET 1 or 2, then RESET T).

**Obstruction while closing:** a curtain trip, a contact-edge trip or the close timer cuts the motor feed and
latches; the back-drivable drive lets the spring reopen the panel to OPEN (stop and reopen: the reasoning of
revision 2 on D-482 and D-511 (2), and 16 CFR 1211.8(a)). The edge force meanwhile is limited by the clutch
(section 5).

## 7. What the motor needs from Ron's wiring (requirements, not a circuit)

Ron's 4.2 is drawn for a hatch pulled by hand. D-795 asks for part 4 and 5.3 to change for the motor. This note
asks that design to provide, by wire and with no computer in the path:

| # | Requirement | Why |
|---|---|---|
| W1 | The motor feed (J2) is opened by ES3 or ES4, by any master stop, by either curtain's safety output, by the contact edge unit's output, and by the close timer | Each stops the panel; the spring reopens it |
| W2 | A close request drops K4a and K4b (and with them SR-T) **before** the motor feed can close | All track dead before the panel moves (section 6) |
| W3 | A fixed hardware delay t_w (1.5 s, A) from the track **proven** dead (rest contacts of K4a, K4b and SR-T) to the motor feed being allowed | Run-on of a train with no stored power |
| W4 | A trip of a curtain, the edge or the close timer **latches** the motor feed off until a person's reset; the panel does not start again when the hand moves away | Ron's first review of PR #267, finding 3 |
| W5 | K-MAG stays on with the track dark and is not released by a curtain while CLOSED; released by the OPEN button, a stop, or loss of power | Ron's comparison: the magnet must stay on with the track dark; a person reaching near a shut hatch must not make it spring open |
| W6 | The driver is off at CLOSED and at OPEN (feed off at rest) | Condition 6 in section 5 |
| W7 | The close timer is armed only with OPEN-A and OPEN-B both made at the start, and a weld in its own relay blocks the next close | Revision 2 to 7 reasoning on welded contacts |
| W8 | The hatch board (Rev H, Ron's 3.3) only informs: it can ask to close and step the motor, but cannot close the feed, skip t_w or hold the magnet on its own | D-001-type rule: no computer in a stop |
| W9 | **Proposed for the hand-in-opening case (section 8):** a curtain trip on either face while the hatch is open also drops K4a and K4b | Stops a passing train when someone reaches in; owners to decide |

## 8. People at the hatches (D-751)

Trains may run with people in the wellness room, so no protection here assumes the room is empty. The panel's
protection (curtain on each face, contact edge, 20 N clutch, release, pocket guard) works with a person at either
face.

**The case that was not covered: a hand in an open opening while a train passes.** The curtains stop the panel, not
the train. Proposed:
1. **Keep a 25 mm finger gap all round** between the car outline and the frame: sides 29.5 mm at hatch 1 and
   38.5 mm at hatch 2 (section 3); and the clear height raised from Ron's 100 mm to **110 mm above the rail**, so a
   finger above an 80 mm load is not caught against the head (100 mm left only 20 mm).
2. **The train's own force is small** (E): an HO locomotive's pull is limited by wheel slip to the order of 1 to
   2 N, and a 0.5 kg train at 0.3 m/s carries about 0.02 J; with the 25 mm gap there is nothing to crush against.
   UNVERIFIED: measure the pull of the heaviest locomotive (BT-S1).
3. **Optional, for the owners:** W9 in section 7, a curtain trip while open also cuts the track. It stops every
   train whenever someone reaches into an opening, and needs RESET 1 or 2 and RESET T each time.

This note recommends 1 and 2, with 3 left to the owners.

## 9. Bench test plan, one hatch (proposed)

**Before any motor runs:** the bench emergency stop is built and tested (D-756, Ron's stop design 4.3 test sheet).
The board runs on its own bench supply (D-264, D-756 (1)). The test waits for the owners' yes, and each motor run
needs the yes of the person at the hardware. Rig: one hatch's frame and panel on a 117.5 mm wall mock-up, both faces
reachable; the safety relay, K4a and K4b stand-ins with a lamp on each output in place of track; a force gauge
reading peak force, 0 to 50 N, with a 10 N/mm spring head (k); a scale for push forces; a timer or scope; a 25 mm
finger probe. From revision 7's H1, H2, H4, H7, H8, H11, H12, H15 and Ron's B20.

| # | Test | Pass |
|---|---|---|
| BT1 | Unpowered, driver off: spring force at five positions; friction both ways (slow push with the gauge); detent; residual magnet hold | Condition 1 holds with margin; values recorded against section 5 |
| BT2 | Clutch slip force at the closing edge, at the driver's highest current, at ten positions, on each face | Peak 20 N or less everywhere; repeat at every interval |
| BT3 | Closing impact on the k gauge at v_close, at three positions, on each face | Peak 20 N or less |
| BT4 | Shut, magnet fed, driver off: push to open at the edge with the scale; same with all power removed; something 2 mm thick in the seal | 20 N or less fed; opens by itself unfed; CLOSED does not make with the object, the magnet does not pull on it |
| BT5 | Remove all power at ten positions while closing and at CLOSED; press the stop at the same places (Ron's B20) | Opens every time; no magnet hold left; time to OPEN recorded |
| BT6 | Break each curtain mid-close, on each face, and remove the hand | Motor feed off at once and stays off (latched); panel back at OPEN; restart only after a person's reset |
| BT7 | Press the contact edge mid-close and at the end of travel; check the gap g at CLOSED | Feed off and latched; a normal close does not press the edge |
| BT8 | Opening speed and opening edge force on the k gauge; finger probe at the pocket mouth | 100 mm/s or less; 20 N or less; the probe is not drawn in |
| BT9 | Block the panel mid-travel (gauge in the way) | Close timer cuts the feed within its figure, latched; force 20 N or less meanwhile |
| BT10 | Program faults: a test program that drives full current to CLOSED and ignores the switches; reset and hang the board mid-close | Force still 20 N or less; feed cut by the timer or edge; panel reopens; the board cannot close the feed, skip t_w or hold the magnet (W8) |
| BT11 | Clutch locked with a test pin (single fault), closing on the k gauge | The edge and curtains cut the feed; peak recorded and reported to the owners (expected over 20 N: section 5) |
| BT12 | OPEN-A, OPEN-B and CLOSED: each stuck made and stuck open; panel jammed part-way with one OPEN switch stuck | Close refused or FAULT in each case; track-output lamps stay off (no false OPEN) |
| BT13 | Track stand-in: close request with the lamps on | Lamps off before the motor feed closes; t_w measured from lamps off to first motion, 1.5 s or more; edge reaches the opening edge 3 s or more after lamps off |
| BT14 | 500 close and open cycles, then BT2, BT3 and BT4 again | Same passes; nothing loose or worn through |
| BT15 | Shut, magnet fed, track-output lamps off for 10 minutes; break each curtain while CLOSED (W5); if W9 is adopted, break each curtain while OPEN | Magnet holds throughout and the panel stays shut; with W9, the lamps go off and stay off until RESET |
| BT-S1 | Later, on the layout with a loco (waits for the power rules): pull of the heaviest loco against a fixed gauge in the opening | Recorded; used in section 8 |

The track tests (stopping distance, run-on, cars-leading, both sides) stay with Ron's stop design tests (ST3,
ST4) and the turning design.

## 10. Open points

**Material list and prices:** [wall-hatches/materials-and-prices.md](wall-hatches/materials-and-prices.md) (2026-12-25,
shop prices with sources; the mechanism is not priced until riley316 chooses it).

**For riley316**, after his answers of 27 December: type A's motion and size at 110 mm clear (section 2A.2), and
the questions in 2A.4. Asked earlier (PR #290, comment 8075745321): the opening sizes; room for the drive, spring and damper,
and which side each panel parks; the drive and what limits the edge force; how the panel passes the rails and what
carries the track; spring, magnet and damper values; the top guide at the hatch 1 haunch; the measured car outline.

**For the owners**, through Ron:
1. Accept the 20 N closing-edge figure (this note's judgement since revision 2, used in Ron's list; no standard read gives one for this case) and the
   test object stiffness k.
2. A hatch that opens on power loss or any master stop ends privacy in the room: accept (both designs say yes).
3. Dead track while a hatch is not proven open, in place of the beam cut of D-702 (3), in Phase 1.
4. The two wall openings, framed with the walls; D-542 changed to allow backing at them.
5. The clear height of 110 mm above the rail (section 8) in place of 100 mm.
6. The hand-in-opening case: accept 1 and 2 of section 8, or add W9.
7. The bought safety relay in place of the reset stage of revision 7.
8. Keep-alive locomotives barred from the wellness loop until measured.

9. riley316's drive with no opening spring (section 2A.4): accept "stays put, free to push" as type B's passive
   safe state under D-540, or keep a spring; type A needs a hold (counterweight, self-locking stage or brake).
10. A hand-set belt tension as the 20 N limit, or a fixed, locked tensioner (section 2A.4, 4).

**For Ron's wiring design:** W1 to W9 (section 7). If the spring goes, ES3 and ES4 no longer spring the hatch open.

## 11. Not checked (UNVERIFIED), with the check each needs

| Item | Check |
|---|---|
| Every value marked (A) in sections 4 and 5 | riley316's choice, datasheets, then BT1 to BT4 |
| A light curtain small enough, with self-checking safety outputs | Curtain datasheet |
| A contact edge and evaluation unit small enough for the jamb, and the gap g | Datasheets; BT7 |
| Magnet hold against gap and residual hold | Datasheet; BT4, BT5 |
| Run-on of trains (1 s assumed) and the slower cut (0.2 s) | Ron's ST3, ST4 |
| Car outline, locomotive heights, loco pull | D-644 measurements; BT-S1 |
| All opening sizes, the stud layout, the beam at hatch 1, the headroom at hatch 2, hatch 2's track geometry | Site visit (PR #289 site list); the final track plan |
| 85 ft car and can car dimensions | Manufacturers' figures or measurement |
| ISO 13854 finger gap (1996 table; 2017 edition not read) | The current text |
