## E. Open questions register (D-533) and decisions needed

This section lists everything the stakeholders are asked to settle. It is the working list for the review meeting and for the owner's answers that go into the final draft of this report (D-550). Draft 2 stayed with the owner and was not shared with the stakeholders (D-586).

**What is on the list.** Two kinds of item, as D-533 requires, and two more: the "Not yet" cards, so that this section and Section C treat the same cards the same way, and the scope question that D-580 leaves open:

1. Every question card on the owner's dashboard whose status is still open.
2. Every card part the owner answered with "Wait for stakeholder report", alone or with other picks. D-526 defines that answer: the item needs discussion first, it is not a decision, and Ron's work continues without it. D-533 adds that any part already answered is shown with the open part.
3. The two cards answered "Not yet" on 2026-12-21 whose question still stands: Q-129 (GFCI grouping) and Q-131 (Pi supply). "Not yet" records no decision. Section C presents Q-129 as an open power item (C.3.5), so both are shown here as open.
4. The D-580 scope question: whether the one-person rule also covers supervised delivery runs that are not tests (Q-196, E.1.6).

Cards and card parts answered after draft 2's stamp (D-574 to D-589) stay in E.1 in their place, marked answered with the decision id, the answer and any condition it leaves, and are listed after the table in E.2; they are not asked again (D-550).

**Source and date.** The dashboard export of 2026-12-22 (latest card change 20:35 UTC (13:35 Vancouver, UTC-7)), the owner's answer rows, `decisions.md` to D-624 (rows D-574 to D-612 read from the copy rev3/decisions-D574-D612.md; rows D-613 to D-624 from decisions.md at 7759a92, for draft 3.1), `questions.md`, `system-review.md` and handoff/ron.md on the coordination branch. Draft 2 was stamped at 22:09 UTC 2026-12-22 (15:09 Vancouver, UTC-7), at D-575 (its states: handoff/ron.md:105 to :110 and :126 to :129); this draft works in every row to D-612, recorded at 01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7), and draft 3.1 the rows D-613 to D-624, to 02:41 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7). The owner's answers since draft 2's stamp are rows D-574 to D-589 (E.2 lists them); D-568 (Q-190), recorded after the export and before the stamp, was already in draft 2. The only card still open on the dashboard is SAFETY Q-187, for JQ-1 and JQ-3 (questions.md:30). Q-190 was answered "Wait for stakeholder report" and its card is closed (D-568); Q-188 (D-567) and Q-191 (D-566) are answered. Since D-598 Bassam II keeps the question cards and answers on the dashboard; Ron records each decision in `decisions.md` and `questions.md` (D-598, scope confirmed by the owner).

**Standing conditions.** Nothing on the layout is powered (D-215, amended by D-451): no option below may be tried on hardware until the power ban is lifted and the owner or the person at the hardware gives a yes in that session. Physical possibility comes first (D-527): an option marked UNVERIFIED has a physical connection that is not yet confirmed from a datasheet or the part itself. Every proposal is also checked for room to grow on the full-size layout beyond the 14-turnout build-out (D-569): spare outputs and inputs, bus length and node count headroom, supply margin, enclosure space, routes that can be extended at the far end, and options that do not lock in a ceiling. Every entry with advice has an "Expansion (D-569)" line; where growth changes nothing it reads "no effect; the advice stands", with the reason only where the entry does not already give it. Where the full option table is in Section B, C or D, the line summarises that section's expansion paragraph. Safety rules and D-527 still come first (D-569).

**Site measurements.** joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting; they go into the Phase 5 evaluation and this report then (D-600). A point that depends on them (site material, headroom, hatch and station positions, the rail height check, cable runs at full size) is marked "Waits on joe-braun-FLOW's site measurements (D-600)" in a **Site** line of its entry. A.5.6 lists what the site material must settle and what it cannot.

**Confirmed by the owner (D-629, Q-203, 03:12 UTC 2026-12-23 (20:12 Vancouver 2026-12-22, UTC-7)).** These three readings of Ron's were confirmed by the owner's row; they are listed here once and not repeated in the entries: They are listed here once and not repeated in the entries:

1. One O&M manual covering both the test layout and the full-size layout, with shared chapters and layout-specific sections, separate from the D-534 commissioning report (D-564 (4), Ron's reading; the software parts of Section B are written for it, E.3 item 7).
2. Ron's readings of D-564 (how the software overview is structured, and that its software parts are written to be lifted into the O&M manual) and of D-569 (every proposal, recommendation and piece of advice checked for growth beyond the 14-turnout build-out, D-501). Both were given in Ron XVIII's session and are to be confirmed with a dashboard row (D-564 and D-569, proof columns). Every "Expansion (D-569)" line, every "Condition added under D-569" and every "Advice revised under D-569" in this report rests on the D-569 reading.
3. Ron's reading of D-616 (Q-198, SAFETY, the Glacier Station unloader bench test): the owner's condition, 'yes but not connected to the pi', is option (b): a separate bench supply, nothing connected to the Pi, the CSB1 or the layout, no train and no track power (D-481). The reading also lists the standing rules that apply: the D-540 passive safe state (plates open by spring or weight with 24 V removed) shown before the motor run; pinch limited by the software time limit for testing only (D-535); a person at the STOP button; and each power-on with the yes of the owner or riley316 at the bench (D-215). The A4988 and the bench supply are UNVERIFIED parts, their ratings checked from datasheets before power-on (D-527). The force reading from riley316's procedure goes to D-482 (R-unloader-pinch).

**How to read an entry.**

- **Id.** The dashboard card (Q-nnn) and the part within it. Part ids come from `system-review.md`: PQ-1nn (communications, Phase 5 step 2), PQ-3nn (beer chain, step 3), PQ-4nn (full-size layout, step 4), PQ-5nn (KITT LINK, step 5), PAQ-n (physical connections audit), JQ-n (turnout nodes, item J), KQ-1 (lamp driver, item K). Where two cards ask the same thing, the entry says so ("A = B") and one answer settles both.
- **Severity.** SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence. Figure E1 also shows items settled or answered in substance, for context, with a dashed grey outline and no fill; they are not a severity.
- **Options.** Each option with how it works, its pros and cons, and its effect on the rest of the design. Where Section B, C or D already gives the full option table for the same question, the entry names the options and points to that table instead of repeating it; the advice, the blocks and the answered parts stay here. Option text follows the card; where the card is short, the detail comes from the finding named (P5-, PA-, J-, L-, P- ids) in `system-review.md`, cited by line.
- **Ron's advice.** Ron's recommendation and the reason given on the card. It is advice, not a decision.
- **Expansion (D-569).** The effect of the options and of Ron's advice on growth beyond the 14-turnout build-out, with the reason, and whether growth changes the advice. Where it does, the line gives the expansion-friendly option and its cost where a source gives one.
- **Already answered.** Parts of the same card the owner has decided, with the decision id. An entry or part answered after draft 2 is marked "(answered, D-nnn)" in its heading; its options stay for the record, and the answer and the conditions it leaves are stated in an **Answered** line.
- **Site.** The points that wait on joe-braun-FLOW's site measurements (D-600).
- **Explained in.** The report section that gives the background, named by subject. The subjects map to the sections of this report as follows (confirmed at assembly):

| Subject | Section |
|---|---|
| Basis of design | A.3 |
| System overview and software | A.4 and B |
| The beer chain | A.2 |
| The full-size layout | A.5 |
| Turnout nodes | A.4.3 (component register, Appendix 1) and the introduction to E.1.3 |
| KITT LINK as the tool | B.4 and B.9 |
| Cirkitt checks | B.5 (B.5.5 for Q-192) |
| Power and protection | C.2 and C.3 |
| The 2026-12-15 incident and mitigations | C.1 |
| Fail-safes and safety | C.4 |
| Communications | D.1 and D.2 |
| Physical connections audit | D.3 |

**Figure paths.** Existing figures cited as `review/...` are on the repository's coordination branch, under that path. Each is also copied unchanged into `fig/cited/` beside the report; the List of figures gives its verdict (CURRENT or OUT OF DATE).

**Terms.** Abbreviations and terms (CSB1, DCC, EX-RAIL, RailSync, district, PROG, MAIN_AUTO, the 8874 shield, PD-1 to PD-5, BD20, turnout node, frog, keep-alive, Rev H, BOS-1, KITT LINK, Cirkitt, CAN, HSU, GFCI, H6, the layout rules L1 to L22 and the others) are defined once, in the glossary at the end of this report. A.3.3 lists all the layout rules.

Figure E1 (fig/E1-decisions-map.svg) groups the open items by subsystem, colours them by severity, and draws an arrow where one decision should come before another. It shows the main dependencies only; each entry's Effect column gives the rest. The figure is drawn at draft 2's stamp (D-575): the items answered since (D-574 to D-589, listed after the table in E.2) are still drawn as open (OUT OF DATE in part).

![Figure E1. Open decisions grouped by subsystem](fig/E1-decisions-map.svg)

*Figure E1. Open decisions for the stakeholders, grouped by subsystem, with 24 numbered dependency arrows (main dependencies only). Settled items are shown with a dashed outline for context. Schematic, not to scale.*

### E.1 Register of open questions

The register is grouped by subsystem in the same order as Figure E1. Within each group, the safety items come first.

#### E.1.1 Track power, stops and districts

##### Q-181 (PAQ-1). How the track power stop latches off

- **Question.** As drawn, cutting a CSB1's DC input does not keep track power off when the stop is released; how should the stop latch? (PA-1)
- **Severity.** SAFETY.
- **Why it matters.** Four routes bring track power back with nobody pressing anything: the command station's ESP32 keeps running from the Pi's USB through the isolator; the DRV8874 motor driver resumes by itself and retries every 2 ms on over-current; DCC-EX 5.6.6 re-energises the track 40 ms after an overload, before any EX-RAIL handler runs; and the booster re-powers when RailSync returns. Plugging the barrel jack back in, or releasing a stop that cuts only that lead, can restart trains at their last speeds. D-441 says power returns only on a person's command, with every train stopped first. Source: Q-181 card; system-review.md:1800.
- **Options.** Set out in full in C.3.1, with how each works, its pros and cons and its effect on the rest of the design: (a) Relay stop, VBUS-open USB lead, KITT firmware build; (b) Relay stop and VBUS-open lead, stock firmware; (c) Cut the rail feeds instead of the DC input.
- **Ron's advice.** (a). It is the only option that meets D-441 as written.
- **Expansion (D-569).** Advice unchanged. The master relay needs one DC contact per CSB1 J201 lead: two in phase 1, three at full build-out, and a fourth if growth adds a fourth CSB1 (C.3.1; system-review.md:3102). A relay or contactor with a spare DC pole keeps that growth open; the part is not chosen or priced. Option (c) would need a contact in every track output, two per CSB1.
- **A check the owner can make** (from the card, on the replacement boards, after the D-451 conditions): set a locomotive moving, pull the barrel jack, plug it back in with USB still connected, and watch whether it starts again by itself. If it does, PA-1 is confirmed on the real hardware.
- **Already answered.** None. Deferred to this report at 06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7) (D-533).
- **Blocks.** Track power stop, master e-stop design (D-509), booster script, first power-on.
- **Explained in.** Power and protection; Physical connections audit; The 2026-12-15 incident and mitigations. Figure: `review/physical-audit/power-tree.svg` (OUT OF DATE in part, see List of figures).

##### Q-164 (PQ-104). How a tripped booster district is restored (answered, D-589)

- **Question.** After a booster district (A1 or A2) trips, how is it restored so that power returns only on a person's command (D-441)? (P5-110)
- **Severity.** SAFETY.
- **Why it matters.** A booster trip is not reported to the command station or the Pi. The booster sees only RailSync, so it cannot tell a person's restore at the command station from a RailSync pair that breaks and reconnects, or from a retry on the feeding output. Whether ONRAILSYNCON exists in the firmware that will run is UNVERIFIED. An automatic restore when RailSync returns would conflict with D-441 and is not offered. Source: system-review.md:901.
- **Options.** Set out in full in C.3.7, with how each works, its pros and cons and its effect on the rest of the design: (a) Restore from the command station; (b) Restore at the booster.
- **Ron's advice.** (b) once a bench check shows the booster script can hold its outputs off until the local reset; otherwise (a).
- **Expansion (D-569).** Advice unchanged. Under (b) each booster added for growth brings its own reset button, which must be within reach; under (a) every booster restore also drops and restores the command station output that feeds RailSync, whatever the number of boosters (C.3.7). Every added booster district inherits P5-110 until this fix exists (system-review.md:3108, item 7).
- **Answered (D-589, 23:12 UTC 2026-12-22 (16:12 Vancouver, UTC-7)).** (b), as Ron advised: restore at the booster's own reset button, with the booster script holding its outputs off until then (D-441: a person's command). Ron's condition stands: a bench check must show that the booster holds its outputs off; otherwise (a).
- **Blocks.** Booster script; district detectors; test oval wiring drawing. Every turnout block on a booster district waits for this fix (J-7), see PQ-402.
- **Explained in.** Power and protection; Communications.

##### Q-164 (PQ-111) = Q-183 (PAQ-2). Where RailSync comes from, and the command station's spare pins

- **Question.** Where does the booster's RailSync signal come from, given that the 8874 shield, route c and direct district detector inputs cannot all be fitted to the command station? (P5-127, PA-25)
- **Severity.** MAJOR.
- **Why it matters.** D-412 requires a dedicated command station output for RailSync; D-440 uses both outputs for district B2 and the programming track. From B2's output, a short in B2 or on the RailSync pair drops all three districts. With an 8874 shield fitted, the CSB1 has no free GPIO, so route c (Q-163) and the CSB1-side district detectors lose their pins. Source: system-review.md:953 and :1811.
- **Options.** Set out in full in D.2.3 (with the pin budget of each option), with how each works, its pros and cons and its effect on the rest of the design: PQ-111 (a) = PAQ-2 (a): 8874 shield on the command station, track C as the RailSync feed (about $57.70 CAD, or none if already owned); PQ-111 (b) = PAQ-2 (b): RailSync from B2's terminal; PQ-111 (c): Q-128 option B.
- **Ron's advice.** On Q-183 (after the physical audit): PAQ-2 (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40). On Q-164 (before the audit): (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c). The Q-183 card states that its answer settles Q-164 PQ-111 too.
- **Expansion (D-569).** Advice unchanged. The 8874 shield uses every CSB1 header pin (PA-25), so nothing is left on the command station for later inputs except I2C; PAQ-2 (b) leaves about 5 pins after route c and three detectors (count UNVERIFIED, U-301). At full size command station output A is a RailSync feed only and B the reversing section (P5-401), so added districts come from boosters (PQ-402), and D-440's one presence detector per district needs one more CSB1-side input for each added district (D.2.3). Growth supports PAQ-2 (b) on the test oval; at full size the booster scheme and the detector inputs decide the command station pin plan.
- **Already answered.** None. Card status: Wait for stakeholder report on Q-164 (D-589) and on Q-183 (06:37 UTC 2026-12-22 (23:37 Vancouver 2026-12-21, UTC-7); D-539). Partial answers that bear on it (D-533): no route c is built now, and route c (B) is studied again once the CSB1 schematic and this RailSync choice settle whether GPIO 16/17 are free (PQ-103 (A)); block occupancy uses no CSB1 inputs (PQ-115 (a)) (D-587).
- **Blocks.** Command station hardware; the route c restudy (Q-163, D-587); district detectors; station hold inputs (PQ-305).
- **Explained in.** Physical connections audit; Communications. Figure: `review/physical-audit/csb1-pins.svg` (OUT OF DATE in part, see List of figures).

##### Q-164 (PQ-116). What "district live" means (answered, D-589)

- **Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (P5-108)
- **Severity.** SAFETY.
- **Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from DC-mode PWM, CSB1 retry pulses and a noisy tap, so an edge count can read a dead district as live. Source: system-review.md:992.
- **Options.** Set out in full in D.2.12, with how each works, its pros and cons and its effect on the rest of the design: (a) Live only on valid decoded packets; (b) Edges with a monostable.
- **Ron's advice.** (a). Only packet decoding rejects PWM and retry pulses.
- **Expansion (D-569).** Advice unchanged. Option (a) runs in each node's firmware, so it adds nothing per added node. Each added district needs one more CSB1-side detector and conditioning stage under D-440's one-detector-per-district rule, and one more CSB1 input (D.2.12).
- **Answered (D-589).** (a), as Ron advised: live only on valid decoded DCC packets.
- **Explained in.** Communications; Turnout nodes.

##### Q-164 (PQ-117). What the command station does when a district goes dead (answered, D-589)

- **Question.** What does the CSB1 do on a district-dead event? (P5-108 to P5-110)
- **Severity.** SAFETY.
- **Why it matters.** The interlock note's handler stops trains in and towards that district, but EX-RAIL has no map of which locomotive is in which district, and a district with power and no DCC stops its locomotives only when power is removed (P5-109). Source: system-review.md:999.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Stop trains in and towards that district only | As the interlock note has it. | Least disruption. | EX-RAIL cannot tell which locomotive is where, so the stop may miss a train. | Needs a loco-to-district map first. |
| (b) E-stop every locomotive and power off the dead district's output | EX-RAIL sends a broadcast e-stop and turns off that output. | Stops every locomotive DCC can reach and removes power from those it cannot. | Every train stops for one district's fault. | Restart is a person's command (D-441). |
| (c) Power off every output | All districts lose power. | Removes power from every locomotive. | Stops every train on every district for one district's fault. | Not stated in the record. |

- **Physical status (D-527).** All three options are EX-RAIL behaviour on the command station and need no new connection (this report's reading).
- **Ron's advice.** (b) until EX-RAIL can tell which locomotive is in which district; then review (a).
- **Expansion (D-569).** All three options are EX-RAIL behaviour with no connection per added district, so growth sets no ceiling. With more districts and trains, one district's fault stops more trains under (b) or (c); (a) is the option that scales, and the review of (a) once EX-RAIL can tell which locomotive is in which district stands (system-review.md:1005; this report's reading).
- **Answered (D-589).** (b), as Ron advised, until EX-RAIL knows which locomotive is in which district.
- **Explained in.** Communications; Fail-safes and safety.

##### Q-164 (PQ-123). District names (answered, D-589)

- **Question.** May the districts be renamed so they cannot be read as block names B1 and B2? (P5-144)
- **Severity.** MINOR.
- **Why it matters.** D-440 calls the programming track B1 and the command station's district B2; blocks B1 and B2 are the oval's west and east curves. A misread name could put a node's DCC tap on the programming output. Source: system-review.md:1043.
- **Options.** (a) Rename the districts in the documents, the wiring drawing and the D-440 record. (b) Keep the names (system-review.md:1043 to :1048):

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Rename the districts | New district names in the documents, the wiring drawing and the D-440 record. | A district name can no longer be read as block B1 or B2, so a node's DCC tap is not put on the programming output by a misread. | Documents, the wiring drawing and the D-440 record change. | Same change as D-567 (JQ-8 (a): for example CS-MAIN, CS-PROG). |
| (b) Keep the names | B1 and B2 stay as district names and as block names. | No document change. | A misread name can put a node's DCC tap on the programming output (P5-144). | None. |

- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands. The full-size plan already uses names that equal no block, district, wall, rule or site item in the record (PD-1 to PD-5 for districts; system-review.md:3031), and every district added later follows the same rule.
- **Answered (D-589).** (a), as Ron advised: the districts are renamed, which confirms D-567 (Q-188 JQ-8 (a), 20:17 UTC (13:17 Vancouver, UTC-7): for example CS-MAIN and CS-PROG, with the turnout blocks on the main district). D-567's rule on turnout blocks applies to the test oval; at full size it holds for at most one district (see PQ-402).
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
- **Expansion (D-569).** Under (a) both command station outputs are in use (A feeds RailSync, B feeds PD-2; system-review.md:3454), so a second reversing section added later needs a booster output (b) or a separate reverser board (c), one board per reversing section; headroom is not sized (UNVERIFIED; Ron's reading). Growth does not change Ron's advice (a), because (b) and (c), the only options that leave command station output B free, are UNVERIFIED and D-527 comes first (D-569 revision pass, handoff/ron.md:107, :110, :126). A second reversing section beyond D-554 would need (b) or (c) proven on the bench first (this report's reading).
- **Already answered.** None; D-554 (1) chose the reversing section itself. Card status: Wait for stakeholder report, every part of Q-194 (22:23 UTC 2026-12-22 (15:23 Vancouver, UTC-7); D-526, D-533, D-577). Work continues without it; no full-size wiring, reversing hardware or turnout placement is fixed until this report is answered (D-577).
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
- **Expansion (D-569).** Every district needs one unbranched bus with its taps at the far end (system-review.md:3040, item 6). Under (a) each district added later that has no turnout node needs its own monitor node: one more CAN node (6 m off the CAN length allowance, see JQ-10) and about 5.2 W. (b) uses CSB1 header pins, of which none are free with the 8874 shield (PA-25), and they do not grow with the layout (D.3.6 item 4). Growth favours (a); the advice stands.
- **Already answered.** None. Wait for stakeholder report (D-577; see PQ-401).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the length of the PD-2 bus under (a) (about 24 m in all, doubled back, on the preliminary plan).
- **Explained in.** The full-size layout.

##### Q-194 (PQ-404). Whether the master e-stop also turns off the 12 V node supplies

- **Question.** When the master e-stop is pressed, do the turnout and monitor node supplies go off as well as track and station power? (item J G13; D-509)
- **Severity.** SAFETY.
- **Why it matters.** D-509 drops track and station power but does not say whether nodes, and so servos, lose power. Source: system-review.md:3495.
- **Options.** Set out in full in C.3.6, with how each works, its pros and cons and its effect on the rest of the design: (a) Nodes stay powered; (b) Nodes off too.
- **Ron's advice.** (a), with servo power only during moves (JQ-2 (a), decided by D-579).
- **Physical status (D-527).** Both possible; (b) needs master contacts rated for the supplies (system-review.md:3508).
- **Expansion (D-569).** Advice unchanged. Under (b) the master needs one more contact for every node supply added for growth (4 to 9 supplies before growth); under (a) growth adds nothing to the master (C.3.6). Growth adds to the case for (a).
- **Already answered.** None. Wait for stakeholder report (D-577; see PQ-401). JQ-2 (a), on which the advice rests, is decided (D-579).
- **Explained in.** Fail-safes and safety; Turnout nodes.

##### Q-129. Which loads go on the layout GFCI bar, and where the fridge compressor relay box plugs in (not yet answered)

- **Question.** Which loads go on the layout GFCI bar, and where does the fridge compressor relay box plug in? (P5-11, P5-21; Phase 5 power and protection PQ-3)
- **Severity.** SAFETY, MAJOR.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. GFCI is required for the full layout (D-451). Section C.3.5 sets the item out in full.
- **Why it matters.** A Class A GFCI trips at 4 to 6 mA, and a trip drops everything on that device at once, the Pi included. The candidate loads are the CSB1 supplies, the 12 V node supplies, the Mega and accessory supplies, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). The relay box is unnamed and its refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11). Source: Q-129 card; Section C.3.5.
- **Options.** Set out in full in C.3.5, with how each works, its pros and cons and its effect on the rest of the design: (a) Everything on one GFCI bar, compressor included; (b) Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies; (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one; (d) The compressor on an ordinary outlet.
- **Ron's advice.** (b), with (c) if the leakage register calls for it.
- **Physical status (D-527).** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).
- **Expansion (D-569).** Each supply added at full size adds leakage to its GFCI; the leakage register sets when a further GFCI bar is needed (not yet sized, UNVERIFIED). At full build-out the GST supplies alone may reach about 2.6 to 3.4 mA (P5-415, UNVERIFIED). PQ-406 (a) would put the node supplies on the enclosure GFCI. The advice stands: (a) reaches one device's limit first, and (c) is the option that scales, since D-522 L7 leaves the number of devices open; the register is kept up to date as loads are added (C.3.5).
- **Blocks.** GFCI bar layout and leakage register; the outlet statement in #172.
- **Explained in.** Power and protection.

##### Q-131. The Pi supply: replace or reuse (not yet answered)

- **Question.** Replace the old Pi supply with the official 27 W supply (about $18.68 CAD) regardless of H6, or reuse it if it passes H6 (D-401)? (P5-12; Phase 5 power and protection PQ-4)
- **Severity.** SAFETY.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. Ron's explanation is written on the card.
- **Options (card).** (a) Replace the old supply with the official 27 W supply. (b) Reuse the old supply if it passes H6. Each is set out with how it works, its pros and cons and its effect on the rest of the design in C.3.10.
- **Physical status (D-527).** The official 27 W supply has a two-pin plug (PA-56; C.1.3). No other physical check is stated for this entry.
- **Ron's advice.** Replace: H6 cannot test the supply's internal isolation.
- **Expansion (D-569).** No effect; the advice stands (one Pi supply whatever the layout's size, C.3.10).
- **Blocks.** The Pi supply line of the D-401 order.
- **Explained in.** Power and protection; The 2026-12-15 incident and mitigations.

##### Q-195 (PQ-402). The booster scheme at full size

- **Question.** Where does the full layout's extra track current come from: more CSB1 boards as boosters, 8874 shields on CSB1 boards, or a commercial booster above 5 A? (P5-406, P5-407)
- **Severity.** MAJOR.
- **Why it matters.** A CSB1 can run as a booster with stock firmware; the 8874 is not a booster. Every turnout ends up on a booster output, so the booster trip fix (P5-110, PQ-104) gates every turnout block. Source: system-review.md:3463.
- **Options.** Set out in full in C.3.4, with how each works, its pros and cons and its effect on the rest of the design: (a) CSB1 boosters, one per two districts; (b) 8874 shields on booster CSB1 boards; (c) A commercial booster above 5 A with an electronic breaker per district.
- **Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered.
- **Physical status (D-527).** (a) possible with a stated change; (b) UNVERIFIED; (c) not possible with 4-turn BD20 sensitivity.
- **Expansion (D-569).** Under (a) each further pair of districts adds one CSB1, its supply and one master relay contact; under (b) each board serves four districts with more supplies. Output headroom: the first-pass plan uses all four outputs of two boards in phase 1 and all six of three boards at full build-out, so no output is spare at build-out; D-501 growth needs a fourth CSB1 or an 8874 shield, and the step 4 plan recommends adding a booster for D-501 growth (system-review.md:3102, :3356). Current headroom for more trains is not estimated: loco draw for D-501 growth on the 255 ft route is not known, and a district with several sound locos and lit cars may exceed 2.25 A (system-review.md:3103, UNVERIFIED). Costs under (a): about $173 to $190 CAD per added CSB1 before tax, duty and shipping ($346.22 to $380.85 CAD for two, D-384; the currency of the lower quote is not confirmed), or about $164.00 to $173.11 CAD each from another source (system-review.md:3548, the figure used under PQ-407), plus one floating supply (not chosen, not priced) and one master relay contact; each added booster adds about 4.8 mA to the RailSync output (system-review.md:3106, item 5). Under (b) about $57.70 CAD per shield (Q-164 card) plus one supply, fit UNVERIFIED. (c) fails the 4-turn BD20 rule. Each added booster district inherits P5-110 until the booster latch is fixed (C.3.4). Growth does not change the option advised, because (a) is the only growth path whose D-527 status is possible with stated changes. Condition added under D-569: size the enclosure space, the master relay poles and the supply positions for at least one CSB1 more than the three of the build-out, so that a fourth board for D-501 growth needs no redesign; that allowance is not priced, because the enclosure is not designed and the relay part is not chosen (C.3.1, C.3.4). Effect of PQ-407 (b) (D-582): the oval's two CSB1 boards move to phase 1 once the oval's tests pass and no new CSB1 is bought for phase 1 by that answer, so no spare CSB1 is left on a bench for growth; any bench test needed after the move needs a bench board then (D-582), and the boards for the rest of the build-out and for growth are bought new under (a) (this report's reading).
- **Already answered.** None. Wait for stakeholder report (22:36 UTC 2026-12-22 (15:36 Vancouver, UTC-7); D-526, D-533, D-582). Same card: PQ-407 answered (b) (D-582), below.
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-406). Where the full-size 12 V node supplies sit

- **Question.** Are the node supplies grouped in the control enclosure with zone runs, or placed at receptacles near the node groups? (P5-409)
- **Severity.** MAJOR.
- **Why it matters.** The position decides receptacles, GFCI points and run lengths. D-542 keeps receptacle changes out of the fit-out for now. Source: system-review.md:3526.
- **Options.** Set out in full in C.3.3, with how each works, its pros and cons and its effect on the rest of the design: (a) Central at the enclosure; (b) At K receptacles near node groups.
- **Ron's advice.** (a) for phase 1; revisit (b) for PD-4 and PD-5 once receptacles can change.
- **Physical status (D-527).** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542) (system-review.md:3539).
- **Expansion (D-569).** (a) needs enclosure space and GFCI capacity for each added supply; (b) needs a receptacle near each new node group; neither is sized (UNVERIFIED). Supply headroom: (a) uses 4 GST60A12 in phase 1 (5 with hut fans) and 7 at full build-out (8 to 9 with hut fans), each zone run taking at most two worst-case nodes on 14 AWG (system-review.md:3533, :3043; P5-409). Under (a) every supply added for growth goes in the enclosure, which at full build-out already holds three CSB1 and their supplies, the GFCI devices and possibly a UPS, with heat, ventilation and front access open (system-review.md:3236). Under (b) far-end growth (PD-4, PD-5 and beyond) can be supplied locally, but only after receptacle changes, which D-542 keeps out of the fit-out for now (C.3.3). Growth does not change the options advised ((a) for phase 1, (b) revisited for PD-4 and PD-5). Conditions added under D-569: the enclosure design leaves space, a heat allowance and GFCI leakage margin (Q-129) for more node supplies than the 7 to 9 of the build-out; and, when receptacle changes are next possible (Q-172, D-542), the Phase II receptacles that the layout study names (FS:746, :756-757) are included, so that growth beyond PD-4 and PD-5 can use (b) with short runs (C.3.3). Not priced: the GST60A12 price was not read on a seller page (system-review.md:2593) and the enclosure is not designed.
- **Already answered.** None. Wait for stakeholder report (D-582). The grouping rule itself is JQ-1 (Q-187, open) and Q-132 (deferred, E.3).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the enclosure position and the zone run lengths. The receptacles come from the panel schedule and the electrician, not from the site material (A.5.6).
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-407). The test oval's boards when phase 1 is built (answered, D-582)

- **Question.** When phase 1 is built, does the test oval stay as the bench with new boards bought for phase 1, or do the oval's boards move?
- **Severity.** MINOR.
- **Source.** system-review.md:3541.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Keep the oval as the bench; buy new for phase 1 | Order 2 CSB1 and 6 or 8 turnout nodes new. | Firmware changes and bench gates tried on the oval first; spares on hand. | Cost: CSB1 about $164.00 to $173.11 CAD each; nodes about $237.64 CAD each (D-408 figure). | Bill of quantities as listed. |
| (b) Move the oval's boards after its tests pass | Both CSB1 and the 4 node Megas move. | Lower cost; proven boards. | No bench while phase 1 runs; 4 nodes cover 4 of 6 or 8 turnouts. | Bill of quantities less 2 CSB1 and 4 nodes. |

- **Ron's advice.** (a) for the CSB1 boards, so a bench stays available; reuse the oval's nodes as phase 1 spares later.
- **Physical status (D-527).** Both possible; the oval's boards are the same parts (system-review.md:3554).
- **Expansion (D-569).** Growth supported Ron's advice (a). Under (a) the oval stays as the bench where firmware changes and bench gates (P5-402, P5-110, D-395) are tried first (system-review.md:3548), which every later phase and every district or node added beyond D-554 also needs, and the oval's 4 nodes become spares. Under (b) there is no bench while phase 1 runs and fewer spare boards are left for growth (D-582); the effect on the boosters is under PQ-402. Cost of (a) over (b): as in the table above.
- **Answered (D-582, 22:36 UTC 2026-12-22 (15:36 Vancouver, UTC-7)).** (b), move the test oval's boards to phase 1 after the oval's tests pass, against Ron's advice (a). Ron's notes: once the boards move the oval stops being the bench, so the firmware gates and later bench tests (for example the D-216 watchdog test and the booster trip fix P5-110) are done before the move or need a bench board then; no new CSB1 boards are bought for phase 1 by this answer.
- **Explained in.** The full-size layout.

#### E.1.2 Interlocking, occupancy and signals

##### Q-163 (PQ-103). How "lined" reaches the command station (route c) (answered, D-587)

- **Question.** Route c has been desk-checked; which way does the "lined" permission for a turnout reach the CSB1? (P5-104)
- **Severity.** SAFETY.
- **Why it matters.** EX-RAIL on the CSB1 may run a train over a turnout only while a "lined" latch says the points are proven. In the first build the Pi sets it (D-249) and the latch must expire on its own (D-400). Route c, a direct path from the turnout bus to the CSB1, was checked against the DCC-EX 5.6.6 source and the EX-CSB1 board files (RevB): it is not a product that can be bought, so it means a KITT-built listener board. The only spare serial port is GPIO 16/17 at the header pins D11 and A5, at 3.3 V logic, not 5 V tolerant; with the 8874 shield fitted those pins drive track D, so the adapter cannot connect (confirmed). A latch never expires on its own in DCC-EX, so a dead adapter fails unsafe exactly like a dead Pi. Source: Q-163 card; `review/route-c-check-2026-12-22.md`; system-review.md:894.
- **Options.** Set out in full in D.2.2, with how each works, its pros and cons and its effect on the rest of the design: A. No route c; B. KITT-built adapter on Serial2; C. KITT-built adapter over the CSB1's Wi-Fi; D. Nodes speak LCC or CBUS to a third-party adapter. For (B), the CSB1 revision and its +3V3 current are also UNVERIFIED.
- **Ron's advice.** (A) now, with (B) studied again once the CSB1 schematic shows whether GPIO 16/17 reach a header on the revision in hand and the RailSync choice (PQ-111, Q-183) is made. (B) is not yet shown to be physically possible (D-527) and collides with the shield; (C) puts a radio on a safety signal; every option still needs the latch expiry.
- **Linked: Q-183 PAQ-2.** The Q-183 card states that its answers also settle the PQ-103 part. If PAQ-2 (a) (the 8874 shield) is chosen, option (B) has no physical path on this board; PAQ-2 (b) keeps GPIO 16/17 (IO16, IO17) free for (B) (system-review.md:1815 to :1816).
- **Expansion (D-569).** Advice unchanged. A uses no CSB1 header pins and no hardware per added turnout; each added turnout needs one more latch from the Pi's writer (D-249). B adds one listen-only device to the CAN chain (L-32), uses the CSB1's only spare UART (Serial2) and two of its header pins, and rules out the 8874 shield on the command station (D.2.2).
- **Answered (D-587, 23:06 UTC 2026-12-22 (16:06 Vancouver, UTC-7)).** (A), as Ron advised: no route c; the Pi sets "lined" (D-249 first build) with the D-400 expiry, and runs through turnouts stay supervised until a Pi-independent source exists. Route c (B) may be studied again once the CSB1 schematic of the board in hand and the RailSync choice (Q-183, PQ-111, open) settle whether GPIO 16/17 are free.
- **Blocks.** Automated runs through turnouts (supervised until a Pi-independent source exists, D-587).
- **Explained in.** Communications; Physical connections audit.

##### Q-163 (PQ-115). How block occupancy reaches EX-RAIL (answered, D-587)

- **Question.** How does block occupancy reach EX-RAIL, and where do the test oval's BD20 outputs land? (P5-107)
- **Severity.** SAFETY.
- **Why it matters.** No designed path takes occupancy to EX-RAIL; today it reaches EX-RAIL only through the Pi. With the shield fitted the CSB1 has no free GPIO. Source: system-review.md:984.
- **Options.** Set out in full in D.2.1, with how each works, its pros and cons and its effect on the rest of the design: (a) BD20s on the turnout Megas, expiring latch; (b) Also wired to CSB1 inputs; (c) BD20s on hut 0, no EX-RAIL path.
- **Ron's advice.** (a). It fails to "occupied" with the Pi offline and needs no CSB1 inputs.
- **Expansion (D-569).** Advice unchanged; growth adds weight to (a). Option (a) grows by node: detection goes from 10 BD20s in phase 1 to about 20 at full build-out (system-review.md:3042), each read by the nearest node on CAN, and each added node uses 6 m of the CAN length allowance (P5-410). Option (b) does not grow: each BD20 that EX-RAIL reads takes a CSB1 input from the same small pool as route c, the detectors and the station holds (U-301 UNVERIFIED). Option (c) has no full-size form (D.2.1).
- **Answered (D-587).** (a), as Ron advised: BD20 detectors on the turnout Megas, reported on CAN, with an expiring "block clear" latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs. No CSB1 inputs are used. Q-163 is fully answered.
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
- **Expansion (D-569).** Advice unchanged; growth supports it. With the nearest turnout controller each added block's BD20 is read in its own box and reported on CAN, on the two BD20 inputs already in the item J pin map (D32 and D33, counted in the 49 of 68 pins used, system-review.md:1565), so the spare pins are not drawn on; blocks with no turnout node are read by monitor or reader nodes on the same chain (D.2.1). With the hut 0 Mega every added BD20 needs a long lead back to one board, and the hut 0 path has no full-size form, because mega_feed's occupancy lines need a CAN replacement at full size (system-review.md:636).
- **Already answered.** Parts 1 to 5 of Q-178 (D-541): 22 in radius; Cirkitt may own track geometry (advice only); the geometry file beside each layout's map; Peco SL-E88 and SL-E89 as a pair; solder every joint with rail joiners, with thermal expansion to evaluate (owner's note: indoors, worst case about 15 degrees C either way). Part 6 deferred to this report at 06:43 UTC 2026-12-22 (23:43 Vancouver 2026-12-21, UTC-7). Partial answer (D-533): PQ-115 (a) (D-587) puts the BD20 detectors on the turnout Megas, reported on CAN, which is the nearest turnout controller advised here (this report's reading); this part stays open until it is answered.
- **Explained in.** Turnout nodes; Communications.

##### Q-166 (PQ-120). Signal heads at district edges (answered, D-581)

- **Question.** Must a signal head that leads into another district show red unless its node has proof that district is live? (P5-126)
- **Severity.** MAJOR.
- **Why it matters.** The heads are physical model signals beside the track, driven by the turnout node. Trains do not obey them; people read them. A node lowers its heads only when its own district is dead, so a head guarding the entrance to a dead district can show proceed. This answers the owner's question "real or physical" on the card. Source: Q-166 card; system-review.md:1021.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Second DCC-presence input | Each such node also taps the district ahead. | Head shows the true state of the way ahead. | One more opto input and lead per such node. | Changes the approved node design (D-395, D-412). |
| (b) Place district gaps so no head crosses a boundary | Gap positions chosen so every head guards track in its own district. | No new parts. | Constrains gap positions; may not be possible everywhere. | District plan (PQ-402). |
| (c) No change | EX-RAIL and the interlocking stop the trains. | Nothing to do. | A lamp can tell a person the way is clear when it is not; depends on CSB1-side detectors not yet designed. | None. |

- **Ron's advice.** (b) where the gaps allow it, otherwise (a).
- **Expansion (D-569).** Each district added beyond D-554 adds district edges. Under D-581 each new district boundary on the full layout is placed against its heads the same way (D-581's own D-569 note). (b) needs no parts but constrains every gap position and may not be possible everywhere; (a) adds one opto input and lead per node at a district edge, and the Mega node has 15 to 19 pins spare (Q-183 PAQ-4 below). Growth did not change the option advised, because both remain available as districts are added. Provision kept (this report's reading): the node design keeps a spare input for a second DCC-presence tap, so that (a) can be fitted if the new card that D-581 provides for chooses it; the provision keeps (a) possible and does not choose it. The part cost of the extra tap is not in the record.
- **Already answered.** PQ-109 (a): a hand throw from the Throttle at the Pi's own screen stays allowed, with the node's checks (D-548). PQ-119 (c): a clock on each node switches its street lamps, with no command (D-555; clock module per node UNVERIFIED). PQ-120 (b) at 22:31 UTC 2026-12-22 (15:31 Vancouver, UTC-7), as Ron advised: place the district gaps so no signal head leads across a district boundary (no new parts); where a layout cannot place a gap that way, the fallback (a) comes back as a new card rather than being assumed (D-581). Q-166 is fully answered.
- **Blocks.** Signal head placement.
- **Explained in.** Communications; Turnout nodes.

##### Q-195 (PQ-408). How block lights 2 to 4 get their data on the full layout

- **Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data, given that the Pi cannot send on CAN? (P5-420)
- **Severity.** MAJOR.
- **Why it matters.** The owner approved five lights per block on 2026-12-12. On the oval, lights 2 to 4 are driven from Pi data over hut 0's USB link. At full size the nodes are on a CAN chain where the gateway only listens (D-400 (2)). Source: system-review.md:3556.
- **Options.** Set out in full in D.2.9, with how each works, its pros and cons and its effect on the rest of the design: (a) DCC accessory commands; (b) Light controllers on USB, as hut 0; (c) The Pi transmits on CAN for lights only; (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK.
- **Ron's advice.** (a), because it needs no new link and keeps D-400 (2).
- **Physical status (D-527).** (a) possible with a stated change (EX-RAIL and node firmware; PCA9685 and pins on the node UNVERIFIED, U-423); (b) UNVERIFIED (I2C reach, USB reach); (c) possible physically, against D-400 (2); (d) possible (system-review.md:3571).
- **Expansion (D-569).** Under (a) each block added later adds accessory commands to the DCC signal of its district. The DCC bandwidth left after 20 blocks is not computed (UNVERIFIED). Under (b) each new block group far from the station hub needs its own light controller and more USB reach (Q-184). Under (c) the Pi gains a transmit path on the safety bus. Growth does not change Ron's advice (a); the accessory address plan should reserve addresses for added blocks (D.2.9).
- **Already answered.** None. Wait for stakeholder report (D-582).
- **Explained in.** The full-size layout; Communications.

#### E.1.3 Turnout nodes

The turnout node is the controller box at each turnout: it drives the servo that moves the points, reads the point contacts, IR beams and RFID readers, drives the signal lamps, switches the frog polarity, and reports on CAN. Item J (system-review.md:1884) is the full design check. Figure: `review/physical-audit/mega-node-pinmap.svg` (OUT OF DATE in part, see List of figures).

##### Q-187 (JQ-1, JQ-2, JQ-3). Node power: the supply, the servo and brown-out (JQ-2 answered, D-579; JQ-1 and JQ-3 open)

- **Question.** How is 12 V supplied to the four test oval nodes, how is the servo powered and held, and how is each Mega protected against brown-out? (J-2, J-5, J-10)
- **Severity.** SAFETY.
- **Source.** system-review.md:2393, :2404, :2413.

JQ-1, the 12 V supply. Four nodes worst case about 58.7 W (every servo stalled, every lamp lit, every reader field on); typical about 20 W. The ordered GST40A12 is 40 W and would sit in its overload hiccup band.

- **Options.** Set out in full in C.3.2 for JQ-1, with how each works, its pros and cons and its effect on the rest of the design: (a) One GST60A12-P1J for T1 to T4; (b) Two GST40A12-P1J, two nodes each; (c) One certified supply per node (D-242 as recorded).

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

- **Physical status (D-527).** JQ-1: see C.3.2. JQ-2 (a) switches the servo supply: the 2N7000 drawn cannot switch the servo and no servo regulator is chosen (PA-3; J-1, J-5; SA-19 in A.4.5); the 2N7000 drop and the servo stall current are on the parts check list in D.3.5 (U-31, U-29). JQ-3 (b) and (c) name no supervisor part. JQ-2 and JQ-3 are UNVERIFIED until those parts are chosen and checked.
- **Ron's advice.** JQ-1 (b) unless the bench-measured worst case is under about 48 W, then (a); all supply options fail safe and (b) keeps margin. JQ-2 (a): no live servo between moves and no standing stall. JQ-3 (a): the fuse closes the brown-out window with no new part.
- **Expansion (D-569).** Advice unchanged on all three. JQ-1 decides the test oval's T1 to T4; growth favours (b) or (c) over (a), which at about 98 % of rating leaves no margin for an added node (C.3.2); the full-size supplies are PQ-406. JQ-2 and JQ-3 are made per node and set no ceiling: JQ-2 (a) uses one more pin (D6 in the item J design, system-review.md:2406) and a series switch per node; item J's pin table counts the servo power gate (49 of 68 pins with the audit proposals, 50 with the gate, 53 with three optional reader resets; system-review.md:1963 to :1966; D.2.5), and the pin and its switching part stay UNVERIFIED until the node pin map is drawn (D-579, D-527); the Mega node has 15 to 19 pins spare (Q-183 PAQ-4 below), from which the two added node id straps also come (Q-189, D.2.5). JQ-3 (a) adds the bench fuse procedure for every added node and after any bootloader reflash, and (b) adds one supervisor part per node (no part named).
- **Already answered.** JQ-2 (a) at 22:28 UTC 2026-12-22 (15:28 Vancouver, UTC-7), as Ron advised: with node power off or between moves the spring holds the blades, with no standing servo stall. The firmware and node wiring must switch the servo supply per move: UNVERIFIED on the node as drawn, with a D-527 check of the switching part and its pin before the build (D-579). **Open (SAFETY):** JQ-1 (12 V supply) and JQ-3 (brown-out) were not picked, so Q-187 stays open on the dashboard for them (D-579; not chased, D-550).
- **Blocks.** Node supply order; node drawing. JQ-1 feeds Q-132 (deferred, E.3) and PQ-406.
- **Explained in.** Turnout nodes; Power and protection.

##### Q-165 (PQ-108, PQ-121, KQ-1). IR emitters, lamp rail and lamp driver (PQ-108 and PQ-121 answered, D-585; KQ-1 open)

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

- **Physical status (D-527).** PQ-121 (a) rests on the TBD62083APG datasheet (pinout, input pull-down), which is on the D.3.5 list (U-23). For KQ-1, the audit found that a MAX7219 or MAX7221 is not dark when its controller fails (PA-13, D.3). No physical verdict is stated for the PQ-108 drive parts: UNVERIFIED.
- **Ron's advice.** PQ-108 (a), PQ-121 (a), KQ-1 (a).
- **Expansion (D-569).** No effect; the advice stands. All three are made inside each node and repeat with each added node: PQ-108 (a) uses three of the Mega's about 19 spare pins per node (system-review.md:930); PQ-121 changes no part; KQ-1 (a) keeps one driver channel per lamp on each node, with the lamp count per turnout set by D-396.
- **Already answered.** At 22:46 UTC 2026-12-22 (15:46 Vancouver, UTC-7), as Ron advised (D-585): PQ-108 (a), per-beam IR drive, three enables, one emitter per slot; PQ-121 (a), the keep-alive-switched lamp rail with the TBD62083 inputs pulled down meets D-397 addition 2, once the datasheet confirms the pull-downs (that check stays open, U-23). **Open (SAFETY):** KQ-1, the lamp driver: Wait for stakeholder report (D-526, D-533, D-585). The CROR signals task (D-611) leaves the lamp pins and drivers open until KQ-1 is answered (E.3 item 17). #263 proposes that its Q1 (MAJOR, lamps per location: D-245's 27 per turnout against D-396's 12, each one-head signal with an A plate) go to this report with KQ-1 (E.3 item 17).
- **Blocks.** Turnout node design and firmware (D-408); test oval order list; for KQ-1, the lamp pins and drivers of the CROR signals work (D-611, D-614) and #263's Q1 lamp count.
- **Explained in.** Turnout nodes.

##### Q-165 (PQ-110) = Q-183 (PAQ-3) = JQ-9. Where the test oval's 12 readers connect (answered, D-585)

- **Question.** Where do the RFID readers connect on each turnout Mega? (P5-118, P5-119, PA-17, J-14, J-15)
- **Severity.** MAJOR.
- **Why it matters.** As drawn, the readers share the MCP2515 CAN controller's SPI bus, so a reader or lead fault silences the node on CAN. Source: system-review.md:943, :1821, :2464.
- **Options.** Set out in full in D.2.6 (oval table), with how each works, its pros and cons and its effect on the rest of the design: (a) HSU on Serial1 to Serial3 (= PAQ-3 (a), JQ-9 (a)); (b) USART in master SPI mode; (c) software SPI on spare pins; (d) a reader controller per box on CAN (= JQ-9 (c)); (e) shared SPI with a buffer per reader (= PAQ-3 (b), JQ-9 (b)).
- **Ron's advice.** HSU on Serial1 to Serial3 (JQ-9 (a), PAQ-3 (a)). The earlier card (Q-165) advised software SPI if the loop budget held; the item J and physical audit work since found HSU the better choice.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN (system-review.md:1821, :1825). D-585 answered the oval part on Q-165; the full-size part (PQ-112, JQ-10) is open (Q-167 below).
- **Expansion (D-569).** Advice unchanged. HSU caps each Mega at three readers (every spare UART used), so more readers mean more nodes; reader nodes on CAN at full size grow by adding nodes at the chain's far end, each taking 6 m of the length allowance (P5-410). HSU reach of about 1 m (U-409) decides which readers need a node (D.2.6). Growth supports the same one answer on Q-183.
- **Answered (D-585).** PQ-110 (a), HSU on Serial1 to Serial3, off the MCP2515's SPI bus, the advice of D.2.6 (the card's first advice was (c) software SPI if a bench check held the loop budget, else (a)). By the "A = B" rule this settles PAQ-3 (a) and JQ-9 (a) for the test oval (this report's reading; Q-183 is otherwise Wait, D-539). Ron's notes (D-527): (a) uses all three spare hardware serial ports, so a node has at most three readers and no other serial device; the Serial1 to Serial3 pins must be free of the node's other uses on the pin map, UNVERIFIED until mega-node-pinmap is redrawn.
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
- **Expansion (D-569).** The Mega leaves 15 to 19 pins spare per node (49 to 53 of 68 used); the Nano R4 leaves none. A per-turnout controller adds turnouts one box at a time. Growth does not change Ron's advice; it supports JQ-17 (a) and JQ-18 (a), because the spare Mega pins are where later per-node additions go (for example a second DCC-presence input, PQ-120 (a), and the two node id straps beyond A8 to A11, D.2.5) and a pair controller does not fit as drawn (J-33, J-34).
- **Already answered.** None. Wait for stakeholder report (D-539). Owner's note on Q-183 (D-539): evaluate the Nano and the cost difference, and reconsider per turnout against per pair; D-408 stays the working assumption.
- **Explained in.** Turnout nodes.

##### Q-178 part 7 = JQ-6. Frog relay rating

- **Question.** Is the frog relay rated for a district short?
- **Severity.** MINOR (J-38); the Q-178 card is MAJOR.
- **What changed since the card.** The card compared a G5V-1 (1 A) with a 5 A district short. Item J found the order list has the Omron G2R-1-E (16 A continuous, 30 VDC resistive); BOM line 8 still lists a G2R-2 at 5 A (PA-54). The DRV8874 cuts a short at 6 A minimum, 10 A typical, and retries every 2 ms (J-38, system-review.md:2256). The card's own options were "a frog relay rated for the district short" or "keep the G5V-1", and the card advised a heavier relay, because a 1 A contact on a 5 A short welds or burns. With the G2R-1-E (16 A) on the order list, item J changes the advice to JQ-6 (a): the G2R-1-E is the rated relay, used under the switching rule (system-review.md:2438 to :2444).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-6 (a): G2R-1-E with a switching rule | Only the enable relay's NO contact makes and breaks frog current; the route relay changes over only with the enable open (drop, wait 25 ms or more, move); BOM line 8 corrected. | 16 A continuous against 6 to 10 A pulses; already on the order list. | NC rating not listed by UL and CSA; contact wetting below 100 mA. | Periodic frog continuity check in maintenance. |
| JQ-6 (b): a heavier relay | Larger relay. | None found. | Larger coil and part. | Budget change. |

- **Physical status (D-527).** The G2R-1-E inductive DC rating is on the D.3.5 list (U-31, PA-54): UNVERIFIED until read from the maker's data.
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands (one frog relay per turnout node, sized against one output's short, J-38; the short current depends on one output's driver, not on the number of districts, this report's reading).
- **Already answered.** Q-178 parts 1 to 5 (D-541), see part 6 above.
- **Explained in.** Turnout nodes.

##### Q-167 (PQ-112) = JQ-10 = Q-183 (PAQ-3 (a), full-size part). RFID readers on the full layout

- **Question.** On the full layout, where do readers in blocks with no turnout connect? (P5-130, PA-39, J-16)
- **Severity.** MAJOR.
- **Why it matters.** Many full-layout blocks have no turnout, and D-409 requires a short lead from each reader to its controller. Source: system-review.md:961, :2473.
- **Options.** Set out in full in D.2.6 (full-size table), with how each works, its pros and cons and its effect on the rest of the design: (a) reader nodes on CAN (= JQ-10 (a)); (b) readers on the nearest turnout node over long SPI; JQ-10 (b): reader nodes on a Nano R4; (c) readers only at turnouts.
- **Ron's advice.** PQ-112 (a) = JQ-10 (a), confirmed after the test oval CAN bench checks and once the full-layout station positions are known.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN. The oval part (PQ-110, JQ-9) is answered (a) (D-585); if (a) is chosen on Q-183 for the full-size part, that one answer settles PQ-112 and JQ-10.
- **Expansion (D-569).** The full-size CAN chain on route revision 2 is about 64 to 71 m installed for 17 to 22 nodes, against 168 to 198 m allowed (300 m less 6 m per node, S-9.7.1.1; system-review.md:3206, :3044). Each added node costs 6 m of allowance plus its own run. The installed length, the bit timing and any node count beyond 22 are to be confirmed by the bench test at the installed length (L-117). Readers range from 10 to 40 at full build-out depending on this answer (system-review.md:3042). Growth does not change Ron's advice; it supports reader nodes on CAN, which are added at the chain's far end (D.2.6).
- **Already answered.** PQ-122 (a): the RFID bench lot first ($45.40 CAD), the full order ($306.50 CAD) after its checks pass (D-547). PQ-114 stays deferred to after Phase 5 (Q-044; E.3). PQ-112 deferred to this report at 07:19 UTC 2026-12-22 (00:19 Vancouver, UTC-7). Partial answers (D-533): the oval readers are on HSU (PQ-110 (a), D-585); the bench lot is widened (JQ-11 (a)), reader fields alternate until it measures interference (JQ-13 (a)), and direction on the curve blocks uses a longer pairing window (JQ-12 (b)) (D-584).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the full-layout station positions on which the advice depends, and the installed CAN length (64 to 71 m on the preliminary plan).
- **Explained in.** Turnout nodes; Communications.

##### Q-189 (JQ-11 to JQ-16). Readers and the CAN link on the turnout nodes (JQ-11 to JQ-13 answered, D-584; JQ-14 to JQ-16 open)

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
| JQ-16 (a) R1SX with preload | Keep the ordered isolated DC-DC with a 250 ohm preload; record the 1 kVDC barrier. | Parts already ordered. | About 20 mA wasted per node. | Logic budget includes it. |
| JQ-16 (b) R1SX 3 kV version | Higher barrier part. | 3 kVDC barrier. | Different part. | Order change. |
| JQ-16 (c) Integrated isolated transceiver | For example TI ISOW1044 (price, stock, footprint UNVERIFIED). | One part fewer. | SMD on an adapter; not checked. | BOM change. |

JQ-14 (CAN cable pinout: (a) NMRA S-9.7.1.1; (b) main's colour rule) and JQ-15 (CAN link spec: (a) written spec, heartbeat node to Pi only; (b) gateway heartbeat) are set out in full in D.2.4 and D.2.5.

- **Ron's advice.** (a) on all six. For JQ-16, price (c) for full size.
- **Note on JQ-11 (b).** system-review.md:2487 words (b) as "full order now", which D-547 has since overtaken (the bench lot comes first in any case). The card words (b) as "bench lot as listed", which is the wording used above.
- **Expansion (D-569).** JQ-15 (a) gives every node an id held in EEPROM and checked against straps at boot, sent in every frame (system-review.md:2519). As drawn there are four straps, on A8 to A11 (J-6; system-review.md:1957); if they are binary-coded (J-6 does not state the encoding), four give 16 ids, fewer than the 17 to 22 nodes at full build-out (system-review.md:3043; computed), so the scheme as drawn could set a node ceiling below the build-out (UNVERIFIED until the encoding is written). Condition added under D-569, with the value computed in D.2.5: the JQ-15 link spec reserves six straps (64 ids), which covers the CAN length-limited node count (about 30 to 38 nodes, computed in D.2.5) and so the 17 to 22 nodes now plus growth, with an id range for monitor and reader nodes. That is six Mega pins per node, A8 to A11 and two more from the Mega's 15 to 19 spare pins (Q-183 PAQ-4); the six pins stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn (`review/physical-audit/mega-node-pinmap.svg` is OUT OF DATE in part, see List of figures). Cost: the two added pins per node and the strap parts, not priced (D.2.5). JQ-14 and the CAN length: see Q-167 (64 to 71 m installed against 168 to 198 m allowed); the chain is extended only at its far end, with the far terminator moved to the new last node at each stage (D.2.4). JQ-11 to JQ-13 are bench and reader rules applied to each reader, and JQ-16 is one part per node; none sets a ceiling. Growth does not change Ron's advice ((a) on all six).
- **Already answered.** At 22:41 UTC 2026-12-22 (15:41 Vancouver, UTC-7) (D-584): JQ-11 (a) and JQ-13 (a), as Ron advised (the added tag pack's price is shown to the owner before any order, D-246, D-547); JQ-12 (b), against Ron's advice (a). Ron's notes on JQ-12 (b): a longer window can pair reads from two different cars or a stopped and restarted train, so the window length and a rule for ambiguous pairs are set from the bench lot's measurements, and a curve-block direction never overrides the straight-block pairs. JQ-4, JQ-5, JQ-7 and JQ-8 were answered (a) by D-567. **Open:** JQ-14 (CAN cable pinout), JQ-15 (CAN link spec under D-545) and JQ-16 (isolated CAN supply): Wait for stakeholder report (D-526, D-533, D-584).
- **Blocks.** Node drawing; RFID order; CAN cable.
- **Explained in.** Turnout nodes; Communications.

#### E.1.4 Station machines and the beer chain

The beer chain is the sequence from the fridge to the person: loading (fridge and elevator), the train run, unloading (the unloader), the wall lift, the pickup and the BOS-1 order station. Figures: `review/phase5-steps-3-5/step3-beer-chain-sequence.svg` (OUT OF DATE in part, see List of figures) and `review/phase5-steps-3-5/step3-beer-chain-safety.svg` (OUT OF DATE in part, see List of figures).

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
- **Expansion (D-569).** Advice unchanged; growth supports it. Under (a) every Rev H board made later on the changed footprint, for each station or lift added (D-501 (2)), is protected at the board with no added part. Under (c) the station hub sits behind one more USB isolator, which uses one more of the USB hub tiers (the five-tier limit, with each isolator counting as a tier, is UNVERIFIED, U-18) that added stations also need (D.2.7). Under (b) every added lead adds a place where a person must get it right.
- **Already answered.** Deferred to this report at 07:38 UTC 2026-12-22 (00:38 Vancouver, UTC-7) (D-551). The note to riley316 asking whether PCBWay has started is not posted, and the order proceeds as it stands; if the note is posted under the owner's login, its full text is shown to the owner first (D-608). Ron's note on D-551: if production starts before this report is settled, (a) is no longer open and the choice is between (b) and (c). Whether production has started is not known (UNVERIFIED).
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
- **Expansion (D-569).** No effect; the advice stands. The cut-out is made per unloading siding, so a station added later (D-501 (2)) takes its own relay, gap set, key switch and ES2 contact; (a) needs no CSB1 pin, and CSB1 header pins do not grow with the layout (D.3.6 item 4).
- **Already answered.** None. Wait for stakeholder report (22:39 UTC 2026-12-22 (15:39 Vancouver, UTC-7); D-526, D-533, D-583). Same card: PQ-303 (a) and PQ-304 (a) answered (D-583), below.
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-303). Can-fall protection at the transfer points (answered, D-583)

- **Question.** Must every can transfer point have a catch below it and a hardwired check that the receiving car or cart is in place? (P5-302)
- **Severity.** SAFETY.
- **Why it matters.** The rail is at about 2.30 m. Only the Pi checks that the car is under the elevator ramp and the gondola under the unloader. A can of about 0.37 to 0.39 kg falling from about 2.30 m lands in a room in use. Source: system-review.md:2933.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Catch and hardwired permissive | The L22 catch under every transfer point, plus a mechanical stop at the ramp end and roll-off that only the car or gondola in place opens, or contacts the station boards read. | A Pi fault or wrong port cannot drop a can on a person. | Mechanical design on #173; inputs are short. | #173 ramp and roll-off designs; L22 confirmed for stations. |
| (b) Catch only | L22 at the stations; permissives through the Pi. | No mechanism change. | A dropped can still leaves the station; only the catch stops it. | L22 confirmed for stations. |
| (c) Pi checks only | Arrival check and Pi permissives. | Nothing new. | Depends on software and the right port (P5-101). | None. |

- **Physical status (D-527).** The parts named in these options are UNVERIFIED until the step 3 physical checks are done (BC-301 to BC-310; A.2.7).
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands. The catch and the permissive are made per transfer point, and each station or lift added later (D-501 (2)) brings its own. A permissive read by contacts needs inputs on the station boards, which are already short (the unloader needs 8 inputs on a 5-input board, PA-10); a mechanical stop that only the car or gondola in place opens needs no input.
- **Answered (D-583).** (a), as Ron advised: a catch under every transfer point and a hardwired check that the car or cart is in place, not a Pi check alone. Ron's notes (D-527): every part named is UNVERIFIED (BC-301 to BC-310); the catch, the in-place sensors and their hardwired path are checked from datasheets or the parts before any build or purchase.
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the rail height of about 2.30 m (A.5.6).
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-304). Pinch protection at the pickup (wall lift) (answered, D-583)

- **Question.** Does D-482's rule (detect a hand and release, not only stop) also apply to the wall lift at the pickup opening? (P5-303)
- **Severity.** SAFETY.
- **Why it matters.** The lead screw can push about 460 N before losses; the hand-clear sensor fails "clear" on a broken wire (PA-9); a power-off hold required by D-540 can keep a trapped hand trapped. Source: system-review.md:2947.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Detect and release, with a no-trap hold | Measured force at the chosen motor current; a guard that leaves the basket path reachable only at the bottom and stopped; a hand-clear sensor with an active healthy signal; a D-540 hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path). | Same rule at both places a hand meets a machine; D-482 and D-540 both met. | Lift design work; one input for hand clear. | #173 lift and towers; D-540's hold narrows to non-trapping methods. |
| (b) Guard and hand-clear sensor only | As (a) without the force evaluation and with any hold method. | Less work. | Force unknown; a brake or self-locking stage can hold a trapped hand. | D-540 unchanged. |

- **Physical status (D-527).** The parts named in these options are UNVERIFIED until the step 3 physical checks are done (BC-301 to BC-310; A.2.7). The power-off hold of the wall lift with a full can is on the D.3.5 list (U-13, U-14).
- **Ron's advice.** (a): a held lift that traps a hand is the case D-482 names.
- **Expansion (D-569).** No effect; the advice stands. The rule applies per lift, and each lift added later (D-501 (2)) needs the same force evaluation, guard, hand-clear sensor and no-trap hold. The hand-clear sensor needs an input: the wall-lift board has one spare (IN6), also wanted for an unloader input, with IN5 usable only with JP3 re-bridged and the fan always on (system-review.md:2837, :2838, :2842; U-315 UNVERIFIED). The PQ-306 (c) CONFIRM button, which also wanted IN6, was not chosen (D-574).
- **Answered (D-583).** (a), as Ron advised: the wall lift follows D-482's detect-and-release rule, with a hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path). The lift's release path is UNVERIFIED under D-527 and is checked before any build or purchase (D-583).
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-305). How station holds and stop beams reach the command station

- **Question.** How do the stop beams and station holds reach EX-RAIL on the CSB1? (P5-301)
- **Severity.** SAFETY.
- **Why it matters.** 6 to 8 inputs are needed against about 5 free CSB1 pins without the 8874 shield and none with it; 3.3 V logic; 9 to 11 m runs at full size; no isolation designed. Source: system-review.md:2960.
- **Options.** Set out in full in D.2.8, with how each works, its pros and cons and its effect on the rest of the design: (a) One isolated input board at the CSB1; (b) Relay cut-outs where possible; (c) Through the Pi until a CSB1 bridge exists.
- **Ron's advice.** (b) with (a) for the remaining inputs.
- **Expansion (D-569).** The test oval alone needs 6 to 8 inputs against about 5 free CSB1 pins without the 8874 shield, and none with it (system-review.md:2964); each station added later adds its holds and stop beams, and the input count at full size and beyond is not sized (UNVERIFIED). (b) takes the holds off the CSB1 inputs, so it leaves the most room; (a) adds inputs one board at a time, through direct pins or an expander (PAQ-2), and in its I2C expander form on the isolated input board adds inputs without more header pins (expander support on the KITT build UNVERIFIED, U-302); direct header pins do not cover growth (D.2.8). Growth supports Ron's advice ((b) with (a); Ron's reading). No cost is sourced.
- **Already answered.** None. Wait for stakeholder report (D-583). Partial answers that bear on it (D-533): no route c is built now (PQ-103 (A)) and block occupancy uses no CSB1 inputs (PQ-115 (a)) (D-587), so until route c (B) is studied again the station holds share the free CSB1 pins with the district detectors only, while PQ-111 decides whether any are free (this report's reading; U-301 UNVERIFIED).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the 9 to 11 m input runs at full size.
- **Blocks (Q-193 as a whole).** Station designs (#172, #173); CSB1 input plan; first full-size runs.
- **Explained in.** The beer chain; Physical connections audit.

##### Q-197 (PQ-306). Where unloading is confirmed at full size (answered, D-574)

- **Question.** At full size, how does the person who took the can confirm it, so that the next leg may start? (P5-307)
- **Severity.** MAJOR.
- **Why it matters.** TAKEN is typed at the Pi's own keyboard (D-511 (1)). It releases the next leg, so whatever confirms it is a train-release trigger and needs its own message class in a D-545 link spec. Source: system-review.md:2974.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Pi keyboard within sight of the pickup | Follows Q-170 and PQ-118. | No new hardware or trigger. | Ties the enclosure or keyboard position to the pickup. | Decided with Q-170 and PQ-118. |
| (b) BOS-1 card tap | The Pi accepts a tap at the pickup as TAKEN, logged with the card. | Existing hardware; identifies who took it. | Makes the order station a train-release trigger; any card, including a copied UID (P5-138), could start a train while a hand is at the car. | Amends D-511 (1) for full size; BOS-1 link spec changes. |
| (c) Wired CONFIRM button at the pickup | One input on a pickup-corner board, sent as its own message class. | A dedicated gesture that cannot be confused with an order. | Competes for the wall-lift board's one spare input (P5-303); still a train-release trigger. | Input allocation; link spec. |

- **Physical status (D-527).** (c) needs a free input on a pickup-corner board; the wall-lift board has one spare input, which it competes for (P5-303). UNVERIFIED until the input allocation is made.
- **Ron's advice.** (c) if the input allocation leaves an input free, otherwise wait with Q-170. The typed TAKEN stays the fallback, and the test oval stays typed.
- **Expansion (D-569).** Advice unchanged. (c) adds one input per pickup; at the first pickup it competes for the wall-lift board's one spare, with IN5 (JP3 re-bridged) or the second Glacier Station board as the other places named (system-review.md:2983), so each pickup added later needs its own free input. (b) would scale with BOS units at no input cost, but it makes the order station a train-release trigger that a copied UID could start while a hand is at the car (P5-138); safety comes first (D-569). (a) ties each pickup to a keyboard within sight, which does not extend to pickups far from the enclosure.
- **Answered (D-574, 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)).** (a), the Pi keyboard placed within sight of the pickup, against Ron's advice (c). Ron's notes: the keyboard becomes a train-release trigger, and its placement must give the operator a clear view of the pickup; its USB cable run from the Pi to that place is UNVERIFIED at full size (D-527: a length within USB limits or a powered extension; no wireless keyboard, under the no-wireless rule).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the keyboard position within sight of the pickup and its USB cable run from the Pi (D-574).
- **Explained in.** The beer chain; KITT LINK as the tool.

##### Q-184 (PAQ-6, PAQ-8). Full-size machine links and cables into the wellness room

- **Question.** How do the full-size machines link to the Pi, and how do cables reach the wellness room? (PA-16, PA-38)
- **Severity.** MAJOR.
- **Why it matters.** From a print-area enclosure the stations are 7.7 to 10.9 m away by route, beyond one passive USB segment (about 5 m). The wellness room's e-stop (D-518) and hatch devices need cables in, and no new openings are planned except the two hatches. Source: system-review.md:1851, :1873.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| Wellness (a): through the hatch frames | A gland or channel in each hatch's fixed frame. | No new opening. | Frame design must take it. | R-wall-hatch includes the route. |
| Wellness (b): a separate sealed sleeve | A new penetration. | Clean routing. | A new opening; L19 amended; seal review. | L19 changes. |
| Wellness (c): no device inside the room | The room's e-stop moves outside. | Fewer cables. | Changes D-518's e-stop position. | D-518 amended. |

The machine link options (PAQ-6) are set out in full in D.2.7: (a) enclosure in the print area with station hub H2 and a USB repeater; (b) enclosure at E2, in the pool table room; (c) station bus on Cat5e; (d) enclosure at E3, in the arrival area. The table above gives the wellness room cable options (PAQ-8).

- **Ron's advice.** Decide the enclosure position first (Q-170). With the print area: links (a) for the first full-size runs and (c) as the long-term path; wellness (a).
- **Expansion (D-569).** USB through hubs and repeaters reaches at most about 30 m from the Pi (PA-16), so each added station far from the enclosure needs another tier; a station bus on Cat5e (c) is made for distance and further stations (D-501). Hub H1 already takes 7 to 10 devices (U-318), and each added BOS unit on USB needs its own isolator (D-503) (D.2.7). Growth strengthens (c) as the long-term path; it does not change the advice for the first full-size runs. Under wellness (a) any cable added later for the room also passes through the hatch frames, since no new openings are planned except the hatches (L19); the frame design (E.3 item 5) should leave room for it (this report's reading; no size or cost is in the record).
- **Already answered.** None. Deferred to this report at 06:35 UTC 2026-12-22 (23:35 Vancouver 2026-12-21, UTC-7).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the station distances from the enclosure (7.7 to 10.9 m by route from the print area, on the preliminary plan) and the hatch positions. The cable route into the wellness room is a design item that the site material does not settle (A.5.6).
- **Explained in.** Physical connections audit; The full-size layout. Figure: `review/physical-audit/data-links.svg` (OUT OF DATE in part, see List of figures).

#### E.1.5 Full-size layout and the building

Figures: `review/full-size-layout-study/fig8-combined.svg` (combined route, revision 2) and `review/full-size-layout-study/fig9-phase1.svg` (draws case (a), 6 turnouts, of the open Q-190 only; see List of figures) (phase 1).

##### Q-175. The combined route and its turnout count

- **Question.** Is the combined route the design route for the full-size layout, and with how many turnouts? (D-528, D-531)
- **Severity.** SAFETY.
- **What has changed since the card.** The card asked about the route as drawn at 03:50 UTC (20:50 Vancouver the day before, UTC-7) (about 242 ft, 12 turnouts). Route revision 2 followed the owner's markup: about 255 ft of main, six junctions, two passing sidings, 14 turnouts at maximum build-out, the wellness route as a reversing section, and a third wall opening at W2 (D-554; study 6.3b). D-554 (3) records the owner's note that the drawing shows maximum expansion and the kitchen and wellness room part is built first. Ron's reading, to confirm: whether D-554 also confirms revision 2 as the design route is not stated, so the route as a whole is shown as open here. PQ-405 (b), if chosen, brings the count to 12.
- **The two open parts.** The card's options were "Confirm the combined route (about 242 ft)" and "Confirm 12 turnouts (amends D-396)"; D-531 (3) deferred both to this report. Applied to revision 2 they read:
  1. Confirm combined route revision 2 as the design route (yes, or choose another route from the table below).
  2. Confirm the turnout count at maximum build-out: 14 as drawn (D-554), or 12 if PQ-405 (b) is chosen.

The table gives the routes the layout study compared, as background to part 1.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| Combined route, revision 2 (layout study Figure 8) | North straight east to the east wall, east leg with the station sidings, south leg through W2, arrival leg, inner west leg, wellness route, south straight and U-turn; one direction of running. | Follows the owner's markup; about 255 ft; second train on the oval; hatches closed except on routed runs; stations outside the wellness room. | Over the south desk row (allowed, D-531); 14 turnouts; a W2 opening through the upper cabinets. | Six junctions and two passing sidings for the nodes and dispatcher; districts and boosters sized for about 255 ft. |
| S, the owner's sketch shifted off the desks (layout study Figure 7) | Phase I loop round lounge, wellness room, pool table and kitchen; Phase II through the open aisle. | About 237 ft; every lap shows the hatches. | Two W2 crossings; loading inside the wellness room; turnouts past 11. | Hatches cycle every lap (R-wall-hatch). |
| C1, east loop (layout study Figure 3) | One loop, both stations in the pool table room. | Shortest (about 100 ft); no wall openings beyond the hatches. | Hatches cycle every lap. | Smallest first build. |
| C2, inner loop with a wellness route (layout study Figure 4) | Inner loop; separate interlocked route through the wellness room when routed. | Hatches closed except on routed runs. | Two more junctions, about 14 ft more than C1. | Two more interlocked junctions. |
| C3, C1 plus an open-band oval (layout study Figure 5) | C1 plus a closed oval in the open aisle. | Second train independent of the beer train. | About 165 ft. | One more district. |

Source: study section 6.4a.

- **Ron's advice.** On the card (before revision 2): confirm the combined route and 12 turnouts, with the L22 catch over desks. Applied to revision 2 (Ron's reading, to confirm): confirm revision 2; turnout count 12 if PQ-405 (b) is chosen, otherwise 14. Advice revised under D-569: the count follows PQ-405's revised advice, so 14 (the north passing siding kept) if the scale drawing shows PQ-405 (a) fits, and 12 only if it does not.
- **Expansion (D-569).** Revision 2 is the maximum build-out drawn so far (14 turnouts); D-569 asks that growth beyond it stay possible. PQ-405 (b) removes one passing place; that trade-off is set out under PQ-405. Under the D-569 reading (see Owner to confirm), the count confirmed in part 2 is the build-out the design is sized for, not a ceiling: D-501 (2) requires that the full layout allow more track, trains, lifts and BOS stations. The route's CAN chain can be extended at its far end: at full build-out it is about 64 to 71 m installed against 168 to 198 m allowed, with the far terminator moved to each new last node (system-review.md:3206, :3207). Growth changes the advice on part 2 as stated above (cost under PQ-405); part 1 (confirm revision 2) is unchanged.
- **Already answered.** D-531 (04:45 UTC 2026-12-22 (21:45 Vancouver 2026-12-21, UTC-7)): the oval may run over desks on its straight section (L1 amended), and the L22 derailment catch is required wherever track is over desks. The route as a whole and the turnout count were deferred to this report. No turnout placement on the full layout is fixed until this report is answered (D-577).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the route lengths (about 255 ft on the preliminary floor plan, D-519), the heights and the hanger points (A.5.6).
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
- **Expansion (D-569).** The advice stands, because safety rules come first (D-569). L1 (a) narrows where track, including track added later, may run near the window desk row; L1 (b) gives more route freedom, with track over seated people. Wellness C2 needs two more junctions, which revision 2 already draws as a separate route; C1 cycles the hatches every lap. The private offices part has no options on the card; its answer may also narrow later routes (this report's reading).
- **Already answered.** D-532 (04:46 UTC 2026-12-22 (21:46 Vancouver 2026-12-21, UTC-7)): track is acceptable over the kitchen island, lounge seating and pool table with seismic restraint (N1) and the L22 catch. The chair zone, private offices and wellness room were deferred to this report (Ron's reading).
- **Blocks.** Choice of route; hatch use; L1 checks.
- **Explained in.** The full-size layout; Fail-safes and safety.

##### Q-190. Phase 1: lay 6 turnouts or 8 (open, D-568)

- **Question.** In phase 1 (kitchen and wellness room, D-554), are T-W and T-S, where the later main joins the inner loop, laid now as turnouts held fixed, or added later?
- **Severity.** MAJOR.
- **Why it matters.** Phase 1 is about 121 ft of main (inner loop about 76 ft, wellness route about 46 ft), with the loading and unloading sidings, the stations, both hatches and e-stops ES1 to ES5, and no track over desks. Source: Q-190 card; study 6.3c.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) 6 turnouts now | T-L, T-E and the two station sidings; T-W and T-S added later. | Two fewer turnouts now. | Later main means cutting into soldered track; three phase 1 BD20s have no reading node and need a monitor node M-PD1 (system-review.md:3042). | One more monitor node. |
| (b) 8 turnouts, T-W and T-S fixed and dead until their nodes are fitted | Both laid now, each held in one position with its frog isolated and dead until its own node exists (D-387). | The loop is not lifted later; behaves as plain track until fitted. | Two turnouts bought now. | Nodes can wait. |

- **Physical status (D-527).** The phase 1 CAN chain is within its length limit for 8 to 11 nodes (about 28 m against 234 to 252 m, P5-410; Figure D2), so both 6 and 8 turnouts are possible on the bus.
- **Ron's advice.** (b).
- **Expansion (D-569).** Growth supports (b); the advice stands. (b) leaves the two junctions to later phases already in the track; under (a) the later main means cutting into soldered track and adds monitor node M-PD1 for three phase 1 BD20s (system-review.md:3042). Cost of (b) over (a): two turnouts bought now (price not in the record); their nodes can wait.
- **Card status (D-533, D-568).** The owner answered "Wait for stakeholder report", confirmed in Ron XVIII's session at 20:42 UTC 2026-12-22 (13:42 Vancouver, UTC-7) (D-568); the card is closed and this is an open question of this report (handoff/ron.md:107).
- **Partial answer.** The owner's dashboard row at 20:14 UTC 2026-12-22 (13:14 Vancouver, UTC-7) chose (b) 8 turnouts; the owner then typed "actually, wait until the stakeholder report" in Bassam II's session. D-568 supersedes the 20:14 row, which is shown here only as a partial lean to (b) (D-533). Phase 5 step 4 keeps both cases (6 or 8; M-PD1 needed with 6) (D-568).
- **Related answer.** PQ-407 (b) (D-582): the oval's four node Megas move to phase 1 after the oval's tests pass and cover 4 of the 6 or 8 turnouts (PQ-407 table, E.1.1).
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

- **Ron's advice.** On the card: (b), unless a scale drawing shows (a) fits. Advice revised under D-569: make the scale drawing (U-425) before this is decided; choose (a) if it shows both turnouts fit on open floor and the moved U-turn stays clear of pod 1 (L1 allows track over desks only on the straight, D-531 (1)), which keeps the passing place; choose (b) only if (a) does not fit; do not choose (c). The reason and the cost are in the Expansion line below.
- **Physical status (D-527).** (a) UNVERIFIED geometry (not a site measurement); (b) possible; (c) possible with an L11 amendment (system-review.md:3524).
- **Expansion (D-569).** (b) removes a passing place and reduces growth. Revision 2 has two passing sidings, the north one (T-PN1, T-PN2) and the south one (T-PS1, T-PS2) (system-review.md:3031), so after (b) the full layout has one. D-501 (2) requires room for more delivery trains, and a passing place is where one train waits for another (this report's reading), so (b) limits running more than one train. (a) and (c) both keep the passing place: (a) only if a scale drawing shows it fits (UNVERIFIED, U-425), at the cost of a redrawn U-turn and PD-4 block plan; (c) as drawn, at the cost of an L11 amendment and maintenance over cleared desks. D-569 names this case. (c) keeps growth only by amending L11, a safety rule, and D-569 puts safety rules first, so (a) is the expansion-friendly option once D-527 is met by the scale drawing. Cost of keeping the siding, against (b): two Peco turnouts (price not in the record) and two turnout nodes at about $237.64 CAD each (D-408 figure, system-review.md:3548), about $475.28 CAD for the two nodes (computed); under (a) also the redrawn U-turn and PD-4 block plan (not costed). The north straight and U-turn are PD-4, built at full build-out and not in phase 1 (D-554 (3); system-review.md:3036, item 2), so waiting for the scale drawing and the site measurements does not delay phase 1. The D-569 revision pass changed the advice as stated above, from (b) by default to (a) if it fits, with (b) as the fallback (handoff/ron.md:107, :110, :126); D-577 keeps this note in the report.
- **Already answered.** None. Wait for stakeholder report (D-577; see PQ-401).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the U-425 scale drawing for (a), with the moved U-turn clear of pod 1 (A.5.6).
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
- **Expansion (D-569).** The enclosure needs spare space for added boosters, supplies and isolators; E1's central position keeps track feeds short both ways; space allowances are not sized (UNVERIFIED). E2 shortens the machine links but lengthens the district runs, so the L-119 margin shrinks; E3 does the reverse (D.2.7; the enclosure table above). Growth does not change Ron's advice (T1 and E1, subject to D-527). Condition added under D-569, as under PQ-402 and PQ-406: the enclosure is sized for at least one CSB1 more than the build-out's three and for more node supplies than the 7 to 9 of the build-out, with heat, ventilation and front access, which are open (system-review.md:3236). That allowance is not priced; the enclosure is not designed.
- **Already answered.** Deferred at 06:49 UTC 2026-12-22 (23:49 Vancouver 2026-12-21, UTC-7) (D-543), with the request for two more locations each and the considerations above.
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the screen and enclosure positions, the wall construction for E2 and the station frames (M9, M10), and every HDMI, station and district run length above (A.5.6).
- **Blocks.** Detailed design of the route and stations; Q-184; PQ-306's keyboard position (D-574); PQ-406; PQ-502.
- **Explained in.** The full-size layout; KITT LINK as the tool.

##### Q-173 question 10. Hazardous materials survey of the coffer finish

- **Question.** Is there a hazardous materials survey for the suite covering the coffer ceiling finish?
- **Severity.** SAFETY.
- **Why it matters.** Spray texture was seen on other floors; no survey was found in the folders read. A survey is needed before any anchor into the coffer slab. The site sheet says photograph only, do not touch the sprayed finish.
- **Options (card).** (a) A survey exists: say where. (b) No survey: arrange one before any anchor. No option table is given: the question asks a fact, whether a survey exists, and both card options lead to the same requirement, a survey before any anchor into the coffer slab. The only effect on the rest of the design is that every anchor and the hanger design wait for it (Blocks below).
- **Ron's advice.** No anchor of any kind until the building questions are answered, and the survey before any drilling.
- **Expansion (D-569).** No effect; the advice stands (one survey of the suite's coffer finish serves every hanger and anchor, including those for track added later).
- **Already answered (D-546, 07:16 UTC 2026-12-22 (00:16 Vancouver, UTC-7)).** Question 11: no structural engineer for this scope (against Ron's advice); the study's section 4.6 sets out how hangers, bracing and station frame anchors are sized and checked without one (rules L14, L16, L20). Question 12: ask for the base-building sprinkler layout; joe-braun-FLOW marks the existing heads on the plan and photographs them. Question 13: disregarded. Question 15: the wellness wall W1 is not rated.
- **Blocks.** Any anchor into the ceiling or walls; the hanger design.
- **Explained in.** The full-size layout; Fail-safes and safety.

#### E.1.6 KITT LINK, the Pi and operation

Figures: `review/phase5-steps-3-5/step5-kitt-link-roles.svg` (OUT OF DATE in part, see List of figures) and `review/phase5-steps-3-5/step5-operator-day.svg` (OUT OF DATE in part, see List of figures).

##### Q-162 (PQ-118). Wired keyboard, Bluetooth off

- **Question.** Are the lap's ON and GO answers typed only on a wired keyboard, with the Pi's Bluetooth off? (P5-111, P5-131)
- **Severity.** SAFETY.
- **Why it matters.** The keyboard gives the lap's ON and GO. A wireless one works out of sight of the track, can be paired by mistake or receive injected keystrokes (CVE-2023-45866, patched in current BlueZ), and can drop or repeat keys. Likelihood low; the consequence is a train moving. The lost Pi used a wireless keyboard and mouse. Source: D-544 (4); system-review.md:1007.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Wired keyboard and mouse, Bluetooth off | A wired set on the Pi's hub; Bluetooth disabled and checked at commissioning. | No radio path to the motion prompts; about $20 to $30 CAD. | A cable to the screen position. | Keyboard sits within cable reach of the Pi (Q-170). |
| (b) Wireless keyboard allowed | As used on the lost Pi. | No cable. | A radio path to the prompts. | The Pi's Bluetooth stays on (D-553 covers the layout boards, not the Pi). |

- **Physical status (D-527).** (a) adds a wired keyboard and mouse to the Pi's USB hub, whose port and supply budget is an audit finding (PA-15, D.3). Not checked for the keyboard and mouse: UNVERIFIED.
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands (one KITT LINK keyboard and mouse at the Pi whatever the layout's size). The wired set takes ports on the Pi's hub, which added stations and BOS units on USB also need (hub H1 already takes 7 to 10 devices, U-318; D.2.7).
- **Already answered.** The rest of Q-162: PQ-105 (a) radios off on every layout board, PQ-106 (b) flash the CSB1 KITT configuration later, PQ-107 (a) no screen-sharing server, and "don't let the Pi become a server" (D-553); PQ-113: the Pi joins the office network by Wi-Fi as a client only, no SSH, all incoming blocked (D-544). PQ-118 deferred at 07:13 UTC 2026-12-22 (00:13 Vancouver, UTC-7) (D-544 (4)). Partial answer that bears on it (D-533): under PQ-306 (a) the keyboard is a train-release trigger, and Ron's note on that answer rules out a wireless keyboard under the no-wireless rule (D-574); whether the Pi's Bluetooth is off, and PQ-118 as a whole, stay open.
- **Explained in.** KITT LINK as the tool; Communications.

##### Q-196 (PQ-502). Who watches the train on the full layout (answered, D-580; scope open)

- **Question.** On the full layout, who watches the train during a supervised delivery run, and where do they stand relative to KITT LINK's keyboard? (P5-501)
- **Severity.** SAFETY.
- **Why it matters.** Every run is a supervised live test (D-518). The route passes through several rooms, so the person typing ON and GO is not expected to see the train. The repository's CLAUDE.md requires two people and e-stop access on the full layout but names no roles. Source: system-review.md:3979.
- **Options.** Set out in full in B.9, with how each works, its pros and cons and its effect on the rest of the design: (a) operator and escort; (b) one person who walks with the train; (c) operator with wired route cameras, plus the second person.
- **Ron's advice.** (a).
- **Expansion (D-569).** (a) was the expansion-friendly option: a longer route asks only for more route e-stops within an escort's reach (L5). Under (c) USB cameras cannot reach past about 30 m from the Pi (UNVERIFIED: PA-16 does not state the figure), already short of the route (about 72 m at D-523, about 78 m of main on revision 2), and each takes Pi USB capacity that added stations also need (PA-15) (B.9). Under the owner's answer the one person walks with the train, so a longer route asks for hardwired e-stops within that person's reach along its whole length (D-509, L5; this report's reading).
- **Answered (D-580, 22:15 UTC 2026-12-22 (15:15 Vancouver, UTC-7)).** The owner's own answer, word for word: 'revise rule  to only one person required for any testing.' It is against Ron's advice (a); the nearest option is (b). Ron's reading, to confirm with the owner: the two-person rule in `CLAUDE.md` (lines 56 to 58) becomes one person for every test run, on the test oval and the full layout. Ron's notes: the one person must be within reach of a hardwired e-stop for the whole run (D-509: station e-stops and the master e-stop, none through the Pi), so on the full layout that person walks with the train and starts the run from KITT LINK first; a camera is not a stop. Changing `CLAUDE.md` needs a wording PR approved by the owner at its head (D-580; D-605 keeps any PR that touches `CLAUDE.md` for the owner's own approval); it can join the P5-502 wording PR (D-441, D-509) and is written once the scope below is confirmed; it is not yet written (handoff/ron.md:128, item 9 (c)). Until it merges, CLAUDE.md:56-58 stands. This entry is the one statement of D-580 in the report; A.2.4, B.9 and C.4.1 point here.
- **Open: the D-580 scope (SAFETY).** Does the one-person rule also cover supervised delivery runs that are not tests? D-518 (DR2) calls every delivery run a supervised live test, so the answer sets who is present on every delivery run (this report's reading). No advice on the scope is recorded; Ron's notes above apply under either answer. The table is this report's reading of the two answers.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (i) One person for test runs and delivery runs | One person on every run, who walks with the train within reach of a hardwired e-stop and starts the run from KITT LINK first. | One staffing rule; consistent with D-518 DR2. | No second person on the route or at KITT LINK during a delivery run. | The `CLAUDE.md` two-person rule is replaced for every run; the run procedure and the D-534 report are written for one person. |
| (ii) One person for test runs only | Test runs have one person; delivery runs keep a second person, as PQ-502 (a) or (c) (B.9). | Keeps an escort on delivery runs, the case PQ-502 asked about. | Two rules to keep apart, while D-518 calls every delivery run a test. | The wording PR keeps two people for delivery runs and names the roles. |

- **Blocks.** Full-layout run procedure; D-534 commissioning report; the `CLAUDE.md` wording PR (handoff/ron.md:128).
- **Explained in.** KITT LINK as the tool; Fail-safes and safety.

##### Q-197 (PQ-501, PQ-503, PQ-504). E-stop indication, work before the first live run, Cirkitt tab gate (answered, D-574)

- **Question.** Should KITT LINK show e-stop states (indication only); which KITT LINK work must be on main before the test oval's first live run; and may the Cirkitt tab's developer-mode gate be built ahead of PR #127?
- **Severity.** MAJOR.
- **Source.** system-review.md:3951, :4002, :4025.
- **Options.** PQ-501 (e-stop indication): set out in full in D.2.10: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none. PQ-503 (KITT LINK work before the first live run) and PQ-504 (Cirkitt tab gate, C49, against PR #127): set out in full in B.9: PQ-503 (a) the nine safety fixes plus the views the first run depends on, (b) as (a) plus snapshot and commissioning register, (c) only the nine fixes; PQ-504 (a) amend D-560, C49 now and #127 later, (b) keep D-560, (c) amend D-560, close #127 and build C49 now.
- **Ron's advice.** PQ-501 (a), PQ-503 (a), PQ-504 (a). (PQ-306 on the same card is in E.1.4.)
- **Expansion (D-569).** PQ-501 (a): each Rev H station added later reports its e-stop over its own J5 link with no new hardware, and the master and track power stops stay two inputs; a station not on a Rev H (a BOS unit, a hatch) needs its own reporting path when its board is designed (D.2.10). Condition added under D-569 (B.9): give every new station type a Rev H or a written link spec with an e-stop message class. PQ-503 (a): build the link registry for any number of named links read from data, so that added Rev H stations and BOS units need a data change, not a code change (B.9; cost difference not estimated). PQ-504: no effect; it sets the order of software work, not what the layout can grow to (B.9).
- **Answered (D-574, 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)).** As Ron advised: PQ-501 (a), KITT LINK shows e-stop states, indication only: station states from each Rev H's existing J6 input over J5, plus a status contact on the master stop and the track power stop, never a stop path through the Pi (D-509); PQ-503 (a), before the test oval's first live run, the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56) plus the link registry, the latch display and the core Alarms tab; PQ-504 (a), the Cirkitt tab in developer mode (C49, D-217) built now from main and #127 later (amends D-560's order). C49 merged as PR #252 (c9b945f) at 00:53:50 UTC 2026-12-23 (17:53 Vancouver 2026-12-22, UTC-7) (D-604).
- **Blocks.** KITT LINK work order; station link specs.
- **Explained in.** KITT LINK as the tool; System overview and software.

#### E.1.7 Cirkitt checks

##### Q-192. Loose-side hard limits for the Cirkitt check settings (#250, S61) (answered, D-578)

- **Question.** Should a check setting looser than its recommended range be refused, or accepted and flagged?
- **Severity.** SAFETY.
- **Why it matters.** D-334 made the check thresholds settings with recommended ranges and hard limits. On the loose side several hard limits sit far past the range: short_margin can go to 1.0 (range 2.0 to 4.0), which removes the WARN band so a 5.6 A predicted short against a 5 A trip reads OK; led_vf_min_v can go to 5.0 V (range 1.5 to 2.0), and 3.2 V hides a 32 mA pin current against a 20 mA limit. Source: Q-192 card; `review/pr244-250-review-2026-12-22.md`.
- **Options.** Set out in full in B.5.5 (with the table of settings and their ranges), with how each works, its pros and cons and its effect on the rest of the design: (a) loose-side hard limits at the range ends; (b) a bounded loose band; (c) as the PR is; (d) change the ranges themselves.
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands. A longer full-size feeder whose drop exceeds the range reads WARN or FAIL under every option; under (a) the result cannot be hidden by loosening the setting, so the answer is heavier wire or another feeder (B.5.5).
- **Status.** The D-578 round of #250 moved the hard limits. The owner approved #250 at 11539b3 after Ron's review at that head (D-601); Bassam II queued it under D-599, which drops the owner's separate queue go (amending D-590 and D-598; the owner also clicked "Go: queue" for #250, D-601), and it merged as d1eee08 at 00:52:19 UTC 2026-12-23 (17:52 Vancouver 2026-12-22, UTC-7) (D-603). With it the Cirkitt PRs of the D-537 approval order are fully merged: #245 and #93 (D-575), #243 and #242 (D-591), #248 (D-595), #251 and #244 (D-597), #250 (D-603). #252 (C49) merged after it (D-604), and #246 (D-607) and #247 (D-610) also merged. #249 (C48) conflicts with main and is being rebuilt as a new PR from main (D-607, D-612).
- **Answered (D-578, 22:25 UTC 2026-12-22 (15:25 Vancouver, UTC-7)).** (a), as Ron advised: a looser value is refused (amends D-334's words). Hard limits on the loose side: short_margin 2.0, psu_warn_share 0.9, resistor_derate 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, led_vf_min_v 2.0. A stricter value outside the range is still accepted and flagged on every report; short_margin, resistor_derate and both wire heat shares can only be tightened from today's values. The answer also approves the recommended ranges and defaults in #250's PR body table (D-557).
- **Explained in.** System overview and software (Cirkitt).

### E.2 Decision summary

One line per open item. "Blocks" is the card's own blocks field where the line covers a whole card; for a card part it is what that part holds up (Ron's reading). Severity: S = SAFETY, M = MAJOR, m = MINOR. Card status: Open (open on the dashboard), Wait (answered "Wait for stakeholder report", with the decision id that records it; D-526, D-533), Not yet (answered "Not yet", no decision). Ron's advice is stated once, in the E.1 entry named in the "Advice and options in" column, so that it changes in one place when the owner answers; the full option table is where that column points. "Condition added under D-569" and "Advice revised under D-569" mark the entries the D-569 revision pass changed. The readings for the owner to confirm are in the "Owner to confirm" paragraph at the start of this section. The card parts answered since draft 2 are listed after the table.

| Id | Topic | Sev. | Card status | Advice and options in | Blocks |
|---|---|---|---|---|---|
| Q-181 PAQ-1 | Track power stop latch | S | Wait (D-533) | E.1.1 Q-181; table C.3.1 | Track power stop, master e-stop, booster script, first power-on |
| Q-164 PQ-111 = Q-183 PAQ-2 | RailSync source, CSB1 pins | M | Wait (D-589); Q-183 Wait (D-539) | E.1.1 Q-164 (PQ-111); table D.2.3 | Command station hardware; route c restudy (D-587); detectors; PQ-305 |
| Q-194 PQ-401 | Wellness reversing section | S | Wait (D-577) | E.1.1 Q-194 (PQ-401), table there | Full-layout district plan; reversing section |
| Q-194 PQ-403 | Proof PD-2 is live | S | Wait (D-577) | E.1.1 Q-194 (PQ-403), table there | Full-layout district plan |
| Q-194 PQ-404 | Master e-stop and node 12 V | S | Wait (D-577) | E.1.1 Q-194 (PQ-404); table C.3.6 | E-stop design |
| Q-195 PQ-402 | Full-size boosters | M | Wait (D-582) | E.1.1 Q-195 (PQ-402); table C.3.4. Condition added under D-569; effect of PQ-407 (b) | Full-layout boosters |
| Q-195 PQ-406 | 12 V node supply position | M | Wait (D-582) | E.1.1 Q-195 (PQ-406); table C.3.3. Condition added under D-569 | Node supplies; receptacles |
| Q-129 (not yet) | GFCI grouping; fridge relay box | S, M | Not yet | E.1.1 Q-129; table C.3.5 | GFCI bar layout and leakage register; the outlet statement in #172 |
| Q-131 (not yet) | Pi supply: replace or reuse | S | Not yet | E.1.1 Q-131; table C.3.10 | Pi supply line of the D-401 order |
| Q-178 part 6 | Which board reads each BD20 | M | Wait (D-541); partial answer (D-587) | E.1.2 Q-178 part 6, table there | Track features; BD20 wiring |
| Q-195 PQ-408 | Block lights 2 to 4 at full size | M | Wait (D-582) | E.1.2 Q-195 (PQ-408); table D.2.9 | Block lights |
| Q-187 JQ-1, JQ-3 | Node 12 V supply; brown-out | S | Open (JQ-2 answered, D-579) | E.1.3 Q-187, JQ-3 table there; JQ-1 table C.3.2 | Node supply order; node drawing |
| Q-165 KQ-1 | Lamp driver | S | Wait (D-585) | E.1.3 Q-165 (KQ-1), table there | Node design and firmware; CROR signal lamp pins and drivers (D-611, D-614); #263 Q1 lamp count (E.3 item 17) |
| Q-183 PAQ-4 = JQ-17; JQ-18 | Controller board; per turnout or pair | M, S | Wait (D-539) | E.1.3 Q-183 (PAQ-4), table there | D-408 final; node count |
| Q-178 part 7 = JQ-6 | Frog relay rating | m | Wait (D-541) | E.1.3 Q-178 part 7, table there | BOM line 8; frog wiring |
| Q-167 PQ-112 = JQ-10 (= Q-183 PAQ-3 (a), full-size part) | Full-size readers | M | Q-167 Wait (D-547); Q-183 Wait (D-539) | E.1.3 Q-167 (PQ-112); full-size table D.2.6 | Full-layout reader placement |
| Q-189 JQ-14 to JQ-16 | CAN cable, link spec, isolated supply | M | Wait (D-584) | E.1.3 Q-189, JQ-16 table there; JQ-14 D.2.4, JQ-15 D.2.5. Condition added under D-569 (six straps, D.2.5) | Node drawing; CAN cable |
| Q-180 PAQ-7 | Rev H J5 and J3 same part | S | Wait (D-551) | E.1.4 Q-180, table there | Rev H order; J5 leads |
| Q-193 PQ-301 | Unloading siding cut-out | S | Wait (D-583) | E.1.4 Q-193 (PQ-301), table there | Station designs #172, #173 |
| Q-193 PQ-305 | Station holds to the CSB1 | S | Wait (D-583) | E.1.4 Q-193 (PQ-305); table D.2.8 | CSB1 input plan; first full-size runs |
| Q-184 PAQ-6, PAQ-8 | Machine links; wellness cables | M | Wait (D-533) | E.1.4 Q-184, wellness table there; links table D.2.7 | Machine links; enclosure; wellness cabling |
| Q-175 | Combined route and turnout count | S | Wait (D-531) | E.1.5 Q-175, table there. Part 2 advice revised under D-569 | Route design; L1; turnout count |
| Q-169 | L1 chair zone and offices; wellness lap | S | Wait (D-532) | E.1.5 Q-169, table there | Route; hatch use; L1 checks |
| Q-190 | Phase 1: 6 or 8 turnouts (partial lean (b)) | M | Wait (D-568); card closed | E.1.5 Q-190, table there | Phase 1 track order and node count |
| Q-194 PQ-405 | Siding turnouts over desks | S | Wait (D-577) | E.1.5 Q-194 (PQ-405), table there. Advice revised under D-569 | Full-layout plan; L11 |
| Q-170 | Screen and enclosure positions | M | Wait (D-543) | E.1.5 Q-170, tables there. Condition added under D-569 | Route and station design; Q-184; PQ-406 |
| Q-173 q10 | Hazardous materials survey | S | Wait (D-546) | E.1.5 Q-173 question 10 (factual; no table) | Any anchor; hanger design |
| Q-162 PQ-118 | Wired keyboard, Bluetooth off | S | Wait (D-544 (4)) | E.1.6 Q-162 (PQ-118), table there | Pi setup; lap prompts |
| Q-196 PQ-502, D-580 scope | One person: test runs only, or delivery runs too | S | Answered (D-580); scope open | E.1.6 Q-196 (PQ-502), scope table there; PQ-502 table B.9 | Run procedure; D-534 report; `CLAUDE.md` wording PR |

Answered since draft 2 (D-574 to D-589). Each E.1 entry keeps its options and states the answer and the conditions it leaves.

| Id | Topic | Sev. | Answer | Decision | Entry |
|---|---|---|---|---|---|
| Q-164 PQ-104 | Booster restore after a trip | S | (b), with Ron's bench-check condition | D-589 | E.1.1 |
| Q-164 PQ-116 | Meaning of "district live" | S | (a) | D-589 | E.1.1 |
| Q-164 PQ-117 | Action on a dead district | S | (b) | D-589 | E.1.1 |
| Q-164 PQ-123 | District names | m | (a), confirming D-567 | D-589 | E.1.1 |
| Q-195 PQ-407 | Test oval boards at phase 1 | m | (b), against Ron's advice (a) | D-582 | E.1.1 |
| Q-163 PQ-103 | How "lined" reaches the CSB1 | S | (A), no route c | D-587 | E.1.2 |
| Q-163 PQ-115 | Occupancy to EX-RAIL | S | (a) | D-587 | E.1.2 |
| Q-166 PQ-120 | Signal heads at district edges | M | (b); fallback (a) only through a new card | D-581 | E.1.2 |
| Q-187 JQ-2 | Servo and Peco spring | S | (a) | D-579 | E.1.3 |
| Q-165 PQ-108, PQ-121 | IR drive, lamp rail | S, M | (a), (a); PQ-121 once the pull-down datasheet check passes | D-585 | E.1.3 |
| Q-165 PQ-110 = Q-183 PAQ-3 = JQ-9 | Where oval readers connect | M | (a), HSU (oval part; PAQ-3 and JQ-9 by this report's reading) | D-585 | E.1.3 |
| Q-189 JQ-11 to JQ-13 | Bench lot, direction, reader fields | M | JQ-11 (a); JQ-12 (b), against Ron's advice (a); JQ-13 (a) | D-584 | E.1.3 |
| Q-193 PQ-303 | Can-fall protection | S | (a) | D-583 | E.1.4 |
| Q-193 PQ-304 | Wall lift pinch | S | (a) | D-583 | E.1.4 |
| Q-197 PQ-306 | Unloading confirm at full size | M | (a), against Ron's advice (c) | D-574 | E.1.4 |
| Q-197 PQ-501, PQ-503, PQ-504 | E-stop display; work before first run; C49 order | M | (a), (a), (a); C49 merged (D-604) | D-574 | E.1.6 |
| Q-192 | Cirkitt loose-side hard limits | S | (a); #250 merged (D-603) | D-578 | E.1.7 |

Counts (computed): 29 open lines covering 22 cards: Q-187 open on the dashboard (JQ-1, JQ-3); 18 cards answered "Wait for stakeholder report" for every part or for the parts still listed (Q-164, Q-165, Q-189, Q-193 and Q-195 are partly answered); Q-129 and Q-131 answered "not yet"; and Q-196, answered (D-580) with its scope open. Of the 29 lines, 16 are S, 2 have a SAFETY and a MAJOR part, 10 are M and 1 is m. The 17 answered lines close Q-163, Q-166, Q-192 and Q-197 in full. Of the 26 cards in this register: 1 open, 18 Wait, 2 not yet and 5 answered (Q-196 with its scope to confirm). Draft 2 had 43 lines; splitting Q-187, Q-165 (PQ-108, PQ-121, KQ-1) and Q-189 into answered and open parts gives 46 (29 open, 17 answered).

**Since draft 3 (D-613 to D-624), outside the counts above.** Q-198 (SAFETY, riley316's Glacier Station unloader bench test, #173) was answered at 02:01 UTC 2026-12-23 (19:01 Vancouver 2026-12-22, UTC-7): 'yes but not connected to the pi' (D-616), a bench-only exception to the power ban. Ron's reading of the condition is item 3 under "Owner to confirm"; C.4.1 principle 6 and C.4.5 H-1 give the rules. The reply to riley316 was posted on #173 on the owner's ok at 02:35 UTC 2026-12-23 (19:35 Vancouver 2026-12-22, UTC-7) (issue comment 7976610564). The CROR owner questions Q1 to Q12 on #263 (section 5.5) are open and are not dashboard cards; E.3 item 17 lists those tagged SAFETY or MAJOR.

### E.3 Items deferred to after Phase 5 or to other tasks

These are recorded and not forgotten. They are not asked in this report because the owner placed them later, or because they wait on another task.

**Expansion (D-569).** These items have no options or advice in this report, so no expansion result is given for them here; each is checked under D-569 when it is asked. Items 2 (hut, machine and station links) and 3 (node supply rule) bear most on growth; the E.1 entries that feed them (Q-184 option (c), PQ-112, JQ-1 and PQ-406) have their expansion results in E.1.

1. **Huts and the shopping list (D-246).** The huts are acquired only after all of Ron's phases are complete; Ron then produces an updated shopping list with a confidence level for each item.
2. **Hut, machine and station links (Q-044, PQ-114; D-547).** CAN or RS-485 for the huts, and the links for machines and BOS stations. Deferred to after Phase 5; Ron re-asks with the node power and communication proposal. Q-184 option (c) and PQ-112 in this report feed it.
3. **Node supply rule (Q-132).** Whether D-403 and D-408 (one shared 12 V accessory supply for the turnout nodes) amend D-242 (every Arduino on its own supply), and whether hut 0 has its own supply. Deferred by the owner to after Phase 5, with a review of the track layout wiring diagrams; JQ-1 and PQ-406 in this report feed it.
4. **Certified plug-in products only (Q-130).** Deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7); it waits for Ron after Phase 5 with the supply register. GFCI is required for the full layout (D-451). Q-129 (GFCI grouping) and Q-131 (Pi supply), answered "not yet", are shown as open in E.1.1.
5. **Wall hatches (D-502, R-wall-hatch; Q-155, Q-156).** How the wellness room hatches are commanded, how they act on an obstruction and on power loss, proof of open and closed, and a test oval stand-in. A Claude research task; Q-155 and Q-156 are re-asked with its result. PAQ-8 (cables through the hatch frames) depends on it. The hatch positions, including hatch 1 under the grid 8 beam (PA-35), wait on joe-braun-FLOW's site measurements (D-600; A.5.6).
6. **Commissioning report for the full layout (D-534).** Installation and testing of everything on the full layout; written later, full layout only. PQ-301's key procedure and the run roles under D-580, with its scope (E.1.6), go into it.
7. **O&M manual (D-564).** Parts of Section B are written to be lifted into the train's O&M manual. That it is one manual for both layouts is listed under "Owner to confirm" at the start of this section.
8. **Glacier Station release links (D-535).** The unloader may run without its magnetic release links for testing; the design documents include them and they are installed before full-layout commissioning. D-616 (Q-198) allows its motor to run on the bench before the USB isolators are fitted, with nothing connected to the Pi (item 12; C.4.5 H-1).
9. **Wall backing and receptacles (D-542).** Not in the fit-out for now; if the walls close first, hatches and any wall-mounted screen need surface frames or opened boards, and receptacles need surface conduit.
10. **Thermal expansion of soldered track (D-541 (5)).** The owner asked for an evaluation of whether the block gaps take the movement (about 1.5 mm across a 6 m block at 15 degrees C, handbook value). Not done in item J; handed to the Cirkitt track work (gap G14).
11. **KITT LINK Wiring tab (Q-058, PR #127).** D-516 (02:57 UTC 2026-12-22 (19:57 Vancouver 2026-12-21, UTC-7)) ended core-user votes; #127 is authorised by the owner's yes (V-001) and waits on Ron's review and an approval at its head (D-516), now under D-605 (the owner's own approval for a SAFETY or MAJOR PR or one that touches `CLAUDE.md`, power, hardware actions or GitHub settings; Ron's otherwise), then Bassam II's queue (D-599). The dashboard card still showed "needs-vote" and the vote issue #151 was still open at the export; both are out of date. PQ-504 (a) set the order (D-574): C49 merged as #252 (D-604), and #127 follows and stays as D-537 set it (D-612).
12. **Power ban (Q-010, D-215, D-451).** Power returns only when the USB isolators are bought and fitted in line, each supply's 0 V is confirmed floating and the H6 checks are recorded (D-451, Ron's reading to confirm). Every option above that needs power waits for this. D-616 (Q-198) is the one bench-only exception: the Glacier Station unloader may run its motor on the bench with nothing connected to the Pi; Ron's reading of the condition is item 3 under "Owner to confirm".
13. **PR #97.** Kept open until after Phase 5 (D-537 (5)); D-612 leaves it as D-537 set it.
14. **Cirkitt track and wiring features.** Planned in Phases 3 and 4 and built after Phase 5 (D-341); the Q-178 parts 1 to 5 answers (D-541) feed them. Under D-612 (Ron's reading of the owner's words) the open Cirkitt work runs in parallel: follow-up PRs for mains identification and an ERC voltage-domain check (the #244 record), the C48 rebuild that replaces #249 (D-607), the #94 Test panel rework from main, the #96, #98 and #120 salvage into two PRs from main, and the Windows encoding fix for two link_admin tests (D-604). Each goes through Ron's review, an approval under D-605 and Bassam II's queue (D-599). By D-624 the C48 rebuild merged as #255 (D-621), the salvage as #260 (wiring data, D-620) and #257 (the regulator check, D-618), and the encoding fix as #259 (D-624); #96 and #98 are closed (D-617). Mains identification, the ERC voltage-domain check and the #94 rework have no merge recorded (B.5.4).
15. **Whether a GFCI has been fitted since the fault.** Hands-on task H-GFCI-check (Q-046 (b), D-319 (b)).
16. **JQ-7 meter checks and the Electrofrog modification on the laid turnouts.** Decided by D-567 (JQ-7 (a)); the hands-on work needs its own task and stays under the power ban (D-567, D-215).
17. **CROR signals (T-cror-signals, D-245; D-611).** A dedicated session works the CROR signals packet to done after the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) usage reset: the CROR 400-series summary, one light configuration per signal location, the aspect logic (stale or unknown = Stop, D-228; route locking), where it runs (D-320: aspects as DCC signal packets from the CSB1 to the turnout controller), then code and tests in small PRs. No power or hardware (D-215). The lamp driver (KQ-1, E.1.3) waits for this report, so pins and drivers stay open; installation follows the layouts. The work cites the CROR, version of January 28, 2025 (D-614, which amends D-245's 2022-2023 edition). #263 (MAJOR, docs), #264 (SAFETY, aspect model) and #265 (layout) are open and in review. Ron XXI's review (02:44 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7); review/cror-263-265-review-2026-12-23.md) asked for changes on all three and found the first Q1 premise wrong: the CROR has one-lamp short-mast forms of 431, 435 and 438, so the lamp count question is D-245's 27 lamps per turnout against D-396's 12, with each one-head signal needing an A plate (without one, its red reads 437 Stop and Proceed instead of 439 Stop). Q9 (SAFETY): D-581 (b) cannot be met with a signal on every turnout leg (on the oval all four facing signals lead into a booster district); the options are a second DCC-presence input per controller (UNVERIFIED) or EX-RAIL proving the far district from D-440's CSB1-side district detectors. The owner questions are Q1 to Q12 in #263 section 5.5 (head 2579c94); each also offers "Wait for stakeholder report" (D-526). Open, and not dashboard cards; those tagged SAFETY or MAJOR:
   - Q1 (MAJOR). Lamps per location: 27 per turnout as D-245 is worded, or D-396's 12 with an A plate on each one-head signal; #263 proposes it go to this report with KQ-1.
   - Q2 (MAJOR). The Diverging family: Slow aspects with no DV plate, fixed DV plates, or a lit DV marker under rule 404.
   - Q5 (SAFETY). 30 s after a cleared signal drops before its route may be released by time alone.
   - Q6 (SAFETY). Every signal shows 439 until the sensors are commissioned; lamps fitted before then only once D-215 is met, J-1's keep-alive relay is built and bench checks pass, with the owner's yes.
   - Q7 (SAFETY). During supervised drives and laps (D-317, D-315) every signal on the route shows 439, or something else such as dark; no option may show a proceed aspect on typed checks.
   - Q8 (SAFETY). Reservations held when the Pi goes offline stay held until a person releases them.
   - Q9 (SAFETY). D-581 (b) on a layout with more than one district: (a) a second DCC-presence input per controller (UNVERIFIED), (b) EX-RAIL with D-440's CSB1-side district detectors, or another answer.
   - Q10 (MAJOR). Block signals between turnouts, the wye, the reversing section and rule 440 designed with the full-layout track plan; block signals cannot go on the turnout Megas' plain pins, which conflicts with D-305 as worded.
   - Q11 (SAFETY). Turnouts another controller leads over: EX-RAIL's reservation alone, or also a refusal of throws at that turnout's controller.
   - Q12 (SAFETY). The controller refuses an aspect whose speed does not fit the location's routes, and 438 where no special instruction names the signal.
18. **Costs and spending (D-596).** Ron tracks approved purchases, conditional costs and actual spending in `finances.md` on the coordination branch and mirrors it to the dashboard's "Parts and costs". The costs in this section are estimates from the records cited at each entry; a purchase that follows from an answer is added to `finances.md` when it is decided.
19. **Scheduled, randomised train runs on the full-size layout (D-615).** A future task, not started; the owner's words: 'Don't start this. This can be done later.' What the owner wants: (1) automated runs on random routes that make sense as train routes and change every day, never the same paths in the same order; (2) schedules with settings, the owner's examples: noon daily, 20:00 UTC (12:00 Vancouver, UTC-7), all trains start with bells and sounds for one minute, run silent for the rest of the hour, then return to a reasonable resting spot (a train pulls into a siding if one is free); 15:00 UTC (08:00 Vancouver, UTC-7) in the morning; an evening default with one minute of sound; a Friday mode with lights and sounds after 22:30 UTC Friday (15:30 Vancouver, UTC-7); a run-for-8-hours mode; (3) sound modes: full sound, engine only, bells and lights, and others, with a default the owner chooses; (4) geography: named points on the full-size layout (beer loading at Creston, unloading at Vancouver); each railway on its own lines (BC Rail on BCR or CN lines); beer trains as leased units with CP flat cars; a VIA Rail passenger consist later. Bounds named in the row: the power ban (D-215, D-451), the live-run rules (D-481, D-580, D-518 supervised runs), D-228 (the CSB1 is the only turnout and track-power authority) and the CROR signal work (D-611, D-614). Not started until the owner says.

