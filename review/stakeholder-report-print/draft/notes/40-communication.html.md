# Notes: 40-communication.html
Same short names as in 15-overview.html.md.

## Text page
- USB only, isolators: D-267, D-327, D-686. DCC on the rails one way, throws and aspects: D-228, D-320, D-412.
- Network cable (CAN), computer only listens: D-400. Contents: DR3 D.1.3; detectors on the huts D-587.
- Lift cable: messages from FS 5.4. Stops are wired and never through the Pi: D-509.
- Ordering for now at KITT LINK or the order station, app later: D-501. No incoming connections: D-544, D-553.
- Cable to the lifts: DR3 D.2.7; about 5 m per USB cable is UNVERIFIED there (U-18). Proposal for one shared cable: D-702 (2), FS 5.4; Ron's reading, not confirmed.
- Holding the train at unloading: Q-193 PQ-301 and PQ-305, open (DR3 D.2.8). At loading the rail cut is already decided (D-506), so the page asks only about unloading. "Main computer only" goes against D-511 (4); listed only because DR3 lists it.
- Block light data: PQ-408, D-735, fig/turnout-hut-wires.png.

## Diagram
- Order of messages: DR3 A.2.2, FS 7.5, shortened. Turnout proof before driving: D-249, D-587. Reader at A and B on the lift's own controller: D-741.
- Train leaves when the unloader is proven clear; TAKEN only closes the order: D-744.
- RONALD stops: FS section 8 no. 7 (0.5 to 1.0 s), D-441, D-670. Not built. Machines make themselves safe: D-511, D-540, D-545.
- Network cut: FS section 8 no. 9, D-587. Booster off after 0.1 s: DR3 D.1.3 (L-25), FS no. 3. Dead district gives red: D-412.
- Lift cable cut, 3 s: FS 5.4 and section 8 no. 21, 22 (draft values).

## Left open or uncertain
- The road of the tag message at a lift: D-741 puts the reader on the lift's own small controller, so it is drawn on the lift cable. FS and D-652 put a similar controller on the network cable. Needs a decision.
- FS says all trains stop when the network cable is cut anywhere; it is a draft, not an owner decision.
- FS no. 22: when the lift cable is cut the hatches spring open and their track closes. In Phase 1 the whole loop runs through the wall openings, so all trains would wait. The page says "No train passes a lost wall hatch". How a hatch is commanded is not designed (SA-46).
- Cable lengths to the lifts are left out: the old ones are for another plan and nothing is measured.


## Changes by the checker, 2026-12-24
- RONALD stops: the lifts "make themselves safe" was shown as a fact. Now "must do so too: not designed" (D-545; long draft C.4.6), as chapter 38.
- Rails lose their signal: all trains stop, not only those on that track (FS section 8 no. 3).
- The order station was missing under USB cables. The isolator "should keep" a fault away: its delivered rating is not verified.

## Draft 3
- Language revised to STYLE.md; diagram labels shortened, legend spacing closed up.
- "About a second" and "about 3 seconds" stay design values. The 5 m USB limit is marked TBC (unverified, U-18).
- Reasons added: no incoming connections, to prevent outside access (D-544, D-553); command never taken as proof (D-249, D-587); stop on loss of RONALD is the backup to the main computer (D-441, D-670).
- Isolators: "intended to protect ... rating to be verified" (checker's note of 2026-12-24).
- Nothing on this page said a delivery is watched.

## Draft 3, checker, 2026-12-25
- Lift cable cut: added that the brakes for the safe state are not designed (connection review row 6). CAN, isolator, booster and hut 0 explained.
