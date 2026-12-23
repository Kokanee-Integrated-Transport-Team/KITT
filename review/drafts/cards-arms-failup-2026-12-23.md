# Cards: fail-up zone arms (HELD, NOT TO BE POSTED)

Superseded by D-662 (08:40 UTC 2026-12-23): the arms are servo-only and stay where they are on a power cut. Kept for the redesign, which reuses the questions that still apply.

Ron XXII, 08:39 UTC 2026-12-23 (01:39 Vancouver, UTC-7). From review/zone-barrier-arms-failup-design-2026-12-23.md section 9, reworded after the Fable re-check (section 12). Bassam II assigns the Q ids (next free: Q-227 onward) in this order. Each card: group "Zone arms (fail-up)", tags as in its title line, single choice. The design still has one BLOCKING finding (N1, how the loco number reaches the nodes); these questions do not depend on its answer.

## Q-new-1

text and options (reworded after the re-check):

SAFETY. After a zone arm has gone up from a power cut or a fault, who may lower it again? And should the arm stay down in the one fault where its track section is found live?

What fail-up means here:
- Every power cut, including every normal shutdown, leaves every arm up (D-657). The D-656 timer comes up latched, and only a person at the zone may reset it.
- So as designed a person goes to each zone at every start-up and after every latched fault, looks at the arm, presses LOWER, then RESET.
- Ron reads 'any loss of proof' so that a lost CAN frame on an idle zone (no route, arm down, section dead) leaves the arm down. With a route set, a lost frame sends the arm up and latches.
- If the dead section is found live when it should be dead (a closed rail gap, or a train that has run past the arm signal), the node cannot cut that power. Ron proposes the arm then stays down and an alert is raised, as an exception to 'up on any loss of proof'.

options:
- (a) As designed, with the exception: a person at the zone after every start-up and latched fault; an idle arm stays down on a lost frame; the arm stays down while its section is found live
- (b) As (a), but an idle arm also goes up on any lost frame, and a person lowers it
- (c) As (a), but after a plain power cut an admin may ask for the lowering from the dashboard once the beams are clear; the request goes through the CSB1 (amends D-656 so the timer may come up armed)
- (d) No exception: the arm goes up on every fault, the live-section fault included
- Wait for stakeholder report
- Not yet

Ron advises (a).

## Q-new-2

text and options (reworded after the re-check):

SAFETY. MAJOR. What may each arm's own signal (D-649) show, and where does it stand?

Proposed:
- A two-head dwarf at the start of each arm's dead section, facing trains coming from outside the siding. D-649 says 'beside the arm'; this puts it one section length before the arm, so a train obeying it stops before the dead section.
- R/R = 439 Stop. R/Y = 436 Restricting, only while the section is fed for the right train with the arm proven up. Dark = Stop.
- The yellow lamp is wired through contacts of all three section relays, so no single fault can light it.
- An arm up from a fault shows R/R or is dark, never yellow; the zone panel lamp and the dashboard show the fault.
- #263 says KITT never shows 436; the arm signal would be the one exception.

Options (a), (b), (c), Wait and Not yet unchanged. Remove the bullet about buying parts for T1 to T4; it is not part of this question.

options and ron_note (unchanged from the draft):

options:
- (a) As proposed: at the start of the dead section, 439 (R/R) or 436 (R/Y), yellow gated by the three relays
- (b) As (a), but the signal stands beside the arm as D-649 reads
- (c) 439 (R/R) or 438 Take Siding (R/fR), to match the facing signal, with the flashing gated in hardware (more parts; circuit not designed)
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- A signal beside the arm is passed only after the train is already in the dead section
- A separate yellow lamp can be cut by relay contacts; a flashing red differs from Stop only by flashing, which is harder to make fail-safe
- 436 means proceed at Restricted speed, which matches a creep entry to the spot marker

Basis: D-596, D-626, D-635, D-649, D-657; cror-signals.md (#263) 2 and 3; design note 3.1, 3.6, 6.

## Q-new-3

text and options (reworded after the re-check):

SAFETY. Should a zone e-stop (ES1, ES2) also make the arm track sections dead and stop the arm servos, with the arms staying where they are? And should the zone node's own 12 V stay on through the master e-stop?

Context: keep the five existing bullets and add:
- D-509 says the master drops track and station power. Keeping the zone node on is an exception to that wording: the node, its holding magnets (about 0.4 A) and its sensors stay powered after a master e-stop.
- As drawn the arm servo supply is cut by the zone e-stop only. Under (a) Ron would also pass it through a master e-stop contact, so no arm can be driven after either e-stop (contact and wiring UNVERIFIED).

options:
- (a) Yes to both, as proposed, with the servo supply cut by the zone e-stop and by the master e-stop
- (b) Zone e-stop as proposed; the master e-stop also cuts the zone node, so the arms go up on the master e-stop
- (c) The zone e-stop stops the servos only; the sections follow the master e-stop
- (d) The zone e-stop does nothing at the arms
- Wait for stakeholder report
- Not yet

Ron advises (a).

## Q-new-4

text and options (reworded after the re-check):

SAFETY. MAJOR. How are stay-alive (keep-alive) decoders handled, now that the dead section is the only physical stop when an arm is up from a fault?

Context:
- A loco with a stay-alive capacitor keeps moving for a time after its track power is cut. No record shows which roster locos have one or how far they coast (UNVERIFIED).
- The section has to stop a wrong train, so it must suit every loco that can reach an arm, not only the beer-route locos.
- Each arm section must be long enough for a loco to stop inside it (bench tests T14, T15). Longer sections need more room at each siding end, and the loading entrance is already short.

options:
- (a) Size each section from T15 with the worst stay-alive loco on the roster at the capped approach speed; a loco whose coast does not fit does not run on the full layout until its stay-alive is disabled
- (b) No stay-alive on any loco that runs on the full layout (disabled or removed); sections sized from T15 without it
- (c) Sections sized without stay-alive; stay-alive locos may run on the full layout but never on a route that leads to a beer siding turnout (a software rule only)
- Wait for stakeholder report
- Not yet

Ron advises (a): the stop stays in hardware for every loco and is sized from a measurement. (c) rests on route software, which is the thing the dead section is there to back up.

## Q-new-5

text and options (reworded after the re-check):

SAFETY. MAJOR. D-657 says the dead section is fed only for the right train, 'proven in hardware'. What does that need to cover?

What the design can prove in hardware:
- The arm is up (two reed switches in a relay coil feed).
- 12 V, node alive, e-stop not pressed, and not more than 60 s since the arm left down (contacts in the relay coil feed).
- No single node fault can feed the section: one relay is driven by the zone node and a second by the turnout node at that end.

What stays in firmware and software:
- That the train is the right loco. This rests on two tag reads by two readers (the Pi's approach reader, then the zone node's reader in the section, which cuts the section on a wrong or missing read) and on EX-RAIL's route for that loco. How the loco number reaches the nodes is not yet designed (UNVERIFIED).
- Both nodes act on the same request from the command station. A wrong command from that side reaches both.
- If the zone node's firmware runs away, only the Pi's read is left.
- A rail gap that closes can feed the section with every relay open. It is sensed and alarmed, not prevented.

Options (a), (b), (c), Wait and Not yet unchanged. Ron advises (a).

options and ron_note (unchanged from the draft):

options:
- (a) Accept: hardware proof of arm up, permit and two-processor feed; identity by two reads in firmware
- (b) Also put the turnout's own point contact in the section relay coil feed (more wiring; contact and wiring UNVERIFIED)
- (c) Do not build the arm sections until identity can be proven by a hardware element
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- No relay contact can read a tag; the two reads are in two processors from two readers
- Every element the hardware can prove is in the relay coil feed
- (c) stops the zones with no known way to meet it

Basis: D-001, D-228, D-653, D-657; design note 1, 3.3, 3.5, 5 (faults 32, 42).

## Q-new-6

blocks "zone node firmware authority (CLAUDE.md CSB1 rule)"

text:
SAFETY. May the zone node and the turnout node close an arm section's track feed, and may a person at the zone start an arm lowering with a local button?

Context:
- CLAUDE.md: the EX-CSB1 is the only authority for track power and motion; not relaxed without the owner's explicit OK. D-228: no node commands on its own.
- As designed, the nodes never make track power. They close a section's feed (from a CSB1 district) only after EX-RAIL on the CSB1 has asked for the raise for that route and loco, like the D-506 cut-out.
- In normal running the lowering is started by an EX-RAIL command after the train has passed.
- After a fault or a 60 s timer run-out, a person at the zone presses LOWER, and the node makes one lowering stroke on its own checks (D-656 needs the arm down before reset).
- D-653 approved the dead section but did not record either point.

options:
- (a) Yes to both, as designed
- (b) Yes to the section feed; after a fault the lowering also needs an EX-RAIL command as well as the local button
- (c) No: Ron redesigns so only the CSB1 switches the sections
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- The nodes only interrupt CSB1 power and restore it on a CSB1 request; they never make power or start a train
- A person at the arm, looking at it, is the check D-656 asks for
- (c) needs track power switching inside the CSB1 that does not exist

Basis: CLAUDE.md safety rules; D-228, D-413, D-506, D-653, D-656; design note 1, 3.5.

## Q-new-7

blocks "fail-up arm mechanism (3.1); bench test T1"

text:
SAFETY. Three cases leave a zone arm not up after a power loss. Accept them, or add a part to remove the first?

The cases (section dead in every one):
- Power lost during the lowering stroke (about 1 to 2 s per cycle): the arm may stay part-way if the servo is not turned back.
- Counterweight lost: the arm stays down on a power cut. Not sensed between raises.
- Finger jammed out of its park position during a power cut: the rise is blocked part-way.

options:
- (a) Accept all three as residuals: section dead, fault latched, a person clears the arm; T1 and a daily look
- (b) As (a), and add a 12 V latch so the finger lets go of the arm whenever power is lost (removes the first case; parts and force UNVERIFIED)
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- The track section, which is the barrier, is dead in all three cases
- (b) adds a moving part and a coil to the mechanism for a 1 to 2 s exposure per cycle

Basis: D-540, D-654, D-657; design note 3.1, 5 (faults 3, 14, 15, 48).

Added by Ron XXII after the owner asked why the servo cannot hold the arm both ways (about 08:40 UTC): one more option before "Wait for stakeholder report":

- (c) Servo-only arm: the arm is fixed to the servo, no magnet or counterweight; needs D-657 changed so an arm stays where it is on a power cut (as D-655 already says for the e-stop), or a chosen servo model bench-proven to be turned back by a counterweight (UNVERIFIED today); a servo held powered all day also goes against D-579
