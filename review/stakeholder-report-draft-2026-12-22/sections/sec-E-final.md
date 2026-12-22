## E. Open questions register (D-533) and decisions needed

This section lists everything the stakeholders are asked to settle. It is the working list for the review meeting and for the owner's answers that go into the final draft of this report (D-550).

**What is on the list.** Two kinds of item, as D-533 requires, and one more so that this section and Section C treat the same cards the same way:

1. Every question card on the owner's dashboard whose status is still open.
2. Every card part the owner answered with "Wait for stakeholder report", alone or with other picks. D-526 defines that answer: the item needs discussion first, it is not a decision, and Ron's work continues without it. D-533 adds that any part already answered is shown with the open part.
3. The two cards answered "Not yet" on 2026-12-21 whose question still stands: Q-129 (GFCI grouping) and Q-131 (Pi supply). "Not yet" records no decision. Section C presents Q-129 as an open power item (C.3.5), so both are shown here as open.

**Source and date.** The dashboard export of 2026-12-22 (latest card change 20:35 UTC, 13:35 Vancouver, UTC-7), the owner's answer rows, `decisions.md` up to D-569, `questions.md` and `system-review.md` on the coordination branch. An answer given after the export is not reflected here; the final draft takes it in.

**Standing conditions.** Nothing on the layout is powered (D-215, amended by D-451): no option below may be tried on hardware until the power ban is lifted and the owner or the person at the hardware gives a yes in that session. Physical possibility comes first (D-527): an option marked UNVERIFIED has a physical connection that is not yet confirmed from a datasheet or the part itself. Every proposal is also checked for room to grow on the full-size layout beyond the 14-turnout build-out (D-569); where that changes the picture, the entry has an "Expansion (D-569)" line.

**How to read an entry.**

- **Id.** The dashboard card (Q-nnn) and the part within it. Part ids come from `system-review.md`: PQ-1nn (communications, Phase 5 step 2), PQ-3nn (beer chain, step 3), PQ-4nn (full-size layout, step 4), PQ-5nn (KITT LINK, step 5), PAQ-n (physical connections audit), JQ-n (turnout nodes, item J), KQ-1 (lamp driver, item K). Where two cards ask the same thing, the entry says so ("A = B") and one answer settles both.
- **Severity.** SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence. Figure E1 also shows items settled or answered in substance, for context, with a dashed grey outline and no fill; they are not a severity.
- **Options.** Each option with how it works, its pros and cons, and its effect on the rest of the design. Option text follows the card; where the card is short, the detail comes from the finding named (P5-, PA-, J-, L-, P- ids) in `system-review.md`, cited by line.
- **Ron's advice.** Ron's recommendation and the reason given on the card. It is advice, not a decision.
- **Already answered.** Parts of the same card the owner has decided, with the decision id.
- **Explained in.** The report section that gives the background, named by subject. The subjects map to the section drafts of 2026-12-22 as follows (to confirm when the report is assembled):

| Subject | Section |
|---|---|
| Basis of design | A.3 |
| System overview and software | A.4 and B |
| The beer chain | A.2 |
| The full-size layout | A.5 |
| Turnout nodes | A.4.3 (component register) and the introduction to E.1.3 |
| KITT LINK as the tool | B.4 |
| Power and protection | C.2 and C.3 |
| The 2026-12-15 incident and mitigations | C.1 |
| Fail-safes and safety | C.4 |
| Communications | D.1 and D.2 |
| Physical connections audit | D.3 |

**Figure paths.** Existing figures cited as `review/...` are on the repository's coordination branch, under that path.

**Abbreviations used in this section.** CSB1: the DCC-EX EX-CSB1 command station board (two on the test oval: one command station, one booster). DCC: the digital signal on the rails that commands locomotives. EX-RAIL: the automation scripting inside the DCC-EX firmware on the CSB1. RailSync: the DCC signal passed from the command station to a booster. District: a section of track fed by one output, with its own short-circuit trip. PROG: the CSB1's programming-track output, used to set up locomotive decoders. MAIN_AUTO and BOOST_AUTO: DCC-EX output modes that invert an output's polarity by themselves on a short, for reversing sections. 8874 shield: a DCC-EX motor shield stacked on a CSB1 that adds track outputs C and D. PD-1 to PD-5: the proposed full-size power districts (PD-1 inner loop, PD-2 wellness reversing section, PD-3 station district, PD-4 north straight and U-turn, PD-5 arrival leg and south straight; names proposed in system-review.md step 4, not in any decision). BD20: an NCE current-sensing block occupancy detector. Turnout node: the controller box at each turnout (an Arduino Mega 2560 under the working assumption D-408). Frog: the crossing piece of a turnout where two rails meet; on Peco Electrofrog turnouts it is metal and must be switched to the correct polarity. Keep-alive: a hardware timer on each turnout node that needs a regular pulse from the node firmware; when the pulses stop it switches off the servo, the lamps and the frog feed (D-397, J-1). Rev H: the station machine controller board, revision H. BOS-1: the order station (an ESP32-S3 board with a 13.56 MHz card reader and an LED ring). KITT LINK: the operator screen program on the Raspberry Pi (the Pi). Cirkitt: the circuit design and check tool in the KITT repository. CAN: the wired turnout node bus to the Pi. HSU: the PN532 reader's serial (UART) mode. GFCI: ground fault circuit interrupter, which opens a 120 V circuit when current leaks to earth. H6: the checks of the equipment connected during the 2026-12-15 fault, required before that equipment is powered again (D-215, D-451). L1, L11, L22: layout study rules (L1 no trains over desks, as amended by D-531; L11 every turnout, station, hatch and fixing reachable from a stepladder on open floor; L22 a continuous catch wherever track is over occupied floor). Section A.3.3 lists all the layout rules.

Figure E1 (fig/E1-decisions-map.svg) groups the open items by subsystem, colours them by severity, and draws an arrow where one decision should come before another. It shows the main dependencies only; each entry's Effect column gives the rest.

![Figure E1. Open decisions grouped by subsystem](fig/E1-decisions-map.svg)

*Figure E1. Open decisions for the stakeholders, grouped by subsystem, with 24 numbered dependency arrows (main dependencies only). Settled items are shown with a dashed outline for context. Schematic, not to scale.*

### E.1 Register of open questions

The register is grouped by subsystem in the same order as Figure E1. Within each group, the safety items come first.

#### E.1.1 Track power, stops and districts

##### Q-181 (PAQ-1). How the track power stop latches off

- **Question.** As drawn, cutting a CSB1's DC input does not keep track power off when the stop is released; how should the stop latch? (PA-1)
- **Severity.** SAFETY.
- **Why it matters.** Four routes bring track power back with nobody pressing anything: the command station's ESP32 keeps running from the Pi's USB through the isolator; the DRV8874 motor driver resumes by itself and retries every 2 ms on over-current; DCC-EX 5.6.6 re-energises the track 40 ms after an overload, before any EX-RAIL handler runs; and the booster re-powers when RailSync returns. Plugging the barrel jack back in, or releasing a stop that cuts only that lead, can restart trains at their last speeds. D-441 says power returns only on a person's command, with every train stopped first. Source: Q-181 card; system-review.md:1800.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Latching relay, VBUS-open USB lead, KITT firmware with no retry | The master e-stop and the track power stop de-energise a latching relay or contactor with a DC-rated contact in each CSB1 J201 power lead, reset by a separate manual button. The command station's USB lead has its 5 V wire (VBUS) open, so every cut reboots the CSB1 into AUTOSTART POWEROFF. The booster stays off because the command station sends no DCC. A KITT build of CommandStation-EX does not retry after an overload. | Deterministic; meets D-441's release condition and its no-auto-retry rule. | A custom firmware build to keep up with DCC-EX releases; the command station drops off the Pi's USB at every stop; relay and contact ratings to choose. | KITT services treat every stop as a link loss (D-001); bench test P5-2 after the D-451 conditions. |
| (b) As (a) with stock firmware | Relay stop and VBUS-open lead, no firmware change. | No custom firmware. | An overload still re-energises the track 40 ms later and the DRV8874 retries every 2 ms; D-441's no-auto-retry rule is not met. | D-441 amended for overloads. |
| (c) Relays in the track outputs | Relay contacts cut the rail feeds; the CSB1 stays powered. | CSB1 stays on USB. | DCC returns with stored speeds on release, against D-441. | P5-3 risk remains. |

- **Ron's advice.** (a). It is the only option that meets D-441 as written.
- **A check the owner can make** (from the card, on the replacement boards, after the D-451 conditions): set a locomotive moving, pull the barrel jack, plug it back in with USB still connected, and watch whether it starts again by itself. If it does, PA-1 is confirmed on the real hardware.
- **Already answered.** None. Deferred to this report at 06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7) (D-533).
- **Blocks.** Track power stop, master e-stop design (D-509), booster script, first power-on.
- **Explained in.** Power and protection; Physical connections audit; The 2026-12-15 incident and mitigations. Figure: `review/physical-audit/power-tree.svg`.

##### Q-164 (PQ-104). How a tripped booster district is restored

- **Question.** After a booster district (A1 or A2) trips, how is it restored so that power returns only on a person's command (D-441)? (P5-110)
- **Severity.** SAFETY.
- **Why it matters.** A booster trip is not reported to the command station or the Pi. The booster sees only RailSync, so it cannot tell a person's restore at the command station from a RailSync pair that breaks and reconnects, or from a retry on the feeding output. Whether ONRAILSYNCON exists in the firmware that will run is UNVERIFIED. An automatic restore when RailSync returns would conflict with D-441 and is not offered. Source: system-review.md:901.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Restore from the command station | A person turns track power off and on at the output that feeds RailSync, with every locomotive e-stopped first. | No new hardware at the booster. | Also drops and restores district B2 (and PROG if the whole command station is cycled); if the command station's supply is cycled it may reset (UNVERIFIED with USB through the isolator); meets D-441 only with the feeding output's auto-retry disabled (PQ-111) and the RailSync pair fixed in place. | Depends on PQ-111 (auto-retry off on the feeding output). |
| (b) Restore at the booster | A person presses the booster's own reset button (SW101) or a wired reset, with every locomotive e-stopped first; the booster script holds its outputs off until then. | The restore is a person at the booster; does not depend on RailSync behaviour; B2 and PROG untouched. | Whether EX-RAIL on the booster can latch until a local input is UNVERIFIED. | Booster script change (EX-RAIL on the booster). |

- **Ron's advice.** (b) once a bench check shows the booster script can hold its outputs off until the local reset; otherwise (a).
- **Already answered.** None (card open).
- **Blocks.** Booster script; district detectors; test oval wiring drawing. Every turnout block on a booster district waits for this fix (J-7), see PQ-402.
- **Explained in.** Power and protection; Communications.

##### Q-164 (PQ-111) = Q-183 (PAQ-2). Where RailSync comes from, and the command station's spare pins

- **Question.** Where does the booster's RailSync signal come from, given that the 8874 shield, route c and direct district detector inputs cannot all be fitted to the command station? (P5-127, PA-25)
- **Severity.** MAJOR.
- **Why it matters.** D-412 requires a dedicated command station output for RailSync; D-440 uses both outputs for district B2 and the programming track. From B2's output, a short in B2 or on the RailSync pair drops all three districts. With an 8874 shield fitted, the CSB1 has no free GPIO, so route c (Q-163) and the CSB1-side district detectors lose their pins. Source: system-review.md:953 and :1811.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| PQ-111 (a) = PAQ-2 (a): 8874 shield as a dedicated RailSync output | Shield stacked on the command station; its track C feeds the booster; its own floating supply at 26 V or less. About $57.70 CAD, or none if already owned. | Meets D-412; a B2 short no longer drops A1 and A2. | A third supply; every free header pin used, so route c needs another path and the detectors need an I2C expander (a raw I2C poll is unsafe, P5-108); the shield covers the CSB1's J110, J111 and barrel jack positions. | Route c option (B) has no physical path on this board. |
| PQ-111 (b) = PAQ-2 (b): RailSync from B2's terminal | B2's pigtail lands on a terminal block that feeds the bus, the RailSync pair and the B2 tap; recorded as a departure from D-412, auto-retry on B2 disabled. | No extra hardware; ten free header pins remain for route c and three detectors. | D-412's dedicated output is not met; a B2 fault stops all three districts after 100 ms (it fails toward stopping). | PA-24 series resistor still needed. |
| PQ-111 (c): Q-128 option B | Command station output A becomes the dedicated feed, B the programming track; two running districts A1 and A2 on the booster. | Dedicated output with no shield. | Removes district B2, replacing the owner's own D-440 arrangement. | D-440 amended. |

- **Ron's advice.** On Q-183 (after the physical audit): PAQ-2 (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40). On Q-164 (before the audit): (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c). The Q-183 card states that its answer settles Q-164 PQ-111 too.
- **Already answered.** None. Q-183 was deferred to this report at 06:37 UTC 2026-12-22 (23:37 Vancouver 2026-12-21, UTC-7) (D-539).
- **Blocks.** Command station hardware; route c (Q-163); district detectors; station hold inputs (PQ-305).
- **Explained in.** Physical connections audit; Communications. Figure: `review/physical-audit/csb1-pins.svg`.

##### Q-164 (PQ-116). What "district live" means

- **Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (P5-108)
- **Severity.** SAFETY.
- **Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from DC-mode PWM, CSB1 retry pulses and a noisy tap, so an edge count can read a dead district as live. Source: system-review.md:992.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Live only on valid decoded packets | Nodes and CSB1-side detectors decode DCC packets and count a district live only at a minimum rate of valid packets within a set window. | Rejects PWM, retry pulses and noise; matches D-395's "fresh DCC-presence proof". | Decoding firmware on every node and detector. | D-412 amended. |
| (b) Keep edges, with a monostable | A retriggerable monostable after the 6N137 optocoupler. | Simple hardware. | Still reads PWM and retry pulses as live. | D-412 unchanged. |

- **Ron's advice.** (a). Only packet decoding rejects PWM and retry pulses.
- **Already answered.** None.
- **Explained in.** Communications; Turnout nodes.

##### Q-164 (PQ-117). What the command station does when a district goes dead

- **Question.** What does the CSB1 do on a district-dead event? (P5-108 to P5-110)
- **Severity.** SAFETY.
- **Why it matters.** The interlock note's handler stops trains in and towards that district, but EX-RAIL has no map of which locomotive is in which district, and a district with power and no DCC stops its locomotives only when power is removed (P5-109). Source: system-review.md:999.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Stop trains in and towards that district only | As the interlock note has it. | Least disruption. | EX-RAIL cannot tell which locomotive is where, so the stop may miss a train. | Needs a loco-to-district map first. |
| (b) E-stop every locomotive and power off the dead district's output | EX-RAIL sends a broadcast e-stop and turns off that output. | Stops every locomotive DCC can reach and removes power from those it cannot. | Every train stops for one district's fault. | Restart is a person's command (D-441). |
| (c) Power off every output | All districts lose power. | Removes power from every locomotive. | Stops every train on every district for one district's fault. | Not stated in the record. |

- **Ron's advice.** (b) until EX-RAIL can tell which locomotive is in which district; then review (a).
- **Already answered.** None.
- **Explained in.** Communications; Fail-safes and safety.

##### Q-164 (PQ-123). District names

- **Question.** May the districts be renamed so they cannot be read as block names B1 and B2? (P5-144)
- **Severity.** MINOR.
- **Why it matters.** D-440 calls the programming track B1 and the command station's district B2; blocks B1 and B2 are the oval's west and east curves. A misread name could put a node's DCC tap on the programming output. Source: system-review.md:1043.
- **Options.** (a) Rename the districts in the documents, the wiring drawing and the D-440 record. (b) Keep the names.
- **Ron's advice.** (a).
- **Already answered.** In substance by D-567 (Q-188 JQ-8 (a), 20:17 UTC, 13:17 Vancouver, UTC-7): the command station's districts are renamed (for example CS-MAIN, CS-PROG) and the turnout blocks go on the main district. Ron's reading, to confirm: PQ-123 (a) is settled by D-567 and this card part can close. D-567's rule on turnout blocks applies to the test oval; at full size it holds for at most one district (see PQ-402).
- **Explained in.** Turnout nodes.

##### Q-194 (PQ-401). How the wellness reversing section reverses polarity

- **Question.** Which device reverses the wellness district's (PD-2) polarity: a command station output in MAIN_AUTO, a booster output in BOOST_AUTO, or a separate auto-reverser board? (D-554; P5-401, P5-402)
- **Severity.** SAFETY.
- **Why it matters.** D-554 made the wellness route a reversing section with an auto-reverser. A DCC-EX output can reverse itself, but the whole output inverts and the inversion must beat the neighbouring district's 5 ms trip; the firmware boots that output as PROG, so the mode must be set and locked at every boot. Source: system-review.md:3447.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Command station output B in MAIN_AUTO, PD-2 only | The KITT build sets B to MAIN_AUTO and A to MAIN at every boot and reads them back before PD-2 is powered; A stays the RailSync feed. | No extra part; trips seen by the command station and EX-RAIL; D-441 latch in the same firmware. | Uses the output PROG would use; race against PD-1 not measured (P5-402); boot setting and a mode lock in the Throttle and services required (U-419); PD-1 is a booster district, so the P5-110 fix gates its turnout blocks. | PROG by changeover; one bench gate; a KITT firmware build change. |
| (b) Booster output in BOOST_AUTO | Booster output set to BOOST_AUTO. | Keeps command station output B free. | Booster trips cannot be latched, reported or restored (P5-110); BOOST_AUTO listed for ESP32 only and depends on a RailSync-routed inversion (UNVERIFIED). | PD-2 trips invisible to EX-RAIL. |
| (c) Separate auto-reverser board | A commercial reverser between a booster output and the PD-2 bus. | Independent of firmware. | No part chosen; it must act inside the CSB1's 5 ms window; its trip is not seen unless wired. | One more part and a status input. |

- **Ron's advice.** (a), gated by the P5-402 bench test and the boot-mode check (U-419); (c) as the fallback if the gate fails.
- **Physical status (D-527).** (a) possible with a stated change, timing UNVERIFIED; (b) UNVERIFIED; (c) UNVERIFIED, no part chosen.
- **Expansion (D-569).** Under (a) both command station outputs are in use (A feeds RailSync, B feeds PD-2; system-review.md:3454), so a second reversing section added later needs a booster output (b) or a separate reverser board (c). (c) adds one board per reversing section but has no part chosen. Ron's reading; headroom not yet sized (UNVERIFIED). The D-569 revision pass over Ron's advice is not yet done (handoff/ron.md:107), so the card's advice (a) stands as given.
- **Already answered.** None. D-554 (1) chose the reversing section itself.
- **Explained in.** The full-size layout. Figure: `review/phase5-steps-3-5/step4-districts-and-buses.svg`.

##### Q-194 (PQ-403). How the wellness district proves it is live

- **Question.** What proves PD-2 is live, given that it has no turnout node? (P5-403)
- **Severity.** SAFETY.
- **Why it matters.** Without proof, a dead PD-2 lets its BD20s read clear with a train standing in a hatch opening. Source: system-review.md:3479.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Monitor node M-PD2 on CAN | A node of the turnout node design with a 6N137 tap at the single far end of one unbranched PD-2 bus, reporting on CAN. | Same design and spares; meets D-412's far-end rule; a break anywhere upstream removes the proof. | One more node, supply and housing; the bus doubles back (about 24 m in all). | One more CAN node and about 5.2 W. |
| (b) Detector at the command station | A 6N137 in the enclosure with its own floating 5 V and an edge-counting CSB1 input (PA-26). | No field node. | No 5 V source on the CSB1 (L-33); not at the far end, so a break beyond the tap is not seen; conflicts with the 8874 if fitted (PA-25). | CSB1 header use. |
| (c) Both | (a) plus (b). | Two independent proofs. | The limits of (b) apply. | One more supply and a CSB1 pin. |

- **Ron's advice.** (a).
- **Physical status (D-527).** (a) possible with a stated change; (b) possible only with a separate 5 V supply and a free GPIO (PA-26); (c) as (a) and (b) (system-review.md:3493).
- **Expansion (D-569).** The rule behind (a) applies to every district: each district needs one unbranched bus with its taps at the far end (system-review.md:3040, item 6). Under (a), every district added later that has no turnout node needs its own monitor node, which adds one CAN node (6 m off the CAN length allowance, see JQ-10) and about 5.2 W. (b) uses CSB1 header pins, of which none are free with the 8874 shield (PA-25).
- **Already answered.** None.
- **Explained in.** The full-size layout.

##### Q-194 (PQ-404). Whether the master e-stop also turns off the 12 V node supplies

- **Question.** When the master e-stop is pressed, do the turnout and monitor node supplies go off as well as track and station power? (item J G13; D-509)
- **Severity.** SAFETY.
- **Why it matters.** D-509 drops track and station power but does not say whether nodes, and so servos, lose power. Source: system-review.md:3495.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Nodes stay powered | The master opens the CSB1 leads and the station relays only. | Nodes keep reporting; dead districts already force signals red and drop "lined" (D-412); with JQ-2 (a) servos move only on commanded moves. | A node fault can still move a servo during an e-stop. | None on node design. |
| (b) Nodes off too | Master contacts also open the 12 V supplies. | Every motor in KITT stops. | Every stop makes all nodes silent (all blocks unknown); restart inrush (J-36); 4 to 9 more supplies on the master contacts. | Longer restart procedure; contacts rated for the supplies. |

- **Ron's advice.** (a), with servo power only during moves (JQ-2 (a)).
- **Physical status (D-527).** Both possible; (b) needs master contacts rated for the supplies (system-review.md:3508).
- **Already answered.** None.
- **Explained in.** Fail-safes and safety; Turnout nodes.

##### Q-129. Which loads go on the layout GFCI bar, and where the fridge compressor relay box plugs in (not yet answered)

- **Question.** Which loads go on the layout GFCI bar, and where does the fridge compressor relay box plug in? (P5-11, P5-21; Phase 5 power and protection PQ-3)
- **Severity.** SAFETY, MAJOR.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. GFCI is required for the full layout (D-451). Section C.3.5 sets the item out in full.
- **Why it matters.** A Class A GFCI trips at 4 to 6 mA, and a trip drops everything on that device at once, the Pi included. The candidate loads are the CSB1 supplies, the 12 V node supplies, the Mega and accessory supplies, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). The relay box is unnamed and its refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11). Source: Q-129 card; Section C.3.5.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Everything on one GFCI bar, compressor included | One GFCI device for every load. | One GFCI point. | A compressor trip drops the layout and the Pi; all leakage summed on one device (P5-21). | One reset re-powers everything at once. |
| (b) Compressor on its own GFCI outlet on a separate circuit | Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own protected outlet on a circuit away from the track and electronics supplies. | A compressor trip does not drop the layout and the Pi. | D-542 keeps the floor-level fridge GFCI receptacle out of the fit-out for now. | The fridge stands near its own protected outlet. |
| (c) As (b), with the layout split across two bars if leakage exceeds about 2 mA on one | A 120 V leakage register first, then the split. | Leakage kept under the trip level on each device. | Each GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41). | The leakage register is required before the device count is fixed (P5-415). |
| (d) Compressor on an ordinary outlet | No GFCI for the compressor. | None recorded. | Leaves a modified mains appliance unprotected. | Conflicts with D-451's GFCI requirement on the full layout (Ron's reading). |

- **Ron's advice.** (b), with (c) if the leakage register calls for it.
- **Physical status (D-527).** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).
- **Expansion (D-569).** Each supply added at full size adds leakage to its GFCI; the leakage register sets when a further GFCI bar is needed. Not yet sized (UNVERIFIED). PQ-406 (a) puts the node supplies on the enclosure GFCI.
- **Blocks.** GFCI bar layout and leakage register; the outlet statement in #172.
- **Explained in.** Power and protection.

##### Q-131. The Pi supply: replace or reuse (not yet answered)

- **Question.** Replace the old Pi supply with the official 27 W supply (about $18.68 CAD) regardless of H6, or reuse it if it passes H6 (D-401)? (P5-12; Phase 5 power and protection PQ-4)
- **Severity.** SAFETY.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. Ron's explanation is written on the card.
- **Options (card).** (a) Replace the old supply with the official 27 W supply. (b) Reuse the old supply if it passes H6.
- **Ron's advice.** Replace: H6 cannot test the supply's internal isolation.
- **Blocks.** The Pi supply line of the D-401 order.
- **Explained in.** Power and protection; The 2026-12-15 incident and mitigations.

##### Q-195 (PQ-402). The booster scheme at full size

- **Question.** Where does the full layout's extra track current come from: more CSB1 boards as boosters, 8874 shields on CSB1 boards, or a commercial booster above 5 A? (P5-406, P5-407)
- **Severity.** MAJOR.
- **Why it matters.** A CSB1 can run as a booster with stock firmware; the 8874 is not a booster. Every turnout ends up on a booster output, so the booster trip fix (P5-110, PQ-104) gates every turnout block. Source: system-review.md:3463.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) CSB1 boosters, one per two districts | Phase 1 one booster, full build-out two; RailSync from command station A through a series resistor; MAX_CURRENT 2250 mA or less per output. | Same board as the oval, so a booster can be re-flashed as the command station; 4-turn BD20 sensitivity kept; one supply each. | About 4.5 A per board, two districts sharing one jack (PA-2, U-420); booster restore not designed (P5-110). D-567 (JQ-8 (a)) puts turnout blocks on the command station's main district; at full size that holds for at most one district, so every other turnout block is on a booster output and waits for the P5-110 fix (J-7; system-review.md:3037, :3470). | 3 CSB1 at full build-out; one master relay contact per board. |
| (b) 8874 shields on booster CSB1 boards | Each booster gains tracks C and D. | Four districts per board. | Shield covers J110, J111 and J201, so stacking headers and clearance checks are needed (P-12); jack rating and BOOST on C and D UNVERIFIED; current-sense factor disagrees between sources (PA-58). | Fewer boards, more supplies. |
| (c) Commercial booster above 5 A with a breaker per district | One booster, electronic breakers. | One booster. | BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407); RailSync input and breaker latch against D-441 UNVERIFIED; no part chosen. | Detection rules change. |

- **Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered.
- **Physical status (D-527).** (a) possible with a stated change; (b) UNVERIFIED; (c) not possible with 4-turn BD20 sensitivity.
- **Expansion (D-569).** Under (a) each further pair of districts adds one CSB1, its supply and one master relay contact; under (b) each board serves four districts with more supplies. Headroom figures are not yet computed (UNVERIFIED).
- **Already answered.** None.
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-406). Where the full-size 12 V node supplies sit

- **Question.** Are the node supplies grouped in the control enclosure with zone runs, or placed at receptacles near the node groups? (P5-409)
- **Severity.** MAJOR.
- **Why it matters.** The position decides receptacles, GFCI points and run lengths. D-542 keeps receptacle changes out of the fit-out for now. Source: system-review.md:3526.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Central at the enclosure | 4 GST60A12 in phase 1 (5 with hut fans) to 7 at full build-out (8 to 9 with hut fans), on the enclosure GFCI; 14 AWG zone runs, two worst-case nodes each, a 2 A fuse at each node. | One GFCI point; works with D-542; supplies reachable for the over-voltage re-plug. | 10 to 25 m runs; heat in the enclosure; leakage summed on one GFCI (P5-415). | Raceway along the track for the 12 V pairs. |
| (b) At K receptacles near node groups | Supplies at three receptacles at 2400 mm. | Short runs. | GFCI tests from a ladder (PA-41); no receptacle near T-W, T-L or T-A without new ones (D-542); several GFCI points. | Depends on receptacle changes. |

- **Ron's advice.** (a) for phase 1; revisit (b) for PD-4 and PD-5 once receptacles can change.
- **Physical status (D-527).** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542) (system-review.md:3539).
- **Expansion (D-569).** (a) needs enclosure space and GFCI capacity for each added supply; (b) needs a receptacle near each new node group. Neither is sized yet (UNVERIFIED).
- **Already answered.** None. The grouping rule itself is JQ-1 (Q-187) and Q-132 (deferred, E.3).
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-407). The test oval's boards when phase 1 is built

- **Question.** When phase 1 is built, does the test oval stay as the bench with new boards bought for phase 1, or do the oval's boards move?
- **Severity.** MINOR.
- **Source.** system-review.md:3541.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Keep the oval as the bench; buy new for phase 1 | Order 2 CSB1 and 6 or 8 turnout nodes new. | Firmware changes and bench gates tried on the oval first; spares on hand. | Cost: CSB1 about $164.00 to $173.11 CAD each; nodes about $237.64 CAD each (D-408 figure). | Bill of quantities as listed. |
| (b) Move the oval's boards after its tests pass | Both CSB1 and the 4 node Megas move. | Lower cost; proven boards. | No bench while phase 1 runs; 4 nodes cover 4 of 6 or 8 turnouts. | Bill of quantities less 2 CSB1 and 4 nodes. |

- **Ron's advice.** (a) for the CSB1 boards, so a bench stays available; reuse the oval's nodes as phase 1 spares later.
- **Physical status (D-527).** Both possible; the oval's boards are the same parts (system-review.md:3554).
- **Already answered.** None.
- **Explained in.** The full-size layout.

#### E.1.2 Interlocking, occupancy and signals

##### Q-163 (PQ-103). How "lined" reaches the command station (route c)

- **Question.** Route c has been desk-checked; which way does the "lined" permission for a turnout reach the CSB1? (P5-104)
- **Severity.** SAFETY.
- **Why it matters.** EX-RAIL on the CSB1 may run a train over a turnout only while a "lined" latch says the points are proven. In the first build the Pi sets it (D-249) and the latch must expire on its own (D-400). Route c, a direct path from the turnout bus to the CSB1, was checked against the DCC-EX 5.6.6 source and the EX-CSB1 board files (RevB): it is not a product that can be bought, so it means a KITT-built listener board. The only spare serial port is GPIO 16/17 at the header pins D11 and A5, at 3.3 V logic, not 5 V tolerant; with the 8874 shield fitted those pins drive track D, so the adapter cannot connect (confirmed). A latch never expires on its own in DCC-EX, so a dead adapter fails unsafe exactly like a dead Pi. Source: Q-163 card; `review/route-c-check-2026-12-22.md`; system-review.md:894.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (A) No route c | The Pi sets "lined" (D-249 first build) with the D-400 expiry; runs through turnouts stay supervised. | Nothing new to build; meets D-400. | Depends on the Pi; no unsupervised runs through turnouts. | Supervised running only through turnouts. |
| (B) KITT-built adapter on GPIO 16/17 | A new board on the turnout CAN bus writes "lined" to the CSB1 over its spare serial port. | Works with the Pi offline. | New board and firmware; none exists to buy; needs a level shifter and ground for 5 V; excludes the 8874 shield; CSB1 revision and +3V3 current UNVERIFIED. | Conflicts with PQ-111 (a). |
| (C) KITT-built adapter over the CSB1's Wi-Fi | As (B), by radio. | No pins used. | Puts Wi-Fi in the safety path, against D-553 (radios off). | Reverses D-553 in part. |
| (D) The Megas speak LCC or CBUS to a third-party adapter | The nodes use a model railway control bus standard. | Off-the-shelf adapter in principle. | None documented; replaces KITT's own CAN message set. | Rewrites the node protocol. |

- **Ron's advice.** (A) now, with (B) studied again once the CSB1 schematic shows whether GPIO 16/17 reach a header on the revision in hand and the RailSync choice (PQ-111, Q-183) is made. (B) is not yet shown to be physically possible (D-527) and collides with the shield; (C) puts a radio on a safety signal; every option still needs the latch expiry.
- **Linked: Q-183 PAQ-2.** The Q-183 card states that its answers also settle the PQ-103 part. If PAQ-2 (a) (the 8874 shield) is chosen, option (B) has no physical path on this board; PAQ-2 (b) keeps GPIO 16/17 (IO16, IO17) free for (B) (system-review.md:1815 to :1816).
- **Already answered.** None.
- **Blocks.** Automated runs through turnouts.
- **Explained in.** Communications; Physical connections audit.

##### Q-163 (PQ-115). How block occupancy reaches EX-RAIL

- **Question.** How does block occupancy reach EX-RAIL, and where do the test oval's BD20 outputs land? (P5-107)
- **Severity.** SAFETY.
- **Why it matters.** No designed path takes occupancy to EX-RAIL; today it reaches EX-RAIL only through the Pi. With the shield fitted the CSB1 has no free GPIO. Source: system-review.md:984.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) BD20s on the turnout Megas, reported on CAN | The Pi sets an expiring "block clear" latch per block on the CSB1 under the P5-104 rules. | Pi offline: every block counts occupied and nothing runs; no new CSB1 inputs. | Running depends on the Pi. | Fits D-456 (a BD20 in each turnout box). |
| (b) As (a), also wired to CSB1 inputs | Each needed BD20 output also reaches a CSB1 input through an optocoupler. | EX-RAIL keeps occupancy with the Pi offline. | Needs a CSB1 input path (an expander, with the P5-108 problems), which the shield also takes. | CSB1 pin plan (PQ-305, PAQ-2). |
| (c) BD20s on hut 0, no EX-RAIL path | As in the merged O&M. | Existing design. | Pi offline: EX-RAIL is blind. | No interlocking use of occupancy. |

- **Ron's advice.** (a). It fails to "occupied" with the Pi offline and needs no CSB1 inputs.
- **Already answered.** None.
- **Blocks.** Test oval BD20 wiring.
- **Explained in.** Communications; Turnout nodes.

##### Q-178 part 6. Which board reads each BD20

- **Question.** Does the hut 0 Mega read the BD20 detectors, or the nearest turnout controller?
- **Severity.** MAJOR.
- **Why it matters.** It sets where each BD20 is wired and is the hardware half of PQ-115. Item J proposes BD20 logic inputs on the turnout Mega at D32 and D33 and a loop-back test output at D4 and D5, pending this answer (system-review.md:1935, :1951; gap G4 at system-review.md:2602).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| The nearest turnout controller | Each BD20 is read by the turnout Mega in its box and reported on CAN. | Matches D-456 (a box at each turnout) and D-412; short leads; enables PQ-115 (a). | Uses two Mega inputs per box; BD20 loop-back must toggle (a current transformer passes no DC; amplitude UNVERIFIED, G4). | PQ-115 (a) or (b). |
| The hut 0 Mega | All BD20s wired back to hut 0, as the merged O&M shows. | One reading board. | Long leads from each box; no EX-RAIL path (PQ-115 (c)). | PQ-115 (c). |

- **Ron's advice.** The nearest turnout controller, matching D-456 and D-412.
- **Already answered.** Parts 1 to 5 of Q-178 (D-541): 22 in radius; Cirkitt may own track geometry (advice only); the geometry file beside each layout's map; Peco SL-E88 and SL-E89 as a pair; solder every joint with rail joiners, with thermal expansion to evaluate (owner's note: indoors, worst case about 15 degrees C either way). Part 6 deferred to this report at 06:43 UTC 2026-12-22 (23:43 Vancouver 2026-12-21, UTC-7).
- **Explained in.** Turnout nodes; Communications.

##### Q-166 (PQ-120). Signal heads at district edges

- **Question.** Must a signal head that leads into another district show red unless its node has proof that district is live? (P5-126)
- **Severity.** MAJOR.
- **Why it matters.** The heads are physical model signals beside the track, driven by the turnout node. Trains do not obey them; people read them. A node lowers its heads only when its own district is dead, so a head guarding the entrance to a dead district can show proceed. This answers the owner's question "real or physical" on the card. Source: Q-166 card; system-review.md:1021.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Second DCC-presence input | Each such node also taps the district ahead. | Head shows the true state of the way ahead. | One more opto input and lead per such node. | Changes the approved node design (D-395, D-412). |
| (b) Place district gaps so no head crosses a boundary | Gap positions chosen so every head guards track in its own district. | No new parts. | Constrains gap positions; may not be possible everywhere. | District plan (PQ-402). |
| (c) No change | EX-RAIL and the interlocking stop the trains. | Nothing to do. | A lamp can tell a person the way is clear when it is not; depends on CSB1-side detectors not yet designed. | None. |

- **Ron's advice.** (b) where the gaps allow it, otherwise (a).
- **Already answered.** PQ-109 (a): a hand throw from the Throttle at the Pi's own screen stays allowed, with the node's checks (D-548). PQ-119 (c): a clock on each node switches its street lamps, with no command (D-555; clock module per node UNVERIFIED).
- **Blocks.** Signal head placement.
- **Explained in.** Communications; Turnout nodes.

##### Q-195 (PQ-408). How block lights 2 to 4 get their data on the full layout

- **Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data, given that the Pi cannot send on CAN? (P5-420)
- **Severity.** MAJOR.
- **Why it matters.** The owner approved five lights per block on 2026-12-12. On the oval, lights 2 to 4 are driven from Pi data over hut 0's USB link. At full size the nodes are on a CAN chain where the gateway only listens (D-400 (2)). Source: system-review.md:3556.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) DCC accessory commands | EX-RAIL sends per-block accessory states; each node decodes them from its own district tap and drives a PCA9685. | No new link; D-400 (2) unchanged. | More DCC traffic for 20 blocks; firmware work; a dead district leaves its lights showing unknown (correct reading). | Accessory address plan; PCA9685 per node (address UNVERIFIED). |
| (b) Light controllers on USB, as hut 0 | Megas with PCA9685 boards on the station hub. | The approved hut 0 design. | I2C does not reach across the layout (UNVERIFIED); more USB devices beyond one segment (Q-184). | More USB devices and a light bus. |
| (c) The Pi transmits on CAN for lights only | A transmit path for one frame type. | Direct. | Amends D-400 (2) and the no-transmit rule on the safety bus (J-6). | A Pi-sourced frame on CAN. |
| (d) Lights 1 and 5 only; 2 to 4 on KITT LINK | Fewer LEDs fitted. | No new path. | Changes the 2026-12-12 approval for the full layout. | Fixture change. |

- **Ron's advice.** (a), because it needs no new link and keeps D-400 (2).
- **Physical status (D-527).** (a) possible with a stated change (EX-RAIL and node firmware; PCA9685 and pins on the node UNVERIFIED, U-423); (b) UNVERIFIED (I2C reach, USB reach); (c) possible physically, against D-400 (2); (d) possible (system-review.md:3571).
- **Expansion (D-569).** Under (a) each block added later adds accessory commands to the DCC signal of its district. The DCC bandwidth left after 20 blocks is not computed (UNVERIFIED). Under (b) each new block group far from the station hub needs its own light controller and more USB reach (Q-184).
- **Already answered.** None.
- **Explained in.** The full-size layout; Communications.

#### E.1.3 Turnout nodes

The turnout node is the controller box at each turnout: it drives the servo that moves the points, reads the point contacts, IR beams and RFID readers, drives the signal lamps, switches the frog polarity, and reports on CAN. Item J (system-review.md:1884) is the full design check. Figure: `review/physical-audit/mega-node-pinmap.svg`.

##### Q-187 (JQ-1, JQ-2, JQ-3). Node power: the supply, the servo and brown-out

- **Question.** How is 12 V supplied to the four test oval nodes, how is the servo powered and held, and how is each Mega protected against brown-out? (J-2, J-5, J-10)
- **Severity.** SAFETY.
- **Source.** system-review.md:2393, :2404, :2413.

JQ-1, the 12 V supply. Four nodes worst case about 58.7 W (every servo stalled, every lamp lit, every reader field on); typical about 20 W. The ordered GST40A12 is 40 W and would sit in its overload hiccup band.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) One GST60A12 for all four | One certified floating 60 W supply, a 2 A fast-blow fuse per node, after a bench measurement shows the worst case under about 48 W. | One mains plug. | 98 % on the paper worst case, no margin; derating at 120 VAC not read. | D-403 and D-408 recorded as amending D-242; one 0 V group. |
| (b) Two GST40A12, two nodes each | Fused radial pairs (T1 with T4, T2 with T3). | About 73 % each; one supply fault stops two nodes. | Two plugs, twice the earth leakage; two 0 V groups joined by any cross-box frog feed or BD20 lead (J-25). | Node pairing follows the frog feeds. |
| (c) One supply per node | Four certified supplies (D-242 as recorded). | Full fault separation. | Four plugs, four 0 V groups, more leakage. | Every cross-box feed joins 0 V groups. |

JQ-2, servo and Peco spring. With node power off, only the Peco over-centre spring holds the blades.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Spring kept, servo powered only during moves | Servo V+ switched by a pin in series with the keep-alive, on only for a commanded move plus settle time. | Blades stay at an end with no power; no standing stall; no live servo between moves. | One more pin and a series switch; contacts must sense the tie-bar side. | Accessory buck sized on brief stalls. |
| (b) Spring kept, servo powered as drawn | Servo live whenever the keep-alive runs. | No extra switch. | Standing stall if end points are tight; servo live between moves. | Buck sized for continuous stall. |
| (c) Spring removed | The servo holds the blades. | No spring force. | Needs servo power at all times, conflicting with the keep-alive cut; blades can drift with power off. | D-540-style passive state not met. |

JQ-3, brown-out. The Mega's stock brown-out reset is 2.7 V; it is specified only from 4.5 V, so it can run out of specification while the servo rail is live.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Brown-out 4.3 V by fuse | Extended fuse written at the bench through the ICSP header, plus an undervoltage cut-off on each keep-alive timer. | Reset before correct operation is lost; no purchase. | A bench procedure per board and after any bootloader reflash. | Bench procedure in the O&M. |
| (b) Supervisor chip | A 4.3 to 4.6 V supervisor on each Mega reset and on the timer. | No fuse change. | An extra part per node. | None on firmware. |
| (c) Both | (a) and (b). | Two layers. | Both costs. | As (a) and (b). |

- **Ron's advice.** JQ-1 (b) unless the bench-measured worst case is under about 48 W, then (a); all supply options fail safe and (b) keeps margin. JQ-2 (a): no live servo between moves and no standing stall. JQ-3 (a): the fuse closes the brown-out window with no new part.
- **Already answered.** None (card open).
- **Blocks.** Node supply order; node drawing. JQ-1 feeds Q-132 (deferred, E.3) and PQ-406.
- **Explained in.** Turnout nodes; Power and protection.

##### Q-165 (PQ-108, PQ-121, KQ-1). IR emitters, lamp rail and lamp driver

- **Question.** How are the IR emitters driven, does the keep-alive-switched lamp rail meet D-397, and which lamp driver do the nodes use? (P5-113, P5-122, K-1 to K-8)
- **Severity.** PQ-108 SAFETY; PQ-121 MAJOR; KQ-1 SAFETY.
- **Source.** system-review.md:929, :1029, :1215.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| PQ-108 (a) Per-beam IR drive | Three enables gate the D10 modulation output, one emitter per slot. | A blocked receiver cannot read a neighbouring emitter as clear; crosstalk detectable (D-001). | Three pins (the Mega has about 19 spare). | Pin map D25 to D28. |
| PQ-108 (b) One shared drive | As drawn. | No extra pins. | A blocked receiver can read a neighbour's emitter as CLEAR (PR #193). | None. |
| PQ-121 (a) Keep-alive-switched lamp rail meets D-397 | TBD62083 inputs pulled down; lamp rail cut by the keep-alive; confirmed against the datasheet first. | No part change. | Rests on the pull-down datasheet check. | D-397 addition 2 met on the Mega. |
| PQ-121 (b) High-side drivers | Source drivers so a short to 0 V reads dark. | Covers that fault. | A part change for a display-only fault (D-320). | Node board change. |
| KQ-1 (a) Keep TBD62083APG (Mega) and PCA9685 (Nano), no MAX7219 | Current designs. | Goes dark on a controller fault without firmware; one channel per lamp; lamps off the reader bus. | None found. | D-408, D-395, D-397 unchanged. |
| KQ-1 (b) MAX7221 with nine conditions | Matrix driver with the item K conditions. | Fewer driver chips. | Dark state rests on the keep-alive V+ cut; one chip serves all four heads (K-4). | Conditions added to bench checks. |
| KQ-1 (c) MAX7219 on the shared SPI bus | As item K describes. | Fewer chips. | No reset pin, keeps the last aspect lit through a controller reset (K-1); one bad write lights every lamp (K-2); about $148 CAD for the test oval. | Lamps on the reader and CAN bus. |

- **Ron's advice.** PQ-108 (a), PQ-121 (a), KQ-1 (a).
- **Already answered.** None (card open).
- **Blocks.** Turnout node design and firmware (D-408); test oval order list.
- **Explained in.** Turnout nodes.

##### Q-165 (PQ-110) = Q-183 (PAQ-3) = JQ-9. Where the test oval's 12 readers connect

- **Question.** Where do the RFID readers connect on each turnout Mega? (P5-118, P5-119, PA-17, J-14, J-15)
- **Severity.** MAJOR.
- **Why it matters.** As drawn, the readers share the MCP2515 CAN controller's SPI bus, so a reader or lead fault silences the node on CAN. Source: system-review.md:943, :1821, :2464.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| HSU on Serial1 to Serial3 (PQ-110 (a), PAQ-3 (a), JQ-9 (a)) | Each of three readers on its own Mega UART, 4-core leads, 4.7 kohm pull-up per RX, MCP2515 alone on SPI, non-blocking driver. | Level-shifted at the reader; reader faults off the CAN bus (D-409 (3)). | Every spare UART used; HSU driver to write. | P5-118 and P5-120 closed by design. |
| Buffered SPI (PQ-110 (e), PAQ-3 (b), JQ-9 (b)) | A tri-state buffer on each reader's MISO enabled by its chip select; 5 V to 3.3 V shifting; 1 MHz or less. | Existing SPI library. | More parts; readers still share the CAN controller's clock and data lines. | P5-118 reduced, not removed. |
| Software SPI (PQ-110 (c)) | Bit-banged SPI on spare pins. | No new parts; MCP2515 alone on hardware SPI. | Costs loop time; must follow P5-119 rules. | Loop budget bench check. |
| USART in SPI mode (PQ-110 (b)) | A separate bus on a USART clock pin. | Hardware SPI. | XCK pins not brought out on the reference board (UNVERIFIED for KS0002). | May be impossible. |
| Reader node per box on CAN (PQ-110 (d), JQ-9 (c)) | A separate reader controller per box. | Readers fully off the turnout node. | Four more nodes with isolated CAN and supply, about $94.66 CAD each (Mega design). | More CAN nodes. |

- **Ron's advice.** HSU on Serial1 to Serial3 (JQ-9 (a), PAQ-3 (a)). The earlier card (Q-165) advised software SPI if the loop budget held; the item J and physical audit work since found HSU the better choice.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN (system-review.md:1821, :1825). If (a) is chosen on Q-183, that one answer settles PQ-110, JQ-9, PQ-112 and JQ-10 (see Q-167 below).
- **Already answered.** None. Q-183 deferred to this report (D-539).
- **Explained in.** Turnout nodes; Physical connections audit.

##### Q-183 (PAQ-4) = JQ-17, and JQ-18. Turnout controller board, per turnout or per pair (D-539)

- **Question.** Is the turnout controller a Mega 2560 (D-408) or a Nano-family board, and is there one controller per turnout or one per pair of turnouts?
- **Severity.** JQ-17 MAJOR; JQ-18 SAFETY (a pair controller reverses D-387).
- **Why it matters.** The owner asked (D-539) for an evaluation of whether a Nano meets the requirements, the cost difference, and a full reconsideration of one controller per turnout against one per pair. Item J did that work (system-review.md:2353). In short: the classic Nano cannot take the readers within D-409 (PA-45, J-28); the Nano Every takes one reader on its serial port; the Nano R4 has on-chip CAN but uses 21 of 21 pins and its stock servo library starts at mid-travel (J-32). Per node, board-dependent parts only, before tax and shipping: Mega design $62.21 CAD; clone Nano $43.94; Nano Every $50.80; Nano R4 $45.18; genuine Nano $69.48. Once readers need their own nodes (any Nano-family board on the oval except the R4 with buffers), four reader nodes are added: oval totals against the Mega are about +$378.71 CAD (genuine Nano), +$210.59 (Every) and +$160.01 (R4). A Mega per pair does not fit as drawn (J-33); a Nano per pair is not possible (J-34); the net saving of a pair controller is about $120 CAD on the oval and $255 to $300 CAD at full size (estimates).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-17 (a) = PAQ-4 (a): one Mega 2560 with sensor shield per turnout | Readers on HSU. | Pins for every function (49 to 53 of 68 used); 8 kB SRAM; lamps dark by hardware; cheapest on the oval once readers are counted. | Larger board and box. | D-408 final. |
| JQ-17 (b): Nano R4 per turnout after a bench prototype | On-chip CAN. | About $17 CAD less per node. | MISO buffers; 21 of 21 pins; servo start defect; libraries UNVERIFIED; D-395 re-approval. | New platform. |
| JQ-17 (c) = PAQ-4 (b): classic Nano with reader nodes on CAN | D-395 board, readers on separate nodes. | Smaller board. | Reverses D-409 and D-410 for the oval; about +$379 CAD on the oval; beam enables on an MCP23017. | Four more CAN nodes on the oval. |
| JQ-18 (a): one controller per turnout | As drawn (D-387). | Keeps D-329 layer 5 independence; fits as drawn. | Cost only. | None. |
| JQ-18 (b): one Mega per pair | Lamp shift registers, a 2 A or larger buck, both turnouts in one district, readers capped at three. | About $120 CAD (oval) and $255 to $300 CAD (full size) saved. | Reverses D-387 (SAFETY) and D-329 layer 5; does not fit as drawn; a dead pair node takes out both turnouts of an interlocked pair. | Box positions redrawn against D-456. |

- **Ron's advice.** JQ-17 (a) and JQ-18 (a). The Nano R4 is a candidate for later only after a bench prototype (J-32).
- **Expansion (D-569).** The Mega leaves 15 to 19 pins spare per node (49 to 53 of 68 used); the Nano R4 leaves none. A per-turnout controller adds turnouts one box at a time.
- **Already answered.** None. Owner's note on Q-183 (D-539): evaluate the Nano and the cost difference, and reconsider per turnout against per pair; D-408 stays the working assumption.
- **Explained in.** Turnout nodes.

##### Q-178 part 7 = JQ-6. Frog relay rating

- **Question.** Is the frog relay rated for a district short?
- **Severity.** MINOR (J-38); the Q-178 card is MAJOR.
- **What changed since the card.** The card compared a G5V-1 (1 A) with a 5 A district short. Item J found the order list has the Omron G2R-1-E (16 A continuous, 30 VDC resistive); BOM line 8 still lists a G2R-2 at 5 A (PA-54). The DRV8874 cuts a short at 6 A minimum, 10 A typical, and retries every 2 ms (J-38, system-review.md:2256). The card's own options were "a frog relay rated for the district short" or "keep the G5V-1", and the card advised a heavier relay, because a 1 A contact on a 5 A short welds or burns. With the G2R-1-E (16 A) on the order list, item J changes the advice to JQ-6 (a): the G2R-1-E is the rated relay, used under the switching rule (system-review.md:2438 to :2444).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-6 (a): G2R-1-E with a switching rule | Only the enable relay's NO contact makes and breaks frog current; the route relay changes over only with the enable open (drop, wait 25 ms or more, move); BOM line 8 corrected. | 16 A continuous against 6 to 10 A pulses; already on the order list. | NC rating not listed by UL and CSA; contact wetting below 100 mA. | Periodic frog continuity check in maintenance. |
| JQ-6 (b): a heavier relay | Larger relay. | None found. | Larger coil and part. | Budget change. |

- **Ron's advice.** (a).
- **Already answered.** Q-178 parts 1 to 5 (D-541), see part 6 above.
- **Explained in.** Turnout nodes.

##### Q-167 (PQ-112) = JQ-10 = Q-183 (PAQ-3 (a), full-size part). RFID readers on the full layout

- **Question.** On the full layout, where do readers in blocks with no turnout connect? (P5-130, PA-39, J-16)
- **Severity.** MAJOR.
- **Why it matters.** Many full-layout blocks have no turnout, and D-409 requires a short lead from each reader to its controller. Source: system-review.md:961, :2473.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| PQ-112 (a) = JQ-10 (a): reader nodes on CAN, turnout node design | One per block group, Mega, isolated CAN, HSU readers. | One board type, one firmware base, one spare pool; keeps the Pi listen-only (D-400). | More CAN nodes and 12 V load (PA-40). | Node count into the full-size plan. |
| JQ-10 (b): reader nodes on a cheaper board | Nano R4 after the J-32 prototype. | About $33 CAD less per node. | Second firmware and spare pool; unproven libraries. | Depends on JQ-17 (b) results. |
| PQ-112 (b): readers on the nearest turnout node | SPI line drivers on long leads. | No reader nodes. | Long SPI leads beside the track feeders. | D-409 (5) not met. |
| JQ-10 (c): readers only at turnouts | No readers elsewhere. | No reader nodes. | Blocks without turnouts get no identity or direction. | Tracking gaps. |

- **Ron's advice.** PQ-112 (a) = JQ-10 (a), confirmed after the test track CAN bench checks and once the full-layout station positions are known.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN. If (a) is chosen on Q-183, that one answer settles PQ-110, JQ-9, PQ-112 and JQ-10.
- **Expansion (D-569).** The full-size CAN chain on route revision 2 is about 64 to 71 m installed for 17 to 22 nodes, against 168 to 198 m allowed (300 m less 6 m per node, S-9.7.1.1; system-review.md:3206, :3044). Each added node costs 6 m of allowance plus its own run. The installed length, the bit timing and any node count beyond 22 are to be confirmed by the bench test at the installed length (L-117). Readers range from 10 to 40 at full build-out depending on this answer (system-review.md:3042).
- **Already answered.** PQ-122 (a): the RFID bench lot first ($45.40 CAD), the full order ($306.50 CAD) after its checks pass (D-547). PQ-114 stays deferred to after Phase 5 (Q-044; E.3). PQ-112 deferred to this report at 07:19 UTC 2026-12-22 (00:19 Vancouver, UTC-7).
- **Explained in.** Turnout nodes; Communications.

##### Q-189 (JQ-11 to JQ-16). Readers and the CAN link on the turnout nodes

- **Question.** Six choices on the RFID bench lot, reader direction and fields, and the CAN cable, link spec and isolated supply.
- **Severity.** MAJOR.
- **Source.** system-review.md:2482 to :2533.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-11 (a) Widen the bench lot | $45.40 CAD lot plus one anti-metal tag pack; tests at real car height with and without car weight, and on a die-cast locomotive. | Results decide whether 13 readers and 50 stickers are the right parts. | Short delay. | Runs on a bench supply (D-264). |
| JQ-11 (b) Bench lot as listed | The $45.40 CAD bench lot as listed (D-547), without the anti-metal tag pack or the car-height and die-cast cases. | No added parts. | The cases (a) adds are not tested before the full order (Ron's reading). | Full order after the listed checks (D-547). |
| JQ-12 (a) Direction from straight-block pairs only | Curve readers give identity only. | No hardware change. | Direction only after a straight. | Tag rules document. |
| JQ-12 (b) Longer pair window on curves | Code and configuration change. | Direction on curves. | More chance of pairing reads from different passes. | occupancy.toml change. |
| JQ-13 (a) Fields alternate (D-409 (1)) until the bench lot | Fields switched in turn within each box. | No field interference; lower current. | About 1.3 read attempts per reader at 60 mph scale. | Maximum scale speed over readers set low. |
| JQ-13 (b) Fields on together where proven | For readers staggered 150 mm or more that the bench shows do not interfere. | About 3 attempts at 60 mph scale. | Needs bench proof per spacing. | D-409 (1) amended. |
| JQ-14 (a) NMRA S-9.7.1.1 pinout | Pins 1 and 2 CAN_H and CAN_L, 3 and 6 ground, others passed through; main's colour rule corrected. | Matches the standard and D-412. | A jack that fits perfboard needed. | Documentation PR. |
| JQ-14 (b) Main's colour rule | Blue pair CAN, brown pair ground, screw terminals. | Existing text. | Conflicts with D-412 and S-9.7.1.1. | D-412 amended. |
| JQ-15 (a) Written CAN link spec, Pi listen-only | Node id checked at boot; id, tag, build and DCC address in every frame; heartbeat node to Pi only; Pi-to-node direction replaced by DCC presence and CSB1 expiries. | Meets D-545's intent with no transmit path from the Pi (D-228, D-400). | D-545's "heartbeat each way" read as met by other paths. | Firmware and Pi service work. |
| JQ-15 (b) Pi heartbeat on the bus | Rate-limited gateway frame. | Literal "each way". | Reverses D-400 (2). | Pi transmit path onto the safety bus. |
| JQ-16 (a) R1SX with preload | Keep the ordered isolated DC-DC with a 250 ohm preload; record the 1 kVDC barrier. | Parts already ordered. | About 20 mA wasted per node. | Logic budget includes it. |
| JQ-16 (b) R1SX 3 kV version | Higher barrier part. | 3 kVDC barrier. | Different part. | Order change. |
| JQ-16 (c) Integrated isolated transceiver | For example TI ISOW1044 (price, stock, footprint UNVERIFIED). | One part fewer. | SMD on an adapter; not checked. | BOM change. |

- **Ron's advice.** (a) on all six. For JQ-16, price (c) for full size.
- **Note on JQ-11 (b).** system-review.md:2487 words (b) as "full order now", which D-547 has since overtaken (the bench lot comes first in any case). The card words (b) as "bench lot as listed", which is the wording used above.
- **Expansion (D-569).** JQ-15 (a) gives every node an id held in EEPROM and checked against straps at boot, sent in every frame (system-review.md:2519). The number of ids the strap scheme allows, and so its node ceiling against 17 to 22 nodes at full build-out and later growth, is not stated in the record (UNVERIFIED). JQ-14 and the CAN length: see Q-167 (64 to 71 m installed against 168 to 198 m allowed).
- **Already answered.** None (card open). JQ-4, JQ-5, JQ-7 and JQ-8 were answered (a) by D-567.
- **Blocks.** Node drawing; RFID order; CAN cable.
- **Explained in.** Turnout nodes; Communications.

#### E.1.4 Station machines and the beer chain

The beer chain is the sequence from the fridge to the person: loading (fridge and elevator), the train run, unloading (the unloader), the wall lift, the pickup and the BOS-1 order station. Figures: `review/phase5-steps-3-5/step3-beer-chain-sequence.svg` and `review/phase5-steps-3-5/step3-beer-chain-safety.svg`.

##### Q-180 (PAQ-7). Rev H connectors J5 and J3 are the same part

- **Question.** On Rev H, J5 (the serial link to the Pi) and J3 (the motor connector) are the same JST B4B-XH-A 4-pin part, so a J5 lead fits J3; change J5 before the boards are made? (PA-6)
- **Severity.** SAFETY, urgent.
- **Why it matters.** A lead plugged into J3 puts motor phase output (up to 24 V) onto the Pi and hub side, with no barrier. The owner approved 10 boards at 04:39 UTC 2026-12-22 (21:39 Vancouver 2026-12-21, UTC-7) (D-530). Source: Q-180 card; system-review.md:1862.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Change J5 on this order | riley316 asks PCBWay; J5 becomes a connector a 4-pin XH lead cannot enter. | Removes the hazard at the board. | Footprint change, re-quote, short delay; possible only if production has not started. | J5 leads made to the new part. |
| (b) Keep the boards, control the leads | Colours and labels on both leads, a cover over J3 once the motor lead is fitted, a check of each lead before power. | No delay. | Relies on people every time a lead is moved. | Commissioning step added. |
| (c) As (b), plus a second USB isolator | The station hub goes behind one more USB isolator, so a wrong lead cannot reach the Pi. | A mis-plugged lead no longer reaches the Pi. | A hub behind an isolator at full speed is untested (UNVERIFIED); one more hub tier and part. | USB tier count rises by one (Q-184). |

- **Ron's advice.** (a) if the order can still be changed; otherwise (c).
- **Already answered.** Deferred to this report at 07:38 UTC 2026-12-22 (00:38 Vancouver, UTC-7) (D-551). The note to riley316 asking whether PCBWay has started is not posted, and the order proceeds as it stands. Ron's note on D-551: if production starts before this report is settled, (a) is no longer open and the choice is between (b) and (c). Whether production has started is not known (UNVERIFIED).
- **Blocks.** Rev H order (D-530); J5 leads.
- **Explained in.** Physical connections audit; The 2026-12-15 incident and mitigations. Figure: `review/physical-audit/isolation-domains.svg`.

##### Q-193 (PQ-301). Unloading siding track cut-out

- **Question.** Does the unloading siding get a relay track cut-out, and which contacts must be closed for its feed to be live? (P5-306, P5-315)
- **Severity.** SAFETY.
- **Why it matters.** "Train stopped" at the unloader has no defined source (D-511). A coil fed only through the plates-open-and-clear contact keeps the siding live whenever the plates are open, which includes the manual pickup of the first full-size runs. Source: system-review.md:2919.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Cut-out with three contacts in series | A relay in the siding feed, its coil fed through the plates-open-and-clear contact, a pickup key switch (RUN or PICKUP) and an ES2 relay contact; opens on a broken wire or lost coil. | No train in the siding can move by any means while the plates grip; the siding is dead while a person reaches in; an ES2 press also makes the siding dead; needs no CSB1 pin. | A relay, gap set, key switch and one more ES2 contact; BD20 blind while dead; a welded contact fails unsafe unless the relay is force-guided and read back (BC-306); the person must turn the key. | Dispatcher rule P5-305; plates sensor must give an active healthy signal (PA-9); key procedure in the D-534 report. All parts UNVERIFIED. |
| (b) Cut-out on the plates contact only | As (a) without the key switch and ES2 contact. | Fewer parts; dead while the plates grip. | Live during every manual pickup; an ES2 press does not stop a train in the siding. | P5-315 stays open. |
| (c) No cut-out | The not-home hold at the CSB1 once an input exists (D-511 (4)). | No track change. | Hand-throttle driving not covered; depends on PQ-305; live during the pickup. | "Train stopped" stays undefined. |

- **Ron's advice.** (a): the only option that covers every way of driving a train and makes the siding dead while a hand is in it.
- **Already answered.** None (card open).
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-303). Can-fall protection at the transfer points

- **Question.** Must every can transfer point have a catch below it and a hardwired check that the receiving car or cart is in place? (P5-302)
- **Severity.** SAFETY.
- **Why it matters.** The rail is at about 2.30 m. Only the Pi checks that the car is under the elevator ramp and the gondola under the unloader. A can of about 0.37 to 0.39 kg falling from about 2.30 m lands in a room in use. Source: system-review.md:2933.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Catch and hardwired permissive | The L22 catch under every transfer point, plus a mechanical stop at the ramp end and roll-off that only the car or gondola in place opens, or contacts the station boards read. | A Pi fault or wrong port cannot drop a can on a person. | Mechanical design on #173; inputs are short. | #173 ramp and roll-off designs; L22 confirmed for stations. |
| (b) Catch only | L22 at the stations; permissives through the Pi. | No mechanism change. | A dropped can still leaves the station; only the catch stops it. | L22 confirmed for stations. |
| (c) Pi checks only | Arrival check and Pi permissives. | Nothing new. | Depends on software and the right port (P5-101). | None. |

- **Ron's advice.** (a).
- **Already answered.** None.
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-304). Pinch protection at the pickup (wall lift)

- **Question.** Does D-482's rule (detect a hand and release, not only stop) also apply to the wall lift at the pickup opening? (P5-303)
- **Severity.** SAFETY.
- **Why it matters.** The lead screw can push about 460 N before losses; the hand-clear sensor fails "clear" on a broken wire (PA-9); a power-off hold required by D-540 can keep a trapped hand trapped. Source: system-review.md:2947.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Detect and release, with a no-trap hold | Measured force at the chosen motor current; a guard that leaves the basket path reachable only at the bottom and stopped; a hand-clear sensor with an active healthy signal; a D-540 hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path). | Same rule at both places a hand meets a machine; D-482 and D-540 both met. | Lift design work; one input for hand clear. | #173 lift and towers; D-540's hold narrows to non-trapping methods. |
| (b) Guard and hand-clear sensor only | As (a) without the force evaluation and with any hold method. | Less work. | Force unknown; a brake or self-locking stage can hold a trapped hand. | D-540 unchanged. |

- **Ron's advice.** (a): a held lift that traps a hand is the case D-482 names.
- **Already answered.** None.
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-305). How station holds and stop beams reach the command station

- **Question.** How do the stop beams and station holds reach EX-RAIL on the CSB1? (P5-301)
- **Severity.** SAFETY.
- **Why it matters.** 6 to 8 inputs are needed against about 5 free CSB1 pins without the 8874 shield and none with it; 3.3 V logic; 9 to 11 m runs at full size; no isolation designed. Source: system-review.md:2960.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) One isolated input board at the CSB1 | An optocoupler per input, field loops powered from the station side, open loop reads stop or not home. | Pi-independent as decided; one barrier point; could also take BD20 outputs (PQ-115 (b)). | A new board and cable runs; expander support in the KITT build UNVERIFIED (U-302). | CSB1 pin plan; PAQ-2 sets direct pins or expander. |
| (b) Relay cut-outs where possible, plus (a) for the beams | D-506 pattern at each station siding (PQ-301); only the stop beams need CSB1 inputs. | Fewer inputs (4 on the oval, up to 6 with parking beams); covers hand throttles. | Replacing the not-home hold with a cut-out amends D-511 (4) unless accepted as the station-node hold. | As (a), smaller. |
| (c) Through the Pi | Station boards read the holds; the Pi enforces them. | No new hardware. | Not Pi-independent; against D-511 (4), D-517 and D-510 (1). | Those decisions amended. |

- **Ron's advice.** (b) with (a) for the remaining inputs.
- **Expansion (D-569).** The test oval alone needs 6 to 8 inputs against about 5 free CSB1 pins without the 8874 shield, and none with it (system-review.md:2964). Each station added later adds its holds and stop beams. (b) takes the holds off the CSB1 inputs, so it leaves the most room; (a) adds inputs one board at a time, through direct pins or an expander (PAQ-2). The input count at full size and beyond is not yet sized (UNVERIFIED). The expansion view supports Ron's advice ((b) with (a)) rather than changing it (Ron's reading).
- **Already answered.** None.
- **Blocks (Q-193 as a whole).** Station designs (#172, #173); CSB1 input plan; first full-size runs.
- **Explained in.** The beer chain; Physical connections audit.

##### Q-197 (PQ-306). Where unloading is confirmed at full size

- **Question.** At full size, how does the person who took the can confirm it, so that the next leg may start? (P5-307)
- **Severity.** MAJOR.
- **Why it matters.** TAKEN is typed at the Pi's own keyboard (D-511 (1)). It releases the next leg, so whatever confirms it is a train-release trigger and needs its own message class in a D-545 link spec. Source: system-review.md:2974.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Pi keyboard within sight of the pickup | Follows Q-170 and PQ-118. | No new hardware or trigger. | Ties the enclosure or keyboard position to the pickup. | Decided with Q-170 and PQ-118. |
| (b) BOS-1 card tap | The Pi accepts a tap at the pickup as TAKEN, logged with the card. | Existing hardware; identifies who took it. | Makes the order station a train-release trigger; any card, including a copied UID (P5-138), could start a train while a hand is at the car. | Amends D-511 (1) for full size; BOS-1 link spec changes. |
| (c) Wired CONFIRM button at the pickup | One input on a pickup-corner board, sent as its own message class. | A dedicated gesture that cannot be confused with an order. | Competes for the wall-lift board's one spare input (P5-303); still a train-release trigger. | Input allocation; link spec. |

- **Ron's advice.** (c) if the input allocation leaves an input free, otherwise wait with Q-170. The typed TAKEN stays the fallback, and the test oval stays typed.
- **Already answered.** None.
- **Explained in.** The beer chain; KITT LINK as the tool.

##### Q-184 (PAQ-6, PAQ-8). Full-size machine links and cables into the wellness room

- **Question.** How do the full-size machines link to the Pi, and how do cables reach the wellness room? (PA-16, PA-38)
- **Severity.** MAJOR.
- **Why it matters.** From a print-area enclosure the stations are 7.7 to 10.9 m away by route, beyond one passive USB segment (about 5 m). The wellness room's e-stop (D-518) and hatch devices need cables in, and no new openings are planned except the two hatches. Source: system-review.md:1851, :1873.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| Links (a): print-area enclosure, station hub through a USB repeater | Self-powered station hub H2 at the stations, fed from hub H1 through an active USB repeater; short J5 leads. | Keeps D-333 and D-503 as decided. | Extends the Pi's ground domain to the stations; one hub loss stops every machine (P5-152); hatches not within 5 m of H2. | A station receptacle for H2. |
| Links (b): enclosure in the pool table room | Pi, CSB1 boards and boosters near the stations. | Short USB runs. | Longer track feeds and links to the other end; screen and keyboard move. | District and booster plan redone (PA-40). |
| Links (c): station bus on Cat5e (RS-485 or CAN) | One isolated adapter at the Pi; a transceiver at each station (not designed). | Made for distance; one barrier point. | New hardware and firmware at every station; Rev H has no transceiver header; pinout must not mate with the CAN chain (PA-46). | Answers PQ-114 (Q-044). |
| Wellness (a): through the hatch frames | A gland or channel in each hatch's fixed frame. | No new opening. | Frame design must take it. | R-wall-hatch includes the route. |
| Wellness (b): a separate sealed sleeve | A new penetration. | Clean routing. | A new opening; L19 amended; seal review. | L19 changes. |
| Wellness (c): no device inside the room | The room's e-stop moves outside. | Fewer cables. | Changes D-518's e-stop position. | D-518 amended. |

- **Ron's advice.** Decide the enclosure position first (Q-170). With the print area: links (a) for the first full-size runs and (c) as the long-term path; wellness (a).
- **Expansion (D-569).** USB through hubs and repeaters reaches at most about 30 m from the Pi (PA-16), so each added station far from the enclosure needs another tier; a station bus on Cat5e (c) is made for distance and further stations (D-501).
- **Already answered.** None. Deferred to this report at 06:35 UTC 2026-12-22 (23:35 Vancouver 2026-12-21, UTC-7).
- **Explained in.** Physical connections audit; The full-size layout. Figure: `review/physical-audit/data-links.svg`.

#### E.1.5 Full-size layout and the building

Figures: `review/full-size-layout-study/fig8-combined.svg` (combined route, revision 2) and `review/full-size-layout-study/fig9-phase1.svg` (phase 1).

##### Q-175. The combined route and its turnout count

- **Question.** Is the combined route the design route for the full-size layout, and with how many turnouts? (D-528, D-531)
- **Severity.** SAFETY.
- **What has changed since the card.** The card asked about the route as drawn at 03:50 UTC (about 242 ft, 12 turnouts). Route revision 2 followed the owner's markup: about 255 ft of main, six junctions, two passing sidings, 14 turnouts at maximum build-out, the wellness route as a reversing section, and a third wall opening at W2 (D-554; study 6.3b). D-554 (3) records the owner's note that the drawing shows maximum expansion and the kitchen and wellness room part is built first. Ron's reading, to confirm: whether D-554 also confirms revision 2 as the design route is not stated, so the route as a whole is shown as open here. PQ-405 (b), if chosen, brings the count to 12.
- **The two open parts.** The card's options were "Confirm the combined route (about 242 ft)" and "Confirm 12 turnouts (amends D-396)"; D-531 (3) deferred both to this report. Applied to revision 2 they read:
  1. Confirm combined route revision 2 as the design route (yes, or choose another route from the table below).
  2. Confirm the turnout count at maximum build-out: 14 as drawn (D-554), or 12 if PQ-405 (b) is chosen.

The table gives the routes the layout study compared, as background to part 1.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| Combined route, revision 2 (Figure 8) | North straight east to the east wall, east leg with the station sidings, south leg through W2, arrival leg, inner west leg, wellness route, south straight and U-turn; one direction of running. | Follows the owner's markup; about 255 ft; second train on the oval; hatches closed except on routed runs; stations outside the wellness room. | Over the south desk row (allowed, D-531); 14 turnouts; a W2 opening through the upper cabinets. | Six junctions and two passing sidings for the nodes and dispatcher; districts and boosters sized for about 255 ft. |
| S, the owner's sketch shifted off the desks (Figure 7) | Phase I loop round lounge, wellness room, pool table and kitchen; Phase II through the open aisle. | About 237 ft; every lap shows the hatches. | Two W2 crossings; loading inside the wellness room; turnouts past 11. | Hatches cycle every lap (R-wall-hatch). |
| C1, east loop (Figure 3) | One loop, both stations in the pool table room. | Shortest (about 100 ft); no wall openings beyond the hatches. | Hatches cycle every lap. | Smallest first build. |
| C2, inner loop with a wellness route (Figure 4) | Inner loop; separate interlocked route through the wellness room when routed. | Hatches closed except on routed runs. | Two more junctions, about 14 ft more than C1. | Two more interlocked junctions. |
| C3, C1 plus an open-band oval (Figure 5) | C1 plus a closed oval in the open aisle. | Second train independent of the beer train. | About 165 ft. | One more district. |

Source: study section 6.4a.

- **Ron's advice.** On the card (before revision 2): confirm the combined route and 12 turnouts, with the L22 catch over desks. Applied to revision 2 (Ron's reading, to confirm): confirm revision 2; turnout count 12 if PQ-405 (b) is chosen, otherwise 14.
- **Expansion (D-569).** Revision 2 is the maximum build-out drawn so far (14 turnouts); D-569 asks that growth beyond it stay possible. PQ-405 (b) removes one passing place; that trade-off is set out under PQ-405.
- **Already answered.** D-531 (04:45 UTC 2026-12-22, 21:45 Vancouver 2026-12-21, UTC-7): the oval may run over desks on its straight section (L1 amended), and the L22 derailment catch is required wherever track is over desks. The route as a whole and the turnout count were deferred to this report.
- **Blocks.** Route design; L1; turnout count; Q-190; PQ-401; PQ-405.
- **Explained in.** The full-size layout.

##### Q-169. L1 scope (chair zone, private offices) and the wellness room

- **Question.** Does "no trains over desks" (L1) cover the chair zone of the window desk row and the private offices, and do trains pass through the wellness room on every lap or on routed runs only?
- **Severity.** SAFETY.
- **Source.** Q-169 card; study sections 3, 6 and 9 (question 1 and 6).

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| L1 (a): desks and their chairs both count | No track over the window-row chair zone. | Keeps track off seated people. | Narrows where track may run near the window desk row. | Study's rule check applies the wider zone. |
| L1 (b): desks only | Track allowed over the chair zone. | More route freedom. | Track over seated people. | L22 catch would apply there. |
| Wellness C1: every lap | Trains run through the room on every lap; both hatches cycle every lap. | Room always part of the show. | Hatches open with the room in use. | R-wall-hatch cycles. |
| Wellness C2: routed runs only | A separate, interlocked route used only when the room is free; both hatches closed otherwise. | Fits D-518's e-stop inside the room and the closed-room hazard of Q-152. | Two more junctions. | Revision 2 already draws the wellness route as a separate route. |

- **Private offices.** The card asks whether L1 covers them but gives no separate options; the answer is open.
- **Ron's advice.** The study advises desks and chairs both count. Ron's view on the wellness room: C2. The effect of the chair zone on revision 2's north straight is not checked in this draft (UNVERIFIED).
- **Already answered.** D-532 (04:46 UTC 2026-12-22, 21:46 Vancouver 2026-12-21, UTC-7): track is acceptable over the kitchen island, lounge seating and pool table with seismic restraint (N1) and the L22 catch. The chair zone, private offices and wellness room were deferred to this report (Ron's reading).
- **Blocks.** Choice of route; hatch use; L1 checks.
- **Explained in.** The full-size layout; Fail-safes and safety.

##### Q-190. Phase 1: lay 6 turnouts or 8 (held open)

- **Question.** In phase 1 (kitchen and wellness room, D-554), are T-W and T-S, where the later main joins the inner loop, laid now as turnouts held fixed, or added later?
- **Severity.** MAJOR.
- **Why it matters.** Phase 1 is about 121 ft of main (inner loop about 76 ft, wellness route about 46 ft), with the loading and unloading sidings, the stations, both hatches and e-stops ES1 to ES5, and no track over desks. Source: Q-190 card; study 6.3c.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) 6 turnouts now | T-L, T-E and the two station sidings; T-W and T-S added later. | Two fewer turnouts now. | Later main means cutting into soldered track; three phase 1 BD20s have no reading node and need a monitor node M-PD1 (system-review.md:3042). | One more monitor node. |
| (b) 8 turnouts, T-W and T-S fixed and dead until their nodes are fitted | Both laid now, each held in one position with its frog isolated and dead until its own node exists (D-387). | The loop is not lifted later; behaves as plain track until fitted. | Two turnouts bought now. | Nodes can wait. |

- **Ron's advice.** (b).
- **Expansion (D-569).** (b) leaves the two junctions to later phases already in the track.
- **Partial answer, shown as open.** The owner's dashboard row at 20:14 UTC 2026-12-22 (13:14 Vancouver, UTC-7) chose (b) 8 turnouts. The owner then said to wait until the stakeholder report, confirmed at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568). The item is open, with a lean to (b). Phase 5 step 4 keeps both cases.
- **Blocks.** Phase 1 track order and node count.
- **Explained in.** The full-size layout.

##### Q-194 (PQ-405). The north passing siding's turnouts over the desks

- **Question.** May the north passing siding's two turnouts stay over the south desk row, or should the siding be dropped or moved with the U-turn? (L11; P5-408)
- **Severity.** SAFETY.
- **Why it matters.** L11 (D-522) needs every turnout and fixing reachable from a stepladder on open floor; D-531 allowed only track over desks. Source: system-review.md:3510.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Move both turnouts to open floor | East turnout between pods 3 and 4; the west turnout leaves no room for an SL-E88 clear of pod 2, so the U-turn moves west, over or against pod 1. | L11 met for turnouts; passing place kept. | Geometry does not fit as drawn (UNVERIFIED, U-425); east turnout close to T-A. | U-turn and PD-4 block plan redrawn. |
| (b) Delete the north passing siding | 12 turnouts at full build-out. | No turnout over desks; two fewer nodes. | One passing place on the oval. | D-554's 14 becomes 12. |
| (c) Keep them and amend L11 | Maintenance only with desks cleared and a platform ladder, logged. | As drawn. | Work at height over furniture; L22 catch and node access conflict. | L11 amended. |

- **Ron's advice.** (b), unless a scale drawing shows (a) fits.
- **Physical status (D-527).** (a) UNVERIFIED geometry (not a site measurement); (b) possible; (c) possible with an L11 amendment (system-review.md:3524).
- **Expansion (D-569).** (b) removes one passing place, which limits running more than one train. (a) and (c) both keep it: (a) only if a scale drawing shows it fits (UNVERIFIED, U-425), at the cost of a redrawn U-turn and PD-4 block plan; (c) as drawn, at the cost of an L11 amendment and maintenance over cleared desks. D-569 names this case. Ron's advice stays (b) unless a scale drawing shows (a) fits; the D-569 revision pass over every recommendation is not yet done (handoff/ron.md:107), and the final draft states whether it changes this advice.
- **Already answered.** None.
- **Explained in.** The full-size layout.

##### Q-170. KITT LINK screen and control enclosure positions

- **Question.** Where do the KITT LINK screen (a TV) and the control enclosure go on the full layout?
- **Severity.** MAJOR.
- **Why it matters.** The enclosure holds the Pi, the CSB1 command station and boosters, the USB isolators and hub H1, the CAN gateway, the supplies, the master e-stop relay and the layout GFCI bar. Its position sets the district runs, the CAN chain start and the station link method; the screen position sets only the video and input runs. D-542 keeps wall backing and receptacles out of the fit-out for now. Source: study section 6.7.

Screen candidates (T3 and T4 are the two added at the owner's request, D-543):

| Option | Where | Physically possible (D-527) | Pros | Cons and effects |
|---|---|---|---|---|
| T1 (studied) | W2 west face, arrival side | With a stated change: surface frame or floor stand (D-542); HDMI about 3 to 5 m from a print-area enclosure | Faces the arrival and the suite entry; next to E1 | Beside or in place of the client signage; a wall mount later means opening the boards |
| T2 (studied) | Wellness room W1 west face, lounge side | With a stated change: no backing; HDMI about 12 to 14 m, needs an active cable or extender | Seen from the lounge and north workstations | Long video run; powered extender boxes; not visible from the arrival |
| T3 (new) | Floor stand in the pool table room facing the pickup | With a stated change: restrained stand; HDMI about 9 to 12 m from E1 (active), about 2 m from E2; no floor receptacle shown | Beside the pickup and BOS-1 | A stand in a room with a pool table; mains extension until a receptacle is added |
| T4 (new) | Floor stand in the arrival lounge facing the suite entry | Possible: HDMI about 4 to 6 m from E1 (passive); a general receptacle shown nearby (circuit to confirm) | First thing a visitor sees; short run | Under the arrival loop (catch required, D-532); a stand in a seating area |

Enclosure candidates (E2 and E3 are the two added, D-543):

| Option | Where | Physically possible (D-527) | Pros | Cons and effects |
|---|---|---|---|---|
| E1 (studied) | Print area, clear of the route | With a stated change: stations 7.7 to 10.9 m, so a station hub through a repeater or a station bus (Q-184); district bus about 41 m to the far end passes with about 0.52 ohm left (L-119) | Near the electrical middle of the route; short track feeds both ways; near T1 and T4 | Station links need H2 or a bus; hatches not within 5 m of H2 |
| E2 (new) | Pool table room, corridor wall east of the lockers | With a stated change: stations and BOS-1 within about 2 to 6 m (one USB segment); hatch 1 about 12 m; district runs about 7 to 8 m longer, so the L-119 margin shrinks | Short machine links; operator at the stations also has the master e-stop | Long track feeds to the oval; screen and keyboard move with it (T3) |
| E3 (new) | Arrival area, against the boardroom's east face | With a stated change: stations about 13 to 16 m by route (station bus or H2 with repeaters) | Close to the oval and T4 | Longest machine links; under the arrival loop; seating area; suite entry corridor (L9) |

What to consider for any other location (study 6.7): USB segment and hub tier limits for machine links (L-20, PA-16); the CAN chain starts at the enclosure (the study's figure of about 60 to 65 m installed against about 180 m allowed, L-117, is for the earlier route; on revision 2 from E1 it is about 64 to 71 m installed against 168 to 198 m allowed, system-review.md:3206); district bus trip margin and RailSync kept under 0.5 m (L-119, L-25); HDMI length and the TV's earthed cord (P-9, L-18); network drop (PQ-113); GFCI and receptacles (D-451, D-542); e-stop reach (D-509, D-518, L5); visibility, front access, ventilation, no door swing or egress path (L9, L11); restraint of floor-standing boxes (S2); and the effect on district boundaries, CAN chain start and station link method.

- **Ron's advice.** On the card: the TV on the W2 west face (T1) and the enclosure in the print area (E1), subject to the physical audit. The study's additions (T3, T4, E2, E3) have no separate advice.
- **Expansion (D-569).** The enclosure needs spare space for added boosters, supplies and isolators; E1's central position keeps track feeds short both ways. Space allowances are not yet sized (UNVERIFIED).
- **Already answered.** Deferred at 06:49 UTC 2026-12-22 (23:49 Vancouver 2026-12-21, UTC-7) (D-543), with the request for two more locations each and the considerations above.
- **Blocks.** Detailed design of the route and stations; Q-184; PQ-306; PQ-406; PQ-502.
- **Explained in.** The full-size layout; KITT LINK as the tool.

##### Q-173 question 10. Hazardous materials survey of the coffer finish

- **Question.** Is there a hazardous materials survey for the suite covering the coffer ceiling finish?
- **Severity.** SAFETY.
- **Why it matters.** Spray texture was seen on other floors; no survey was found in the folders read. A survey is needed before any anchor into the coffer slab. The site sheet says photograph only, do not touch the sprayed finish.
- **Options (card).** (a) A survey exists: say where. (b) No survey: arrange one before any anchor.
- **Ron's advice.** No anchor of any kind until the building questions are answered, and the survey before any drilling.
- **Already answered (D-546, 07:16 UTC 2026-12-22, 00:16 Vancouver, UTC-7).** Question 11: no structural engineer for this scope (against Ron's advice); the study's section 4.6 sets out how hangers, bracing and station frame anchors are sized and checked without one (rules L14, L16, L20). Question 12: ask for the base-building sprinkler layout; joe-braun-FLOW marks the existing heads on the plan and photographs them. Question 13: disregarded. Question 15: the wellness wall W1 is not rated.
- **Blocks.** Any anchor into the ceiling or walls; the hanger design.
- **Explained in.** The full-size layout; Fail-safes and safety.

#### E.1.6 KITT LINK, the Pi and operation

Figures: `review/phase5-steps-3-5/step5-kitt-link-roles.svg` and `review/phase5-steps-3-5/step5-operator-day.svg`.

##### Q-162 (PQ-118). Wired keyboard, Bluetooth off

- **Question.** Are the lap's ON and GO answers typed only on a wired keyboard, with the Pi's Bluetooth off? (P5-111, P5-131)
- **Severity.** SAFETY.
- **Why it matters.** The keyboard gives the lap's ON and GO. A wireless one works out of sight of the track, can be paired by mistake or receive injected keystrokes (CVE-2023-45866, patched in current BlueZ), and can drop or repeat keys. Likelihood low; the consequence is a train moving. The lost Pi used a wireless keyboard and mouse. Source: D-544 (4); system-review.md:1007.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Wired keyboard and mouse, Bluetooth off | A wired set on the Pi's hub; Bluetooth disabled and checked at commissioning. | No radio path to the motion prompts; about $20 to $30 CAD. | A cable to the screen position. | Keyboard sits within cable reach of the Pi (Q-170). |
| (b) Wireless keyboard allowed | As used on the lost Pi. | No cable. | A radio path to the prompts. | The Pi's Bluetooth stays on (D-553 covers the layout boards, not the Pi). |

- **Ron's advice.** (a).
- **Already answered.** The rest of Q-162: PQ-105 (a) radios off on every layout board, PQ-106 (b) flash the CSB1 KITT configuration later, PQ-107 (a) no screen-sharing server, and "don't let the Pi become a server" (D-553); PQ-113: the Pi joins the office network by Wi-Fi as a client only, no SSH, all incoming blocked (D-544). PQ-118 deferred at 07:13 UTC 2026-12-22 (00:13 Vancouver, UTC-7) (D-544 (4)).
- **Explained in.** KITT LINK as the tool; Communications.

##### Q-196 (PQ-502). Who watches the train on the full layout

- **Question.** On the full layout, who watches the train during a supervised delivery run, and where do they stand relative to KITT LINK's keyboard? (P5-501)
- **Severity.** SAFETY.
- **Why it matters.** Every run is a supervised live test (D-518). The route passes through several rooms, so the person typing ON and GO is not expected to see the train. The repository's CLAUDE.md requires two people and e-stop access on the full layout but names no roles. Source: system-review.md:3979.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Operator and escort | The operator types the prompts at KITT LINK; an escort walks with the train within reach of the route e-stops. | Meets the two-person rule with clear roles; works with any screen position; the escort's stop is hardwired. | Two people every run; the escort cannot answer prompts. | Route e-stop spacing must suit a walking escort (L5). |
| (b) One person walking with the train | Prompts answered at the start, then the person follows. | One person. | Against the two-person rule; prompts during the run cannot be answered. | Needs the live-test rule changed. |
| (c) Operator with wired route cameras, plus the second person | Wired USB cameras on the Pi, view on a KITT LINK tab. | The operator sees more of the route. | USB reaches at most about 30 m from the Pi (PA-16), against about 78 m of main on revision 2 (about 255 ft, study 6.3b; D-554), so cameras can cover only part of the route; video shares the board links' USB bandwidth (PA-15); cameras extend the Pi ground domain (PA-16); a camera is not a stop. | More USB devices; camera link unaudited (L-99). |

- **Ron's advice.** (a).
- **Already answered.** None.
- **Blocks.** Full-layout run procedure; D-534 commissioning report.
- **Explained in.** KITT LINK as the tool; Fail-safes and safety.

##### Q-197 (PQ-501, PQ-503, PQ-504). E-stop indication, work before the first live run, Cirkitt tab gate

- **Question.** Should KITT LINK show e-stop states (indication only); which KITT LINK work must be on main before the test oval's first live run; and may the Cirkitt tab's developer-mode gate be built ahead of PR #127?
- **Severity.** MAJOR.
- **Source.** system-review.md:3951, :4002, :4025.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| PQ-501 (a) Stations plus master and track power stop | Each Rev H reports its J6 e-stop input over J5; the master stop and the track power stop each get a second contact block, electrically apart from the stop contacts, each wired as one NC contact into its own hut 0 Mega input, so a pressed stop or a broken wire reads PRESSED; KITT LINK shows the states; the Pi only refuses a start while a stop reads pressed or unknown. | Operator sees which stop is pressed before reset. | Two contact blocks and two inputs; link-spec work on every Rev H. | No change to any stop circuit; never a stop path through the Pi (D-509). |
| PQ-501 (b) Stations only | As (a) for the stations. | No new contacts. | The two stops that drop track power are not shown. | Hut 0 unchanged. |
| PQ-501 (c) Master and track power stop only | As (a) for those two. | Two inputs, no Rev H firmware. | Station stops not shown. | Rev H unchanged. |
| PQ-501 (d) None | Each stop has its own lamp; operator walks the layout before a reset. | Nothing on screen to mistake for a stop. | No help after a stop. | Written procedure only. |
| PQ-503 (a) Nine fixes plus link registry, latch display and core Alarms tab | The nine Phase 2 safety fixes (S39, S46 to S50, S54 to S56) plus the views the first run depends on. | Operator sees every link and latch the first run uses. | Several PRs first. | First live run waits for them. |
| PQ-503 (b) (a) plus snapshot and commissioning register | Two more views first. | Whole operator day supported. | More work first. | First run later. |
| PQ-503 (c) Nine fixes only | The rest after the first run. | Soonest. | No view of the CAN gateway, booster state or latches. | More reliance on the written procedure. |
| PQ-504 (a) C49 now from main, #127 later | Amend D-560's order. | D-217 met now; the #94 Test panel rework can start. | #127 needs one more conflict fix later. | Flag tests change. |
| PQ-504 (b) Keep D-560 | Refresh #127 onto main, then C49. | One order of work. | #127 is large and removes the Wiring tab; D-217 waits. | C49 and #94 wait. |
| PQ-504 (c) Close #127, C49 now | Keep the System and Wiring tabs. | Simplest. | Drops the owner-approved BMS System view (Q-058). | Reverses the Q-058 outcome. |

- **Ron's advice.** PQ-501 (a), PQ-503 (a), PQ-504 (a). (PQ-306 on the same card is in E.1.4.)
- **Already answered.** None.
- **Blocks.** KITT LINK work order; station link specs; C49.
- **Explained in.** KITT LINK as the tool; System overview and software.

#### E.1.7 Cirkitt checks

##### Q-192. Loose-side hard limits for the Cirkitt check settings (#250, S61)

- **Question.** Should a check setting looser than its recommended range be refused, or accepted and flagged?
- **Severity.** SAFETY.
- **Why it matters.** D-334 made the check thresholds settings with recommended ranges and hard limits. On the loose side several hard limits sit far past the range: short_margin can go to 1.0 (range 2.0 to 4.0), which removes the WARN band so a 5.6 A predicted short against a 5 A trip reads OK; led_vf_min_v can go to 5.0 V (range 1.5 to 2.0), and 3.2 V hides a 32 mA pin current against a 20 mA limit. Source: Q-192 card; `review/pr244-250-review-2026-12-22.md`.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Loose-side hard limits at the range ends | short_margin 2.0, psu_warn_share 0.9, resistor_derate 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, led_vf_min_v 2.0; looser refused, stricter accepted and flagged. | A less safe value is never one setting away. | Departs from D-334's words (refused, not flagged); several settings can then only be tightened. | Needs a #250 fix round. |
| (b) Bounded loose band, flagged, never switching a check off | short_margin 1.5, psu_warn_share 0.95, resistor_derate 0.75, DC drop 10 %, DCC drop 2.5 V; led_vf_min_v capped at 2.0. | Some flexibility kept. | A loose short_margin or psu_warn_share still removes the WARN band. | Needs a #250 fix round. |
| (c) As the PR is | Any value inside the hard limits accepted; loose values flagged. | D-334 as written. | A high led_vf_min_v hides a pin overcurrent FAIL outright. | Minor items as a small follow-up PR. |
| (d) Change the recommended ranges | The owner names which in a note. | Not given on the card. | Not given on the card. | Ranges re-reviewed. |

- **Ron's advice.** (a).
- **Status.** #250 was found ready at 0425bd6 in round 4 (20:39 UTC 2026-12-22, 13:39 Vancouver, UTC-7); it needs the owner's approval at that head, which also approves the recommended ranges (D-557), together with this answer. It merges after #244. The Q-192 card's note that #250 is not ready predates round 4 (card updated 19:33 UTC, 12:33 Vancouver; round 4 verdict 20:39 UTC, 13:39 Vancouver, UTC-7). #250 is stacked on #244 (ready at 08a9ec9), which is stacked on #242 (review/pr244-250-review-2026-12-22.md:9, :37, :117, :138).
- **Already answered.** None.
- **Explained in.** System overview and software (Cirkitt).

### E.2 Decision summary

One line per open item. "Blocks" is the card's own blocks field where the line covers a whole card; for a card part it is what that part holds up (Ron's reading). Severity: S = SAFETY, M = MAJOR, m = MINOR.

| Id | Topic | Sev. | Ron's advice | Blocks |
|---|---|---|---|---|
| Q-181 PAQ-1 | Track power stop latch | S | (a) latching relay, VBUS-open lead, no-retry firmware | Track power stop, master e-stop, booster script, first power-on |
| Q-164 PQ-104 | Booster restore after a trip | S | (b) at the booster, after a bench check; else (a) | Booster script; every turnout block on a booster district |
| Q-164 PQ-111 = Q-183 PAQ-2 | RailSync source, CSB1 pins | M | PAQ-2 (b) for the test oval; revisit at full size | Command station hardware; route c; detectors; PQ-305 |
| Q-164 PQ-116 | Meaning of "district live" | S | (a) valid decoded packets | Node and detector firmware |
| Q-164 PQ-117 | Action on a dead district | S | (b) e-stop all, that output off | Interlock handler |
| Q-164 PQ-123 | District names | m | (a); settled in substance by D-567, to confirm | None |
| Q-194 PQ-401 | Wellness reversing section | S | (a) CS output B in MAIN_AUTO, bench-gated; (c) fallback | Full-layout district plan; reversing section |
| Q-194 PQ-403 | Proof PD-2 is live | S | (a) monitor node M-PD2 | Full-layout district plan |
| Q-194 PQ-404 | Master e-stop and node 12 V | S | (a) nodes stay powered, with JQ-2 (a) | E-stop design |
| Q-195 PQ-402 | Full-size boosters | M | (a) CSB1 boosters, P5-110 fix first | Full-layout boosters |
| Q-195 PQ-406 | 12 V node supply position | M | (a) central at the enclosure for phase 1 | Node supplies; receptacles |
| Q-195 PQ-407 | Test oval boards at phase 1 | m | (a) keep the oval as the bench | Test oval hardware |
| Q-129 (not yet) | GFCI grouping; fridge relay box | S | (b), with (c) if the leakage register calls for it | GFCI bar layout and leakage register; the outlet statement in #172 |
| Q-131 (not yet) | Pi supply: replace or reuse | S | Replace | Pi supply line of the D-401 order |
| Q-163 PQ-103 | How "lined" reaches the CSB1 | S | (A) no route c now; study (B) later | Automated runs through turnouts |
| Q-163 PQ-115 | Occupancy to EX-RAIL | S | (a) BD20s on turnout Megas, expiring latch | Test oval BD20 wiring |
| Q-178 part 6 | Which board reads each BD20 | M | Nearest turnout controller | Track features; BD20 wiring |
| Q-166 PQ-120 | Signal heads at district edges | M | (b) gaps placed; else (a) | Signal head placement |
| Q-195 PQ-408 | Block lights 2 to 4 at full size | M | (a) DCC accessory commands | Block lights |
| Q-187 JQ-1 to JQ-3 | Node supply, servo, brown-out | S | JQ-1 (b) (or (a) under 48 W), JQ-2 (a), JQ-3 (a) | Node supply order; node drawing |
| Q-165 PQ-108, PQ-121, KQ-1 | IR drive, lamp rail, lamp driver | S | (a), (a), (a) | Node design and firmware; order list |
| Q-165 PQ-110 = Q-183 PAQ-3 = JQ-9 | Where oval readers connect | M | HSU on Serial1 to Serial3 | Node firmware; RFID order |
| Q-183 PAQ-4 = JQ-17; JQ-18 | Controller board; per turnout or pair | M, S | Mega per turnout (JQ-17 (a), JQ-18 (a)) | D-408 final; node count |
| Q-178 part 7 = JQ-6 | Frog relay rating | m | (a) G2R-1-E with switching rule (the card advised a heavier relay before J-38) | BOM line 8; frog wiring |
| Q-167 PQ-112 = JQ-10 (= Q-183 PAQ-3 (a), full-size part) | Full-size readers | M | (a) reader nodes on CAN | Full-layout reader placement |
| Q-189 JQ-11 to JQ-16 | Bench lot, reader fields, CAN link | M | (a) on all six | Node drawing; RFID order; CAN cable |
| Q-180 PAQ-7 | Rev H J5 and J3 same part | S | (a) if the order can change; else (c) | Rev H order; J5 leads |
| Q-193 PQ-301 | Unloading siding cut-out | S | (a) three contacts in series | Station designs #172, #173 |
| Q-193 PQ-303 | Can-fall protection | S | (a) catch and hardwired check | Station designs; L22 at stations |
| Q-193 PQ-304 | Wall lift pinch | S | (a) detect and release, no-trap hold | #173 lift design |
| Q-193 PQ-305 | Station holds to the CSB1 | S | (b) cut-outs plus (a) for beams | CSB1 input plan; first full-size runs |
| Q-197 PQ-306 | Unloading confirm at full size | M | (c) wired CONFIRM button if an input is free | Station link specs |
| Q-184 PAQ-6, PAQ-8 | Machine links; wellness cables | M | Enclosure first; links (a) then (c); wellness (a) | Machine links; enclosure; wellness cabling |
| Q-175 | Combined route and turnout count | S | Confirm revision 2; 12 turnouts if PQ-405 (b), otherwise 14 (Ron's reading of the card advice) | Route design; L1; turnout count |
| Q-169 | L1 chair zone and offices; wellness lap | S | Chairs count (study); C2 routed runs | Route; hatch use; L1 checks |
| Q-190 | Phase 1: 6 or 8 turnouts (held open, lean (b)) | M | (b) 8, two fixed and dead | Phase 1 track order and node count |
| Q-194 PQ-405 | Siding turnouts over desks | S | (b) delete the siding, unless (a) fits | Full-layout plan; L11 |
| Q-170 | Screen and enclosure positions | M | T1 and E1, subject to D-527 | Route and station design; Q-184; PQ-406 |
| Q-173 q10 | Hazardous materials survey | S | Survey before any drilling | Any anchor; hanger design |
| Q-162 PQ-118 | Wired keyboard, Bluetooth off | S | (a) | Pi setup; lap prompts |
| Q-196 PQ-502 | Operator and train escort | S | (a) | Run procedure; D-534 report |
| Q-197 PQ-501, PQ-503, PQ-504 | E-stop display; work before first run; C49 order | M | (a), (a), (a) | KITT LINK work order; C49 |
| Q-192 | Cirkitt loose-side hard limits | S | (a) | #250 merge |

Counts: 43 lines covering 26 cards (including Q-129 and Q-131, answered "not yet"); 26 lines include a SAFETY part.

### E.3 Items deferred to after Phase 5 or to other tasks

These are recorded and not forgotten. They are not asked in this report because the owner placed them later, or because they wait on another task.

1. **Huts and the shopping list (D-246).** The huts are acquired only after all of Ron's phases are complete; Ron then produces an updated shopping list with a confidence level for each item.
2. **Hut, machine and station links (Q-044, PQ-114; D-547).** CAN or RS-485 for the huts, and the links for machines and BOS stations. Deferred to after Phase 5; Ron re-asks with the node power and communication proposal. Q-184 option (c) and PQ-112 in this report feed it.
3. **Node supply rule (Q-132).** Whether D-403 and D-408 (one shared 12 V accessory supply for the turnout nodes) amend D-242 (every Arduino on its own supply), and whether hut 0 has its own supply. Deferred by the owner to after Phase 5, with a review of the track layout wiring diagrams; JQ-1 and PQ-406 in this report feed it.
4. **Certified plug-in products only (Q-130).** Deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7); it waits for Ron after Phase 5 with the supply register. GFCI is required for the full layout (D-451). Q-129 (GFCI grouping) and Q-131 (Pi supply), answered "not yet", are shown as open in E.1.1.
5. **Wall hatches (D-502, R-wall-hatch; Q-155, Q-156).** How the wellness room hatches are commanded, how they act on an obstruction and on power loss, proof of open and closed, and a test oval stand-in. A Claude research task; Q-155 and Q-156 are re-asked with its result. PAQ-8 (cables through the hatch frames) depends on it.
6. **Commissioning report for the full layout (D-534).** Installation and testing of everything on the full layout; written later, full layout only. PQ-301's key procedure and PQ-502's roles go into it.
7. **O&M manual (D-564).** Parts of this report's software sections are written to be lifted into the train's O&M manual. Ron's reading, to confirm: one manual covering the test layout and the full-size layout.
8. **Glacier Station release links (D-535).** The unloader may run without its magnetic release links for testing; the design documents include them and they are installed before full-layout commissioning.
9. **Wall backing and receptacles (D-542).** Not in the fit-out for now; if the walls close first, hatches and any wall-mounted screen need surface frames or opened boards, and receptacles need surface conduit.
10. **Thermal expansion of soldered track (D-541 (5)).** The owner asked for an evaluation of whether the block gaps take the movement (about 1.5 mm across a 6 m block at 15 degrees C, handbook value). Not done in item J; handed to the Cirkitt track work (gap G14).
11. **KITT LINK Wiring tab (Q-058, PR #127).** D-516 (02:57 UTC 2026-12-22, 19:57 Vancouver 2026-12-21, UTC-7) ended core-user votes; #127 is authorised by the owner's yes (V-001) and waits on Ron's review and the owner's approval at its head (D-516). The dashboard card still shows "needs-vote" and the vote issue #151 is still open; both are out of date. The order of #127 and C49 is PQ-504 (E.1.6).
12. **Power ban (Q-010, D-215, D-451).** Power returns only when the USB isolators are bought and fitted in line, each supply's 0 V is confirmed floating and the H6 checks are recorded (D-451, Ron's reading to confirm). Every option above that needs power waits for this.
13. **PR #97.** Kept open until after Phase 5 (D-537 (5)).
14. **Cirkitt track and wiring features.** Planned in Phases 3 and 4 and built after Phase 5 (D-341); the Q-178 parts 1 to 5 answers (D-541) feed them.
15. **Whether a GFCI has been fitted since the fault.** Hands-on task H-GFCI-check (Q-046 (b), D-319 (b)).
16. **JQ-7 meter checks and the Electrofrog modification on the laid turnouts.** Decided by D-567 (JQ-7 (a)); the hands-on work needs its own task and stays under the power ban (D-567, D-215).
