# System review (Phase 5)

Started 2026-12-19 with the protection study (item 1, pulled forward for Q-011). Order of work:

1. **Power and protection**, first, after the 120 V fault: supplies, grounding, GFCI, isolation between CSB1, Pi and Mega, fusing, the track power stop, what is certified. Inputs: H2, Q-010 to Q-012, PR #147.
2. **Communications**: USB, I2C, RS-485, the CAN proposals (Q-024), DCC.
3. **The beer chain**: order (RFID, KITT LINK), fridge, elevator, train, lift, delivery.
4. **The full-size layout** (about 170 ft): wiring, inventory, ordering, power districts, detection, huts.
5. **KITT LINK** as the tool for development, testing, operation and design, with Cirkitt.

Method: run Cirkitt's build, checks and ERC entry points (`cirkitt_build`, `cirkitt_checks`,
`cirkitt_erc`) headless against the wiring model, raise findings with the Cirkitt contributor, and
write each consideration here with its reason, cost and the decision needed.

## Protection study for Q-011 (2026-12-19)

Packet: `family/R-protection-study.md`. Engineering reasoning from the recorded facts (D-206, Q-041,
H2, H6) and product listings read 2026-12-19. Nothing here is verified on hardware. No code or
standard is cited for an installation requirement: the province and the code edition are not
recorded (owner question 1 in `POWER.md` on `feature/control-enclosure`).

### What the fault shows

- Source: 120 V on probably one rail, from the power contact of the vacuum's wand or brush head (D-206).
- Damage needs a return path. The CSB1's barrel jack was unplugged, so its only connections were the
  rails and the USB cable to the Pi. Ron's reading (H2, not verified): rail, CSB1 track output, CSB1
  circuitry, USB 0 V, Pi, HDMI shield, display's earthed cord (if 3-prong), building earth, back to
  the source. The CSB1 burned where the current entered; the Pi was in the path.
- So two separate things went wrong: a mains source reached the rail, and the low-voltage system
  gave that source a path to earth. Each option below acts on one of these.
- People: a rail at 120 V is a shock hazard to anyone touching it and something earthed, whatever the
  layout's wiring. Only a device on the source's own outlet limits that (a Class A GFCI trips at 4 to
  6 mA to earth, `POWER.md` [G1, G2]).

### Options compared

| # | Option | In the D-206 fault | In normal operation | Parts and price ($CAD, listings read 2026-12-19) | Limits |
|---|---|---|---|---|---|
| 1 | GFCI on the outlet any mains tool used near the layout plugs into (cleaning tools first) | Probably trips, because the current returned through earth, not the neutral. If that outlet was already GFCI and did not trip, the return path was not earth and this reading is wrong (Q-046 b) | Protects people from any plugged-in tool that leaks to earth | Plug-in GFCI adapter: Southwire Shock Shield single outlet, Home Depot Canada 1001012526, 26.99, listed "UL/CSA"; Leviton 20 A GFCI plug, 1001898916, 45.98. Certification mark to confirm on the package | Covers only tools plugged through it. Damage can start before it trips. A battery tool needs none |
| 2 | GFCI on the layout's own outlet (the power bar) | No effect: the source was not on this outlet (H2) | Protects against a leak in the bar, a supply or a cord on the layout side | Same adapters, 26.99 to 45.98; a GFCI receptacle instead is mains work for an electrician | Several switch-mode supplies on one GFCI add leakage and may cause nuisance trips (not quantified) |
| 3 | USB isolators on CSB1 to Pi and Pi to Mega, with floating (not earthed) supplies on the CSB1 and the Mega | Removes the path through the Pi and the display. With the CSB1 floating, the current would have been limited to leakage; the Pi and display would have been outside the path. Whether the CSB1 itself survives is not established | Stops a track-side fault or ground difference from reaching the Pi and the Mega; breaks ground loops | Adafruit 2107 (ADuM3160, low and full speed USB, 100 mA on the isolated side): $34.95 USD at adafruit.com; DigiKey Canada $50.92 CAD (0 in stock on the listing read). Two needed: about $102 CAD. ADuM3160 rating 2,500 V rms for 1 minute (UL 1577); ADuM4160 is the 5,000 V rms part. Working voltage 560 or 645 V peak by datasheet revision; 120 V rms is 170 V peak | Equipment isolation, not a certified barrier for people. Full speed only: the CSB1's CH340 and the Mega's 16U2 are full speed devices (to confirm on the replacement boards). The CSB1's USB current draw when barrel-powered is not known; the isolated side gives 100 mA. Works only if nothing else ties the track side to the Pi or to earth (see open facts) |
| 4a | Fuse or DCC circuit breaker in each track feeder | The fault current went through the feeder. A fast fuse sized for track current might have blown; whether before the CSB1 was damaged is not calculated | Protects feeder wiring if the CSB1's own current limit fails | Inline blade fuse holder and fuse; price not searched (small). Sizing goes with `G-certified-psu` | Does not stop a source with a high-resistance path; does nothing for people |
| 4b | TVS diode across the CSB1 track output | A TVS clamps short spikes. Against sustained 120 V AC it conducts every half cycle and fails, usually short; with a fuse ahead of it, it acts as a crowbar that blows the fuse. Not designed, not verified | Absorbs switching spikes | Not priced | DCC-EX documentation found says nothing about TVS on track outputs. Not proposed without a design and a bench test |
| 4c | Disconnect the track feeders from the CSB1 before cleaning (a plug-in feeder connector at the CSB1 terminal) | Takes the CSB1 and everything behind it out of the path: the rails float alone | Also lets the track be isolated for inspection (`docs/SAFETY.md:12`, independently isolatable circuits) | Two-pole pluggable terminal or connector; small | Procedure-based. The TRACK POWER STOP in `POWER.md` (in the CSB1's DC input lead) does not do this: it cuts the supply but leaves the rails on the CSB1 outputs |
| 5 | Procedure alone (D-208: vacuum gone, unplug everything when vacuuming) | Removes the known source | Relies on people every time; covers only cleaning | None | Does not cover another source (a different tool, a lamp cord, a spill) |

### Ron's reading

The fault had two causes, so one device does not cover it. The lowest-cost set that acts on both:
option 1 for people (or battery-only cleaning tools), option 3 with floating supplies for the
equipment, and option 4c added to the D-208 cleaning rule. Option 4a is cheap and goes with the
supply shortlist. Option 2 is useful for the bar itself but did not apply to D-206. Rough parts cost
for 1, 3 and 4c: about 130 to 160 $CAD before tax, plus the supplies already planned under
`G-certified-psu`. Not verified on hardware; prices are listings, not quotes.

### Open facts that change the answer

1. Q-046 (a) and (b): whether the vacuum was on mains, and whether a GFCI outlet has been added.
2. H6: is the HDMI display's cord 3-prong? If not, the return path in H2 is wrong and needs another look.
3. Replacement CSB1 and Mega supplies (`G-certified-psu`, Q-012): Class I or Class II, and is DC 0 V tied to earth? Option 3 needs both floating.
4. The replacement CSB1's USB current draw when powered from its barrel jack (100 mA limit on the isolated side). H3, Q-047.
5. Anything else that ties the track side to the Pi bypasses option 3: the beer elevator on Pi GPIO (Q-053, `feature/bos-1`), the BOS-1 station powered from Pi USB, a servo board on the CSB1's I2C (PR #147) if anything on it also reaches the Pi. The NCE BD20 senses the feeder through a coil, so it adds no connection (to confirm).
6. Province and building: who may install a GFCI receptacle, and whether the office outlets are already GFCI.

### Decision asked (Q-011)

(A) Options 1, 3 and 4c, with floating supplies. (B) A plus option 2 on the layout bar. (C)
Procedure only (D-208). (D) Something else. Under D-215, power returns only after this is decided
and the H6 checks pass; the chosen hardware would be fitted before the first power-on.

## Early note: who commands a CAN turnout node (Q-042, 2026-12-19)

Written for the owner's request "elaborate on risk and mitigation and reliability concerns".
Engineering reasoning, not verified on hardware; nothing here checks what the flashed CSB1 firmware
supports.

**Option A: the CSB1 stays the only authority.** Turnout commands start in EX-RAIL on the CSB1 and
reach the node either as DCC accessory packets on the track bus (the PR #121 approach, decoded in the
hut) or through a CSB1-side bridge onto CAN. CAN then carries feedback: point position, IR foul
state, node health.
- Risks: the CSB1 needs the foul and point-position state before it throws, so a feedback path to it
  is required; whether EX-RAIL can take that feedback over CAN directly is not verified (through the
  Mega, as today, it can). If the CSB1 is down, no turnout moves; trains also stop, so the layout
  stays consistent.
- Mitigation: each node also refuses locally (IR not clear, point position unknown, power-up) as a
  second layer; the DCC accessory path is established technology.

**Option B: a node or the Pi may command a turnout.**
- Risks: more than one authority. A node or a Pi service could throw a turnout under a moving train
  or into a route the CSB1 has locked, because the CSB1 does not know. The Pi has no real-time
  guarantees and can crash mid-route. CAN frames carry no sender authentication, so one faulty node
  can command another. Harder to answer "who moved it". It reverses D-001 and the dry-run default for
  Pi services.
- Mitigation, if chosen: a node moves only with a route lock issued by the CSB1, holds position when
  the CSB1 heartbeat stops, enforces IR and occupancy locally (so each node needs occupancy data),
  logs every move. With those in place, B behaves like A with more parts.

**CAN reliability, either option.**
- Strengths: differential pair, CRC and error counters, automatic retransmission, and a node that
  keeps failing takes itself off the bus (bus-off).
- Weak points: one shared bus, so a transceiver stuck dominant stops all nodes; termination (120 ohm
  at both ends), stub length and bit rate must suit the run (about 52 m for 170 ft is within normal
  limits at 125 to 250 kbit/s); twisted pair kept apart from DCC track feeders.
- After the 120 V fault: a bus that reaches every hut also connects the grounds of every hut. A stray
  voltage on one node can travel the bus. Use isolated CAN transceivers and per-node supplies.
- Behaviour on loss of communication: a node holds position and never moves on its own; signals show
  Stop; nothing moves at power-up.
- Many nodes means firmware versions to track and update; record the version each node reports.

**Ron's recommendation:** Option A, with commands over DCC accessory packets from the CSB1, CAN for
feedback and health, local refusal in every node, and isolated transceivers. Owner decides (Q-042).

**Does option A work at full-layout scale (about 170 ft)? (owner, 2026-12-19)**
- Commands: yes. DCC accessory addressing covers about 2,000 addresses, far beyond the turnout
  count; turnout commands are rare, so they use little DCC bandwidth; a longer layout gets power
  districts with boosters, which repeat the CSB1's DCC signal, so the authority stays with the CSB1.
  This is how large DCC layouts are normally run.
- Feedback needs design: the CSB1 must know each turnout's IR and position state before it throws.
  On the test table that comes through the Mega; at scale every hut needs a path (CAN or RS-485,
  Q-044) into a gateway the CSB1 reads. That gateway is the main open design item.
- EX-RAIL size: one CSB1 holds all routes and locking logic. How large a script it holds is not
  verified. Hut-local refusals (IR fouled, route locked, power-up) keep the safety checks working
  even with simple central logic.
- Single point of failure: if the CSB1 stops, everything stops. That is the safe direction, and the
  layout already depends on the CSB1 for track power.
- To check in Phase 5: the feedback gateway design, EX-RAIL memory on the CSB1, booster and district
  count.

## Power and protection (Phase 5, step 1)

Basis: draft by workflow wf_181aeed0-abd (Ron X), corrected by Ron XI on 2026-12-21, main 8ba3993.

This is a paper review. Nothing is built, bought or powered (D-215). Five area readers read the sources on 2026-12-20 and 2026-12-21 UTC: the coordination worktree; main at 70f5e07; PRs #143 (b029ec3), #147 (5def1ed), #160 (a6d956c), #189 (681375a) and #196 (7557c20); and issues #153, #172 and #173. PR #193 (f984900) was added at correction, and only its docs/turnout-clearance-sensors.md:220 was read. Main moved from 70f5e07 to 8ba3993 (PR #200, D-429) after the area pass; that merge changes none of the main files cited here (`git diff --stat 70f5e07 8ba3993`). The PR heads above were re-read on 2026-12-21 and are unchanged. decisions.md and handoff/ron.md line numbers are at coordination 3aeff2d; D-428 and D-429 moved the later decisions.md rows down two lines since the draft. Each finding is labelled either "verified (read 2026-12-21)", meaning its citations were re-read on 2026-12-21 by the check or by Ron XI, or "read in the area pass, not re-read". A part of a finding marked unverified stays unverified under either label. A second correction pass on 2026-12-21 re-read the 13 findings that the first pass left at the second label (P5-27, P5-32 to P5-35, P5-39, P5-40, P5-42, P5-43, P5-48, P5-50, P5-51, P5-54) and the Raspberry Pi 27 W product page, so every finding now has the first label. Severity levels are SAFETY, MAJOR and MINOR. D-001 applies throughout: a protection, rating or state that is not recorded counts as absent or unsafe. Money is in CAD.

### Summary

As decided, mains power enters through two GFCIs: one on the outlet used by mains cleaning tools (D-327 item 1) and one on the layout's switched power bar (D-331). Neither is recorded as fitted (D-319 (b), H-GFCI-check). Every board has its own certified plug-in supply, and USB is used for data only (D-242, D-333). The CSB1 and Mega DC supplies float (D-327). The Pi reaches the CSB1, the hut 0 Mega and the CAN gateway only through USB isolators. It reaches the turnout nodes through an isolated CAN island (ISO1042 at each node, SH-C30G gateway; D-327, D-400, D-408). The CSB1 is the sole authority for track power (D-001), with a BD20 on the red feeder of each block (D-213); the track lift relay may only cut what the CSB1 already supplies (D-257). A district counts as live only on fresh DCC proof from a tap upstream of the BD20s (D-395, D-412). Each Rev H machine runs from its own 24 V supply and links to the Pi only through J5 (D-333). On paper, every decided path from a rail to the Pi crosses at least one barrier. None of these barriers protects people: a rail at 120 V is a shock hazard to anyone touching it and something earthed, whatever the layout's wiring; only a GFCI on the source's own outlet limits that; and the ADuM3160 is equipment isolation, not a certified barrier for people (system-review.md:31-33, :41).

The main gaps are these:
- D-215 does not require the protection to be fitted before power returns, and no first power-on procedure exists. H2 is not closed, and H6 holds layout power until it is (family/H6-check-connected-equipment.md:4).
- Most supplies are not chosen and not ordered. None except the GST40A12 has been checked for class, floating output or leakage.
- The 12 V accessory supply on the order list is below the worst-case load.
- After a trip, a Pi loss, a stop-switch release or a CSB1 hang, track power can come back with stored loco speeds, or DC can be left on the rails.
- Open PRs #147, #189 and #196 document wiring that joins track 0 V or the Pi header to other domains.
- The fridge compressor's mains and refrigerant handling (D-377) is not stated, and the owner-login reply on #153 states a GFCI that is not fitted (P5-11).
- Several fail-safe parts of the turnout node are not yet in the drawing or the BOM: the loop-back test, frog polarity on contact loss, the keep-alive switches and district presence detection.

### Supplies and power domains

| Supply or domain | Feeds | Source | Protection | DC 0 V to earth | Status | Evidence |
|---|---|---|---|---|---|---|
| Cleaning-tool outlet | Mains cleaning tools | Wall outlet | GFCI (D-327 item 1) | Earthed mains | Decided; not bought; whether a GFCI is fitted today is unverified (D-319, H-GFCI-check) | decisions.md:237 (D-327), :240 (D-319) |
| Layout switched power bar | Every layout plug-in supply, Pi, display | Wall outlet | GFCI outlet or adapter (D-331); bar breaker not chosen | Earthed mains | Decided; not bought; load list open (PQ-3) | decisions.md:233 (D-331) |
| CSB1 command station DC | CSB1 logic and outputs A and B | Certified plug-in supply, not chosen | CSB1 software trip (MAX_CURRENT, default about 5 A); DRV8874 hardware trip (6 A minimum, 10 A typical) | Floating required (D-327) | Open; old 12 V psu_csb1 unverified | main hardware/parts/ex-csb1.toml:20, :22; main docs/full-size-layout.md:47-48; main hardware/wiring/inventory.toml:253-267; decisions.md:237 |
| CSB1 booster DC | Booster outputs (districts) | Own certified supply, not chosen | As above; RailSync input through TLP2361 | Floating required | Open | main hardware/parts/ex-csb1.toml:135; review/turnout-interlock-2026-12-21.md:113 |
| Track districts | Rails, feeders, BD20 loops, frog feeds, node DCC taps | CSB1 outputs | CSB1 trips; feeder connector unplugged before cleaning (D-327 item 3) | Floats with its CSB1 supply | Principle decided; district layout open (PQ-6) | decisions.md:237; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:260 |
| CSB1 USB logic | CSB1 ESP32 when DC is cut | Pi USB through ADuM3160 | Isolator 2500 V rms; isolated side 100 mA | Isolated | Isolator not ordered; CSB1 USB draw unverified | system-review.md:41; main hardware/parts/ex-csb1.toml:21 |
| 12 V accessory | Turnout nodes T1 to T4 | GST40A12-P1J, 40 W (BOM, order list) | Hiccup at 105 to 150 %; one inline fuse per node on the diagram, not on the BOM | Floating per datasheet ("-V not connected to AC FG") | Decided (D-403); undersized (P5-17) | review/node-tc-bom-4-turnouts-2026-12-21.md:43; review/test-track-order-list-2026-12-21.md:21; turnout-wiring.html:202; decisions.md:200; GST40A-SPEC 2026-04-03, https://www.meanwell.com/Upload/PDF/GST40A/GST40A-SPEC.PDF, read 2026-12-21 by the check |
| Node 5 V logic | Mega, MCP2515, 6N137 output side, IR, contacts | OKI-78SR-5/1.5 per node, from 12 V | Node fuse only | Shared four-node 0 V group | In BOM | review/node-tc-bom-4-turnouts-2026-12-21.md:25; turnout-wiring.html:135, :203 |
| Node servo, lamp and coil 5 V | Servo, lamp rail, frog-enable coil through keep-alive | Separate buck regulator per node (diagram open point) | Keep-alive switch (2N7000 in BOM) | Node group | Not in BOM | turnout-wiring.html:135, :246-248; review/node-tc-bom-4-turnouts-2026-12-21.md:28 |
| Reader 5 V | PN532 readers | Per-node buck (diagram), or one 2 A supply (RFID BOM, order list) | None stated | Node group, or a separate adapter | Inconsistent | turnout-wiring.html:136, :225; review/rfid-bom-test-oval-2026-12-21.md:22; review/test-track-order-list-2026-12-21.md:54 |
| CAN island | ISO1042 bus side, Cat5e, SH-C30G isolated side | R1SX-0505 per node; gateway from Pi USB | ISO1042 VIOWM 1060 Vrms; R1SX and SH-C30G not rated | No reference (bleed open) | Decided (D-397, D-400); bleed and terminators open | review/nano-node-lamps-i2c-can-2026-12-21.md:192; decisions.md:194, :197 |
| Hut 0 Mega | Hut 0 Mega, BD20 output reads | psu_mega, planned, barrel 7 to 12 V | ADuM3160 to Pi | Floating required | Open; not chosen | main hardware/wiring/inventory.toml:270-287; system-review.md:41 |
| EPICAC lamps, BD20 light 1 | EPICAC LEDs; light 1 | psu_acc 5 V (planned); light 1 from the psu_mega supply (block-lights.md:161-171) | None stated | Floating required; psu_acc ground joins the Arduino's ground | Open; not chosen | main hardware/wiring/inventory.toml:289-300 (:298); main docs/block-lights.md:161-171 |
| Pi | Pi 5, three USB isolators, hub | Official 27 W (new), or old CanaKit unit (D-401) | 5 A supply; 1.6 A shared across USB | Plug "US (Type A)", two-pin by convention (unverified); earthed through HDMI if the display cord is 3-prong | Open (PQ-4) | main hardware/parts/raspberry-pi-5.toml:21; decisions.md:198; system-review.md:26-27 |
| Display | Pi display | Mains | None stated | Cord type unknown (H6) | Unverified | family/H6-check-connected-equipment.md:22; system-review.md:59 |
| Powered USB hub | J5 adapters, BOS-1, receiver | Own supply, not chosen | None stated | Unknown; must not back-feed VBUS | Open | review/issue159-usb-hub-2026-12-20.md:13-15 |
| Rev H 24 V (four: elevator, fridge, unloader pusher, basket lift) | Rev H board and stepper | Certified 24 V, "model to be confirmed by the owner" | F1 Littelfuse 0452003, 3 A slow-blow | Floating not stated | Open; basket lift supply waits for the #173 review (D-427) | PR #160 a6d956c README.md:19, :30, :67; decisions.md:224 |
| BOS-1 5 V | Reader, ring, buzzer (v1 ESP32 still on Pi USB) | Own 5 V adapter | None stated | Unknown | Bench only until v1.2 (D-311) | decisions.md:253; PR #189 681375a firmware/bos1/main.py:11 |
| Fridge compressor 120 V | Donor compressor | Unnamed plug-in relay box on mains | GFCI outlet not chosen; starter and overload not stated | Earthed cord not stated | Open; D-377 condition not met | decisions.md:174; #153 riley316 03:24 UTC 2026-12-21 |
| Track lift | Lift board and interlock relay | psu_lift (inventory) | Relay in series with CSB1 output (D-257) | Unknown | Open (Q-044) | main hardware/wiring/inventory.toml:792-805; decisions.md:112 |

### Findings

**P5-1 (SAFETY). D-215 does not require the D-327 and D-331 protection to be fitted, and no first power-on procedure exists.** D-327 records only as "Ron's reading, to confirm with the owner" that the option A parts are fitted before the first power-on, and no confirmation is recorded. Main CLAUDE.md and docs/SAFETY.md name H6 as the only open condition. Read literally, D-215 could be recorded as met with no GFCI, no isolator and no supply checked for floating output. No document sets the power-up order or the first power-on checks. Those checks are spread across D-331 (GFCI test), D-327 (floating supplies), lap-test.md:252-256 (CSB1 reset check), the coin test, D-323 (T3/T4 position) and D-307 (roster locos only). H6 also holds powering anything on the layout until H2 is settled (family/H6-check-connected-equipment.md:4). H2 is open (family/H2-find-120v-fault.md:3), and the D-327 design rests on Ron's unverified return-path reading through the display's earthed cord (system-review.md:25-28); if the display cord is not 3-prong, that reading "is wrong and needs another look" (system-review.md:59). Evidence: decisions.md:85 (D-215), :232 (D-327), :228 (D-331), :236 (D-323); handoff/ron.md:43, :200; origin/main CLAUDE.md:122-129; docs/SAFETY.md:42-48; docs/lap-test.md:252-256; system-review.md:69. Verified (read 2026-12-21). Action: PQ-1. Until it is answered, Ron treats fitting and checking, the display cord check and a settled H2 return path as preconditions recorded beside H6, and writes the first power-on procedure in the checklist below as an owner-approved PR.

**P5-2 (SAFETY). The test oval's stop may not reset the CSB1, so releasing it can restore stored speeds.** The only stop on the test oval that does not depend on the Pi is the hand on the track power cut ("Your hand on the track power cut is the stop", main docs/supervised-drive.md:203-204; also :95-96), and its physical form is not defined on main. CLAUDE.md:53-54 and SAFETY.md:63 say only that one person and no e-stop are allowed on the test track. The planned TRACK POWER STOP is a latching switch in the CSB1 DC lead (feature/control-enclosure e4b7fd5 hardware/3d/control-enclosure/POWER.md:58-61). USB powers the CSB1 board but not its outputs (ex-csb1.toml:21), and the CSB1 keeps stored speeds through a track power cut (supervised-drive.md:95-96, :212-221). If the logic stays up on USB through the isolator, releasing the stop restores power at every stored speed. The drill's safeguard needs a live Pi. Verified (read 2026-12-21). Action: bench check at the first CSB1 power-on, with the isolator connected: cut DC and record whether the CSB1 restarts (banner and `<p0>`). Design the stop so that releasing it cannot restore stored speeds, either by not using USB VBUS on the device side or by having the stop force a restart. Write a Pi-down restore rule into the drill. See PQ-8.

**P5-3 (SAFETY). After a trip, the CSB1 re-powers the district by itself and trains resume at their stored speed.** On overload the CSB1 retries with pauses growing from 40 ms to 10 s, and re-powers a hard short every 10 s. Restored power restarts a train at its stored speed. The saved roster entry for 645 shows CV122=3 (possibly JMRI defaults, main docs/safe-start-design.md:117-119); treat "remember current speed" as on under D-001 until it is read from the decoder. Only the supervised lap script cancels after 5 s. Each retry pulse may produce enough DCC edges for the D-412 dynamic read to report a shorted district as live for a short time (inference, unverified; bench check). Evidence: main docs/lap-test.md:118-127, :424-426, :431; decisions.md:340 (M-15); review/dcc-feed-to-nodes-2026-12-21.md:21, :34; review/turnout-interlock-2026-12-21.md:475. Verified (read 2026-12-21) for the destroyed CSB1's firmware; the replacement's version is unknown (H3). Action: an EX-RAIL ONOVERLOAD handler sets every loco in the district to speed 0 before power can return. Add a continuous-DCC delay to district-live proof in node firmware and Pi occupancy logic, sized longer than the CSB1 retry-on time. Bench-check whether auto-retry can be disabled, and whether a retry pulse passes the dynamic read. Turn off 645's CV122 (M-15). See PQ-7.

**P5-4 (SAFETY). When the Pi stops, nothing on the CSB1 stops a driven loco or clears a lined latch.** A Pi power loss, kernel hang, pulled USB lead or killed drive and guardian leaves the loco at its last speed (up to step 24 for 6313, step 60 for 645). The 2026-12-11 acceptance of this gap appears only in docs/supervised-drive.md:192-210, not in decisions.md. D-400 requires the CSB1 lined latch to expire on its own, but family/T-turnout-confirmation.md:26-32 (checkpoint 2026-12-19) has no expiry. Evidence also: decisions.md:197 (D-400), :285 (D-249); review/can-pi-gateway-2026-12-21.md:137-140. Verified (read 2026-12-21). Action: add the D-400 EX-RAIL latch expiry to T-turnout-confirmation step 2, timed from the shortest approach to a turnout, with a Pi refresh faster than the expiry. Check that a sequence can clear a latch set by serial `</ LATCH>`. Propose the same expiry as a CSB1-side "Pi alive" stop for driven locos (PQ-8).

**P5-5 (SAFETY). A steady DC level on a district would drive any loco with analog conversion on, past every software stop.** TrackManager has DC and DCX modes. The booster's EXRAIL script sets and powers its outputs through ONRAILSYNCON and ONRAILSYNCOFF (review/turnout-interlock-2026-12-21.md:57, :279), so the booster's response to RailSync loss depends on the ONRAILSYNCOFF handler that KITT writes, which must POWEROFF. The output state with that handler missing, or when a command station's or booster's ESP32 hangs, is undocumented. The D-412 read treats a steady level as a dead district, which turns signals red but does not stop a loco. The CV29 values saved from DecoderPro have bit 2 on for 645 (46) and 6313 (38) (main docs/safe-start-design.md:120-131). M-15 approves 34 for 6313, which is not yet written (decisions.md:340). Nothing is recorded for 3176 or 688. Evidence also: review/turnout-interlock-2026-12-21.md:57-58, :460; review/dcc-feed-to-nodes-2026-12-21.md:34. Verified (read 2026-12-21) for the CV records and the handler mechanism; the output state on a hang or with the handler missing is unverified. Action: PQ-9. At the first decoder programming, read CV29 on every roster loco and clear bit 2. Add the ONRAILSYNCOFF handler content to the booster bench check. On the bench, remove RailSync from a booster and hang a command station, and record the output state.

**P5-6 (SAFETY). Open PR #147 joins the CSB1 0 V to a Pi-powered Mega with no isolator.** installation.md puts the servo driver and MCP23017 on the command station's I2C bus. It powers the Mega, shield and BD20 V+ from Pi USB, calls the isolators "Recommended", and joins all 0 V returns at one common point. That joins rail, CSB1 0 V, Mega GND and the Pi, which is the H2 fault path. On this arrangement, a raw `<T id 1>` or `<a>` from a throttle bypasses the EX-RAIL IR check (PR #193 f984900 docs/turnout-clearance-sensors.md:220). #147 also records a GFCI as "Added after 2026-12-15" (unknown under D-319 b), gives the cause of the 120 V as "unknown" (D-206 and D-319 record it), and documents the turnout arrangement that D-408 has replaced. Evidence: PR #147 5def1ed docs/om/installation.md:19, :79-80, :128-140; docs/om/products.md:12-19; docs/om/incident-2026-12-15.md; system-review.md:25-28, :62; decisions.md:76, :122 (D-267), :232, :240, :293. Verified (read 2026-12-21). Action: do not merge #147 as written. Ron drafts a note asking BD-FLOW to replace the power and turnout sections with the D-408 design: own supplies, isolators required, floating domains, no common point joining the CSB1 0 V to anything, and the incident page corrected to D-206, D-319 and D-327. Posting the note needs the owner's yes.

**P5-7 (SAFETY). PR #147 wires the test-oval BD20s at one turn (8 mA), and the wheelset plan depends on four turns (1.9 mA).** At one turn, a lone tail truck at 12 V reads CLEAR, and at 16 V the margin is 1.21:1, against the 2:1 working margin. Evidence: PR #147 installation.md:60-61; main hardware/parts/nce-bd20.toml:12-13; review/wheelset-3k3-plan-2026-12-21.md:9, :118; decisions.md:182-183 (D-385, D-386). Verified (read 2026-12-21). Action: set 4 turns as the design value on every 5 A output. Ask BD-FLOW to revise #147 and the BD20 bench test. Record the turn count per block in occupancy.toml and Cirkitt.

**P5-8 (SAFETY). The test-oval turnouts have no feeders of their own.** #147 feeds each turnout only through joiners from its curve block. If a joiner opens, a loco standing on the turnout draws nothing through the BD20 and the block reads CLEAR. District-live proof covers the bus, not each rail section. Evidence: PR #147 installation.md:45-46, :56; main docs/full-size-layout.md:73-74; review/turnout-interlock-2026-12-21.md:485. Verified (read 2026-12-21). Action: feed each turnout's stock rails from its block, red on the detected side of that block's BD20. Add a per-section continuity check (a coin or loco on each section reads OCCUPIED) to docs/commissioning.md.

**P5-9 (SAFETY). Nothing stops someone plugging USB into a turnout Mega on the layout.** Each KS0002 has a USB-B port. A lead from the Pi or a PC joins the whole four-node 0 V group to that host with no barrier. Because diagram row 4 feeds the Mega's 5 V pin, T1 is on, so the lead also puts the host's VBUS in parallel with the node regulator. No document says how installed Megas are flashed. Evidence: turnout-wiring.html:204; origin/main hardware/parts/arduino-mega-2560.toml:27; review/turnout-interlock-2026-12-21.md:137, :166; decisions.md:122, :237. Verified (read 2026-12-21); KS0002 T1 behaviour unverified. Action: write into the build drawing and commissioning: no USB to a turnout Mega while it is connected to 12 V, the DCC tap, the frog feed or CAN, unless through an isolator, and never straight from the Pi. See PQ-11.

**P5-10 (SAFETY). The keep-alive switch part (2N7000) cannot switch the servo rail or a high-side lamp rail.** The BOM and order list use 2N7000 for keep-alive and lamp-rail switching. The servo draws up to about 1 A at stall, and the lamp rail is switched on the high side at 5 V. A 2N7000 is an N-channel part rated about 200 mA (published figure, not read today), and it cannot fully turn on as a 5 V high-side switch from a 5 V gate. The keep-alive is D-329 layer 4 and D-397(2). Evidence: review/node-tc-bom-4-turnouts-2026-12-21.md:28; review/test-track-order-list-2026-12-21.md:16; turnout-wiring.html:224, :246, :248; review/nano-node-lamps-i2c-can-2026-12-21.md:160. Verified (read 2026-12-21) for the repo citations; the 2N7000 rating is unverified. Action: specify logic-level P-MOSFET high-side or integrated load switches for the servo and lamp rails, rated well above the stall current, held off by a pull-up when the keep-alive signal is absent. Keep the 2N7000 for the frog-enable coil only (about 106 mA). Bench-test each switch failed short and failed open. Correct BOM line 9 and the order list.

**P5-11 (SAFETY). Fridge: the D-377 condition is not met, the relay box is unspecified and the refrigerant is unknown.** #172 says only "a small compressor loop moved uncut from a donor unit. Unit not chosen." On #153, riley316 switches the 120 V compressor through an unnamed plug-in relay box and puts a 5 V fan inside the cold box. Household units of this size commonly use R600a, which is flammable (Q-102). Under D-001, an unknown refrigerant counts as flammable. The owner-login reply on #153 at 03:35 UTC 2026-12-21 (drafted in review/issue153-revh-reuse-reply-draft-2026-12-21.md:13) contains two statements that need correction on #153:
- "the layout's mains are GFCI protected (D-331)" is in the present tense. No GFCI is fitted or confirmed (D-319 (b), H-GFCI-check, D-327), and riley316 may rely on a GFCI that does not exist.
- "the mains and refrigerant work stays as the owner decided" leaves out D-377's condition that the mains and refrigerant handling be stated in #172 before any build (decisions.md:174).

Evidence: decisions.md:174 (D-377), :232, :240; #172 riley316 21:53 and 22:49 UTC 2026-12-20; #153 riley316 03:24 UTC and owner-login reply 03:35 UTC 2026-12-21; review/issues-172-173-2026-12-20.md:144; questions.md:43. Verified (read 2026-12-21). Action: Ron drafts a correction to the #153 reply covering both statements; posting it needs the owner's yes. Before any build, #172 states:
- the donor model and refrigerant (nameplate);
- the factory starter, overload, wiring and cord kept unchanged;
- the compressor shell earthed through a certified 3-wire cord;
- the relay box make and model with its cUL or CSA mark, its motor or inrush rating against the nameplate, and a trigger isolated from mains that is off when unpowered;
- an insulation-resistance check by a qualified person before first use;
- the outlet it uses (PQ-3);
- where the evaporator sits relative to the fan, the board and the relay box.

If the refrigerant is R600a or unknown, keep sparking parts out of the cold box. Ron checks this under D-344.

**P5-12 (SAFETY). The old Pi supply was in the fault path, and a functional H6 check cannot clear it.** D-401 reuses the old CanaKit supply (model not recorded) if it passes H6. A supply can power up correctly with a degraded isolation barrier, and no H6 step tests that. A new official supply costs about $18.68 CAD. Evidence: decisions.md:198; origin/main hardware/wiring/inventory.toml:236-250; system-review.md:25-28, :59; review/pi-replacement-2026-12-21.md:140. Verified (read 2026-12-21). Action: PQ-4.

**P5-13 (SAFETY). Elevator firmware in PR #189 wires J5 to the Pi header, has no link-loss stop, homes the cart by itself, and restarts the train on LOADED.** PI_PROTOCOL.md wires J5 to Pi GPIO14, GPIO15 and GPIO17 and sets `gpio=17=op,dh`, against D-267, D-333 and SAFETY.md:50-52. poll_pi() never checks when the Pi last sent anything. The cart homes at every start without a GO. LOADED restarts the train before BOTTOM, against D-265 and D-294. The firmware targets Rev G. Evidence: PR #189 681375a firmware/beer_elevator/PI_PROTOCOL.md:5-10, :14-21, :36, :62-65, :76; main.py:44-50, :330-344, :395, :665-670, :705-712; README.md:3, :14; PR #160 README:84-86; PR #196 docs/beer-delivery-runs.md:35-36, :244-247. Verified (read 2026-12-21). Action: before #189 merges, riley316 either removes firmware/beer_elevator from #189 or rewrites it for Rev H J5 through a USB-to-serial adapter, with no header pins. The firmware PR must add: stop and latch on a missed Pi line within a set time; no motion after start until the Pi link is up and RESET or GO arrives; and the train waits for STATE BOTTOM. No motor runs on Rev H until that merges (D-333).

**P5-14 (SAFETY). The elevator STOP is read by firmware only, and a firmware exception can leave the step generator running.** Step pulses come from hardware PWM, and motor_stop() only sets the duty to zero. Decode, the main loop and the watchdog have no exception guard. Nothing in hardware ties STOP (J6, GP44) to the driver EN pin or VM. Evidence: PR #189 main.py:126, :338, :456-466; review/pr160-revH-2026-12-20.md:21; PR #160 README.md:17, :20, pcb/board.py:201-208. Verified (read 2026-12-21); MicroPython PWM behaviour after an exception is inferred and unverified. Action: on any exception, set duty to 0 and EN high; decode with error handling; add machine.WDT. Consider routing STOP or the e-stop through J2 (see P5-38 before doing so). Bench-test a forced exception under D-264.

**P5-15 (SAFETY). The track lift controller on main fails unsafe and contradicts D-257.** It reads the limits active-LOW, so a broken NO wire reads "not at limit", and the S17 rows require NC contacts. It has no e-stop input. It closes the track relay at boot (:213) and on the top-limit read (:179) without confirming the lock. It does not open the relay on timeout and does not latch faults. Evidence: main 8ba3993 firmware/lift_controller/lift_controller.ino:5, :82, :116-154, :168-170, :195-219; inventory.toml:792-805, :832-880; decisions.md:112 (D-257); review/phase2-batch2-fix-prs.md:476. Verified (read 2026-12-21). Action (proposal; review/phase2-batch2-fix-prs.md:476 records F1 only as a pointer): F1 (Phase 2 batch 3) makes the file raise at import with a "scaffold, not for hardware" banner. The real lift firmware follows D-257 and the S17 rows after Q-044 is decided.

**P5-16 (MAJOR). Mains-powered tools that touch the track are covered only for cleaning.** D-208 and D-327(3) cover vacuuming and cleaning only. The owner work list states that the track is joined by metal rail joiners and solder. Evidence: decisions.md:76, :78, :237, :245; handoff/owner-work-list-2026-12-20.md:33. Verified (read 2026-12-21). Action: PQ-14. Until it is answered, unplug the feeders at the CSB1 and use the GFCI outlet for any mains tool on the track.

**P5-17 (MAJOR). The 12 V accessory supply in the BOM and order list is below the four-node worst case.** The diagram gives about 12 W per node and 48 W for T1 to T4, and asks for 60 W or more. The BOM and order list still list one GST40A12-P1J (40 W, 3.34 A; hiccup at 105 to 150 %; GST40A-SPEC 2026-04-03, https://www.meanwell.com/Upload/PDF/GST40A/GST40A-SPEC.PDF, read 2026-12-21 by the check). At worst case all four nodes drop together. That is the safe direction, but it would happen in service. Evidence: turnout-wiring.html:252-253, :256; review/node-tc-bom-4-turnouts-2026-12-21.md:43; review/test-track-order-list-2026-12-21.md:19-21. Verified (read 2026-12-21). Action: specify one certified floating 12 V supply of 60 W or more (one 0 V for the four Megas, as in D-408), or two 40 W units with two nodes each. Price it in CAD from a seller page. Bench-test the cold start of all four nodes.

**P5-18 (MAJOR). Per-node fuses, servo regulators and reader regulators are missing or inconsistent, and fuse selectivity is unproven.** The diagram shows an inline fuse per node with no rating, and no fuse is on any list (the BOM review estimated about $3 CAD per node). The diagram has a reader regulator per node and asks for a separate servo regulator, because the 1.5 A logic regulator cannot supply logic plus a servo stall (about 1.7 A total, servo up to about 1 A). The RFID BOM lists one shared regulator, and the order list lists a "5 V supply for the readers, about 2 A" ($20.00 CAD estimate). No servo regulator is listed. On a short, a 3.34 A hiccup supply may trip before the node fuse opens and drop all four nodes. Evidence: turnout-wiring.html:135-136, :202, :225, :246, :256-257; review/node-tc-bom-review-2026-12-21.md:14; review/node-tc-bom-4-turnouts-2026-12-21.md:25; review/rfid-bom-test-oval-2026-12-21.md:22; review/test-track-order-list-2026-12-21.md:54. Verified (read 2026-12-21). Action: add to the BOM 5 fuse holders and fuses (rated above the node's worst case of about 1 A and below the 18 AWG feed, checked against the supply's overload point), 5 servo buck regulators and 5 reader buck regulators, all switching types fed from the 12 V accessory supply. Terminate each reader cable shield at the Mega end only. Record the selectivity result from the bench.

**P5-19 (MAJOR). Neither replacement CSB1 has a supply, and supply rating and trip setting are not coordinated.** D-384 and D-402 buy no supplies. Track voltage equals supply voltage. At four wheelsets per car, the adopted plan (D-386), a lone tail truck gives 3.83:1 at 12 V and 5.10:1 at 16 V, so 12 V meets the 2:1 working margin (review/wheelset-3k3-plan-2026-12-21.md:9). 14 V or more is needed only for the two-per-car case or a truck with one open resistor, both 1.91:1 at 12 V (review/turnout-interlock-2026-12-21.md:219). The D-386 Yageo RC1206 chips are rated 0.25 W; 147 mW at 22 V is 59 % of rating (review/turnout-interlock-2026-12-21.md:219). DCC-EX recommends 14 to 16 V for HO (review/resistive-wheelsets-2026-12-20.md:138). DCC-EX asks for 12 to 25 V and at least 2 A, and says to set the limit to about 90 % of a supply rated under 5 A. A supply below the trip setting folds first and can brown out the ESP32, which drops every district at once with no ONOVERLOAD. The old sketch left MAX_CURRENT unset. The Smart Hobby 15 V unit ($36.07 CAD) and the old 12 V psu_csb1 are not checked against Q-012. Evidence: decisions.md:181, :183, :199; origin/main hardware/parts/ex-csb1.toml:19-22; review/turnout-interlock-2026-12-21.md:49, :113, :129, :209, :219; review/wheelset-3k3-plan-2026-12-21.md:9; review/resistive-wheelsets-2026-12-20.md:138; review/layouts-exrail.md:140; main docs/full-size-layout.md:47-48, :73-76, :84-85, :270-271; inventory.toml:253-267. Verified (read 2026-12-21). Action: choose two identical certified floating supplies, 14 to 16 V, each rated above the sum of its output trip settings plus logic. Set MAX_CURRENT explicitly in config. Make the far-end coin test a commissioning gate: it must trip below the setting, and the far-end short current must be at least twice the setting. Do not reuse the old unit unless its model, mark, class and floating output are confirmed. Put the choice to the owner with CAD prices.

**P5-20 (MAJOR). The protection parts that gate power-on have no purchase yes and are on no order list, and the Q-012 register is not written.** The order list has only the gateway's isolator (line 25). The two GFCI adapters, the switched bar with breaker, the CSB1 and hut 0 isolators (D-401 calls them "a separate line"), the branch fuses and a stop switch are on no list. D-327 buying is about $130 to $160 CAD. The GFCI listings ($26.99 and $45.98 CAD) were read on 2026-12-19, with the mark still to be confirmed. The certified-products register for the Q-012 re-ask does not exist, and G-certified-psu (BD-FLOW, assigned 02:11 UTC 2026-12-21) has no output on record. Evidence: decisions.md:198, :237; handoff/ron.md:43, :45, :172, :200; questions.md:93; review/test-track-order-list-2026-12-21.md:42-45; system-review.md:39-41. Verified (read 2026-12-21); the dashboard Shopping panel was not read. Action: one register and purchase card covering the power bar, 2 GFCI adapters, every DC supply in the table above, 2 USB isolators (checked against the CH340C and 16U2), branch fuses, cords and the stop switch. Each item is re-read with its mark, class, floating output, leakage and CAD price. Then re-ask Q-012 (PQ-5).

**P5-21 (MAJOR). There is no leakage budget for the layout GFCI, and 10 to 14 mains items may share it.** Candidate loads: 2 CSB1 supplies, the 12 V accessory supply, psu_mega, psu_acc, the Pi supply, the display, the hub supply, up to 4 Rev H 24 V supplies, BOS-1 and the compressor relay box. The GST40A lists leakage up to 0.75 mA at 240 VAC; its 120 V figure is not stated. It is Class I by inference from the FG terminal and the C14 inlet (P1J); the datasheet does not state the class in words. A Class A GFCI trips at 4 to 6 mA. Six such units at the datasheet maximum sum to 4.5 mA, an upper bound taken from the 240 VAC figure, not a 120 V value. A trip drops everything at once, including the Pi, and a reset re-powers everything together. Diagram row 1 (turnout-wiring.html:201) cites "D-327 item 1", and the mains box (:132) reads "GFCI protected (D-327)"; both should cite D-331. Evidence: decisions.md:233, :237; system-review.md:33, :40; GST40A-SPEC 2026-04-03, https://www.meanwell.com/Upload/PDF/GST40A/GST40A-SPEC.PDF, read 2026-12-21 by the check; inventory.toml:270-303; turnout-wiring.html:132, :201. Verified (read 2026-12-21). Action: record each item's class and datasheet leakage in the register. Keep the sum on any one GFCI well under 4 mA, and split across GFCI bars if needed. Run the D-331 nuisance-trip test with every load on. State in commissioning that a GFCI reset is a power-on that needs the D-215 yes, and that nothing moves on power-up. Correct both diagram citations to D-331. See PQ-3.

**P5-22 (MAJOR). Floating output is unconfirmed for every supply except the GST40A12.** The GST40A12-P1J datasheet lists "-V not connected to AC FG", 0.5 kVAC O/P-FG, UL62368-1 and CSA C22.2 No.62368-1 (GST40A-SPEC 2026-04-03, https://www.meanwell.com/Upload/PDF/GST40A/GST40A-SPEC.PDF, read 2026-12-21 by the check). The mark on the unit and whether DigiKey includes the C14 cord are not confirmed. The official Raspberry Pi 27 W product page lists a "US (Type A)" plug, names no certification mark and states no earth or class; it links "certificates and conformity documents" at https://pip.raspberrypi.com/, which were not read. The old CanaKit unit's model is not recorded (main hardware/wiring/inventory.toml:245). All other supplies are not chosen. Evidence: decisions.md:198, :237; the GST40A datasheet above; https://www.raspberrypi.com/products/27w-power-supply/ (read 2026-12-21); PR #160 README line 30; inventory.toml:253-303. Verified (read 2026-12-21); the Raspberry Pi conformity documents are unverified. Action: confirm floating output from each datasheet. Add a commissioning check that each supply's DC 0 V reads open to the bar's earth pin. Add a certified 3-wire C13 cord line for the GST unit if one is not included.

**P5-23 (MAJOR). The hut 0 Mega and EPICAC lamp supplies are not chosen, and the diagram reads "USB only".** The isolated side of the isolator gives 100 mA, which cannot run a Mega with EPICAC drivers. D-242 requires its own supply. block-lights.md already specifies a 7 to 12 V barrel supply shared with BD20 light 1. The planned psu_acc 5 V supply joins its ground to the Arduino's ground (main hardware/wiring/inventory.toml:298), so it is part of domain 4 (P5-24). The owned Mega and shield were on the Pi at the fault and need H6 before reuse. Evidence: decisions.md:205, :298; system-review.md:41; turnout-wiring.html:104, :146; origin/main inventory.toml:270-303; docs/block-lights.md:161-171; docs/epicac.md:100-107; review/pi-replacement-2026-12-21.md:73. Verified (read 2026-12-21). Action: choose and price psu_mega and a 5 V lamp supply, both certified and floating. Relabel hut 0 "USB data only, own supply (psu_mega, barrel 7 to 12 V)". PQ-12 confirms the reading of D-408.

**P5-24 (MAJOR). The wiring diagram shows no 0 V or earth domains and no barrier ratings, and draws the CSB1 USB straight to the Pi.** The decided domains are:
1. Track and command station: rails, buses, frog feeds, DCC tap input, CSB1 0 V. The booster is coupled only through its TLP2361.
2. Turnout node group: 12 V secondary, four Megas, servos, lamps, reader and contact leads.
3. CAN island.
4. Hut 0 group: hut 0 Mega, psu_mega, BD20 light 1, EPICAC, and psu_acc, whose ground the inventory joins to the Arduino's ground (main hardware/wiring/inventory.toml:298).
5. Pi group.

The barriers and their recorded ratings are:
- Between 1 and 2: 6N137 (5,300 V rms, review/q033-open-facts-2026-12-19.md:167, from main hardware/parts/optocoupler-6n137.toml:16, which gives 5000 VAC rms for the onsemi part); G2R coil to contact (not recorded); BD20 transformer (not published).
- Between 2 and 3: ISO1042 (1060 Vrms), in parallel with the R1SX (not recorded).
- Between 3 and 5: SH-C30G (not rated), then ADuM3160 (2500 V rms, system-review.md:41).
- Between 1 and 5, and between 4 and 5: ADuM3160 (2500 V rms, system-review.md:41). The same line records it as equipment isolation, not a certified barrier for people.

Domains 2 and 4 join if a BD20 output is wired to both a turnout Mega and hut 0. Evidence: turnout-wiring.html:80, :101-105, :113-114, :260; origin/main ex-csb1.toml:135; system-review.md:41, :59-60; review/nano-node-lamps-i2c-can-2026-12-21.md:192; review/q033-open-facts-2026-12-19.md:167; main hardware/parts/optocoupler-6n137.toml:16; main hardware/wiring/inventory.toml:298. Verified (read 2026-12-21). Action: add a ground and isolation sheet to the build drawing (D-419) with these domains, each barrier and its rating or "not rated", and the rule that no conductor joins domain 1 to any other. Draw the CSB1 isolator as a box. Settle where each BD20 output lands.

**P5-25 (MAJOR). The keep-alive is drawn on 12 V with 5 V loads after it.** In the one-node drawing, 12 V feeds the keep-alive, which then feeds the servo, lamp rail and frog-enable coil with no regulator in between. The power table puts those loads on 5 V regulators. Evidence: turnout-wiring.html:137, :161, :165-167, :182, :185, :245-248, :257. Verified (read 2026-12-21). Action: redraw as 12 V to the servo and accessory regulator, then the keep-alive switch, then the loads; and 12 V to the logic regulator for the Mega, MCP2515, opto, IR and contacts. State the keep-alive timer supply and the level match from D7.

**P5-26 (MAJOR). One shared 12 V supply makes the four Megas one 0 V group, which departs from D-242 as recorded.** D-242 reads "every Arduino gets its own supply; USB for data only; LED drivers and servos on their own 5 V supply" (decisions.md:298). The wording "one certified adapter per board" is Ron's answer recorded inside D-242. D-403 approved "the 12 V accessory supply" in the singular. A barrier failure or a lead touching a rail would put track potential on the wiring of all four nodes, and nothing trips. The diagram also puts the lamps and relay coils on the logic regulator. Evidence: turnout-wiring.html:133-134, :202-203, :247-248; decisions.md:200, :205, :298; main docs/full-size-layout.md:251-253; system-review.md:104-105. Verified (read 2026-12-21). Action: PQ-10. Move the lamps and coils to the servo and accessory regulator.

**P5-27 (MAJOR). Node boards have no build rule that keeps track-side wiring apart from logic.** The node box contains the frog relay contacts and feed, and the 6N137 input with its 1 kohm 1 W resistor, on perfboard beside 5 V logic. BOM line 11 allows microswitches, which could contact track-connected metal. Evidence: review/dcc-feed-to-nodes-2026-12-21.md:36; review/node-tc-bom-4-turnouts-2026-12-21.md:30, :37; turnout-wiring.html:58, :220-221, :227. Verified (read 2026-12-21). Action: add these rules to the drawing:
- Track-side parts are in one zone, with copper cut under every opto and relay and no strip crossing the barrier line.
- Track-side terminals are labelled.
- The DCC resistor is placed at the bus end of the tap pair.
- End-of-travel contacts have no electrical connection to rail or throwbar metal.

**P5-28 (MAJOR). Open PR #196 options (a) and (b) wire a siding node or IR receiver straight to a CSB1 input.** A direct wire joins that device's 0 V to the track side, against D-327. Evidence: PR #196 7557c20 docs/beer-delivery-runs.md:194-206; review/issue159-usb-hub-2026-12-20.md:13; decisions.md:237. Verified (read 2026-12-21). Action: ask on #196 that the CSB1 input be driven through an optocoupler from the node's own supply, or that the sensor be powered only from the CSB1 domain, and that a broken wire reads "train at the stop".

**P5-29 (MAJOR). The D-378 loop-back test is in no drawing, pin plan, BOM or order list.** The BD20 note proposes a 15 mA pulse every 200 ms through 330 ohm from 5 V. It is not known whether a DC pulse edge trips the BD20, or how long its output stays active after a pulse. The test wire's insulation is the only barrier between a Mega pin and the feeder in the same hole. Evidence: decisions.md:175; turnout-wiring.html:227-228, :232-243, :254-264; review/bd20-build-vs-buy-2026-12-20.md:76-78; review/test-track-order-list-2026-12-21.md:7-80. Verified (read 2026-12-21). Action: add the reading board, a test pin, a resistor and the test wire per block, with a stated insulation rating. Bench-test the pulse response before setting the period. Grant CLEAR only on a passed test newer than the period.

**P5-30 (MAJOR). The frog route relay follows the reverse reed alone, so one dropout flips the frog under a wheel.** A brief open of the reverse reed drops the relay to normal polarity and, with a wheel on the frog, shorts the district, at 6 to 10 A through the contacts and again on every auto-retry (P5-3). The frog-enable that would prevent this is dropped by firmware, and that depends on the loop time of a Mega that also polls readers. Evidence: turnout-wiring.html:60-62, :218-219; decisions.md:194; review/dcc-feed-to-nodes-2026-12-21.md:15. Verified (read 2026-12-21). Action: drive the route relay from a hardware set and reset of both contacts, so that polarity changes only when the opposite end contact closes. Open frog-enable in hardware when neither contact, or both, is closed. Add a reed-chatter case to the D-395 bench checks.

**P5-31 (MAJOR). The diagram drops frog-enable on any foul, which is wider than D-413.** Row 18a keeps D8 HIGH only while there is "no foul". D-413 drops it only for a foul while the points move. Every passing train breaks the IR beams, so this wiring would kill the frog under every train. Evidence: turnout-wiring.html:219; decisions.md:192, :210; review/turnout-interlock-2026-12-21.md:420. Verified (read 2026-12-21). Action: frog-enable follows proven position, keep-alive, and a foul during movement only. A foul at rest blocks the next throw and forces signals red.

**P5-32 (MAJOR). District-live proof exists only where a turnout node taps the district, and no CSB1-side detector is designed.** A district with no turnout node has no proof source, so under D-395 its blocks stay occupied, or they read CLEAR if the Pi logic applies the rule only where a node reports. With command station A feeding the booster and B as PROG, every district is a booster district, and the command station cannot see its trips. Evidence: decisions.md:192, :209; review/turnout-interlock-2026-12-21.md:298, :422, :476-490; review/dcc-feed-to-nodes-2026-12-21.md:35; turnout-wiring.html:107, :149, :227, :260; review/node-tc-bom-4-turnouts-2026-12-21.md:17-40. Verified (read 2026-12-21). Action: give every district and every separately protected section its own presence detector (6N137, 1 kohm 1 W, CSB1-side reader) and add it to the BOM. Define in occupancy.py and EX-RAIL that a district without fresh proof marks all its blocks occupied. See PQ-6.

**P5-33 (MAJOR). The B5/B6 shorts are unexplained, and B1's false OCCUPIED may share their cause.** B5 shorts with T3 and T4 closed, and B6 with both thrown. Candidate causes are a missing or bridged frog-end gap or reversed feeders; this is a candidate, not a finding. The frog rework would change the same joints. Evidence: decisions.md:241 (D-323), :335; main docs/block-lights.md:176-178; kitt/layouts/oval-4x8/README.md:91-119; PR #147 installation.md:42-56, :89-91. Verified (read 2026-12-21); the cause is unverified. Action: run H-B5B6-shorts unpowered before any frog rework. With T3 and T4 in each position, check continuity between the B5/B6 rails and the B1/B2 rails, check feeder colour per block and check each frog-end gap. Retest B1 afterwards.

**P5-34 (MAJOR). A turnout node's keep-alive drop makes the node passive but does not stop a train.** Under D-320 the controller only displays aspects, so a dark lamp stops nothing. A train on a granted route stops only when EX-RAIL reacts to the lost latch, which needs the Pi or the D-400 expiry. The same applies to D-413. Evidence: review/turnout-interlock-2026-12-21.md:419-420, :431, :700-736; family/T-turnout-confirmation.md:31; decisions.md:194, :210, :244. Verified (read 2026-12-21). Action: define EX-RAIL's reaction to a latch lost during approach or on the route, with stopping distance checked against the expiry and the CAN repeat period. Add a bench test: kill a node during a granted route, with the Pi running and with it down.

**P5-35 (MAJOR). The D-395 bench checks are not split by what D-215 allows, and are partly out of date.** The Nano RAM check no longer applies after D-408. The list now needs reader loop time against the keep-alive (D-409), the watchdog bootloader test, BOD level and the servo pulse at reset. Checks that need DCC wait for a powered CSB1 under D-215. A single node with only the listen-only gateway gets no ACK. Evidence: decisions.md:119, :192, :201, :205 (D-408), :206; review/nano-node-lamps-i2c-can-2026-12-21.md:125, :142, :151-152, :156; review/can-pi-gateway-2026-12-21.md:143; review/turnout-interlock-2026-12-21.md:373. Verified (read 2026-12-21). Action: rewrite the list in two parts. The first runs now on a D-264 bench supply: keep-alive drop, watchdog, BOD, reset, loop time, reeds, frog relays without track current, lamps dark at reset. The second runs after D-215 with the CSB1. CAN bench tests use at least two active nodes.

**P5-36 (MAJOR). The D-216 watchdog bench sketch is in PR #143, which is stacked on the superseded PR #139.** D-421 sets the chain as #109 then #143. #143 was last updated 2026-12-13. Evidence: gh pr view 143; decisions.md:86, :218. Verified (read 2026-12-21). Action: rebase #143 onto #109 or split wdt_bench into its own PR. Run it on hut 0 and each KS0002, with the owner's yes and a firmware backup, before enabling the watchdog.

**P5-37 (MAJOR). The fridge controls do not treat a sensor fault.** With an NTC to ground, a shorted sensor reads "very hot" and the compressor runs without stopping. The relay trigger outputs (GP7, GP3) have 10 k pull-downs, so the compressor stays off through a reset if the relay box is off on low. The #153 reply at 03:35 UTC states a GFCI that is not fitted; its correction is in P5-11. Evidence: PR #160 a6d956c pcb/board.py:143-145, :196-198, :219-221; #153 03:24 and 03:35 UTC 2026-12-21; review/issue153-revh-reuse-reply-draft-2026-12-21.md:13-15. Verified (read 2026-12-21); the ESP32-S3 ADC mapping is unverified. Action: treat an out-of-range reading as a fault (compressor off, alert). Enforce a minimum off time after every stop and start. Put the thermistor on an ADC1 input (IN4 or IN6), confirmed against the Espressif datasheet. Consider a certified plug-in thermostat in series as an independent limit.

**P5-38 (MAJOR). The machine stops are incomplete, and holding on power loss is unproven.** On the elevator, the heartbeat and link-loss stop is not written. J2 "MOTOR SW" is described as a switch in series between the 24 V rail after F1 and D1 and the driver's motor supply, with the logic left powered, and "J2 is not the stop circuit; STOP is the button on J6" (PR #160 a6d956c README.md:20). No e-stop wiring into J2 is designed. review/pr160-revH-2026-12-20.md:21 was written against an earlier #160 head. The cart holds only on detent torque, and its mass and any counterweight are not recorded. On the unloader, the pusher's position when its board loses power is not defined, and no local STOP is in the #173 parts list. The basket lift's T8 lead 8 screw is not self-locking; the #173 questions ask for the power-off hold test and a 4 mm lead fallback (#173 owner-login 05:25 UTC 2026-12-21, item 5). The fridge barrel back-drive is 0.92 N.m against 0.59 N.m holding (#172 riley316 21:53 UTC 2026-12-20), with the stepper off at rest (#172 riley316 22:49 UTC 2026-12-20). Any hardware stop that cuts motor power also removes holding torque. Evidence: PR #160 a6d956c README.md:20; review/pr160-revH-2026-12-20.md:12, :21, :39; PR #189 main.py:92-94, :128; review/issues-172-173-2026-12-20.md:18, :83-88, :102-106, :145; #172 21:53 and 22:49 UTC; #173 05:25 UTC item 5; decisions.md:222-224. Verified (read 2026-12-21). Action: for each machine, state and bench-test the position held with 24 V removed under rated load. Add a self-locking stage, brake or counterweight where it does not hold. For the unloader, state the pusher's safe position on board power loss (spring return or mechanical retract) and add a local STOP wired closed to run. Make J2 the e-stop entry where the power-loss hold allows (P5-40).

**P5-39 (MAJOR). For the unloader, "train stopped" has no defined source.** A BD20 shows occupancy, not motion. A train driven from the CSB1 console bypasses the Pi (D-425). The pusher's conditions live on the other Rev H board and pass through the Pi. Evidence: decisions.md:222; #173 riley316 01:20 UTC and owner-login 05:25 UTC 2026-12-21; review/issue173-unloader-reply-draft-2026-12-21.md:10. Verified (read 2026-12-21). Action: the #173 design defines "train stopped" as the leg's recorded stop with speed 0, plus S1 made and steady for a set time. It retracts the pusher at once on an S1 change or a lost link, and each board refuses motion without a live heartbeat. Ron checks this at the design review.

**P5-40 (MAJOR). No e-stop loop is designed for the machines.** full-size-layout.md requires one loop that drops the boosters, the lift and the elevator. Rev H J6 is fed from each board's own 3V3, so one series loop through several J6 inputs would join board supplies. The number of e-stop buttons is open. Evidence: main docs/full-size-layout.md:290-291, :297-298, :358-360, :403; docs/SAFETY.md:55-57; inventory.toml:307-315; PR #160 pcb/board.py:201-208. Verified (read 2026-12-21). Action: raise in the Phase 5 system design (owner work list item I, #190) an e-stop relay with one isolated contact per machine board into J6, and into J2 where the power-loss hold allows.

**P5-41 (MAJOR). The cleaning and power-off procedure is not written.** D-208 and D-327 item 3 are decided. SAFETY.md mentions D-208 only in the power-ban paragraph, and #147's maintenance page has no cleaning or GFCI-test step. Evidence: family/H2-find-120v-fault.md:47; main docs/SAFETY.md:42-49; PR #147 docs/om/maintenance.md; decisions.md:78, :237. Verified (read 2026-12-21). Action: write the procedure into SAFETY.md and #147: track power off, feeders unplugged at J101/J103, mains tools unplugged or only on the GFCI outlet, monthly GFCI TEST.

**P5-42 (MAJOR). Old elevator and fridge controller files on main fail unsafe, and the inventory rows are out of date.** elevator_controller.ino reads its e-stop active-LOW with a pull-up. fridge_controller.ino uses a simulated temperature, has no minimum off time and names Wi-Fi, against D-344. The inventory still puts the elevator and fridge I/O on the Mega. Evidence: main firmware/elevator_controller/elevator_controller.ino:20-21, :64, :212; firmware/fridge_controller/fridge_controller.ino:3, :21, :111-134, :213; firmware/README.md:5-6, :17; inventory.toml:1657-1744. Verified (read 2026-12-21). Action: add a "scaffold, not for hardware" guard in the same PR as F1. Move the inventory rows to Rev H boards once the designs settle.

**P5-43 (MINOR). The Pi USB budget and the isolators' 100 mA isolated side are unchecked.** The Pi 5 shares 1.6 A across USB and the fan. It will feed three isolators and a hub, which uses all four ports. The SH-C30G and the CSB1's USB draw are not published. A brownout loses can0, which D-400 handles in the safe direction. Evidence: origin/main hardware/parts/raspberry-pi-5.toml:21; system-review.md:41, :61; review/can-pi-gateway-2026-12-21.md:7, :47; review/issue159-usb-hub-2026-12-20.md:13-15; turnout-wiring.html:215; decisions.md:197 (D-400). Verified (read 2026-12-21) for the repo citations; the draw figures are unverified. Action: measure on the bench (D-264) and sum against 1.6 A. Plan the port map. Choose a hub that does not back-feed VBUS. Reword diagram row 15: "The Pi powers no layout board; isolators and the gateway are USB devices (D-400)".

**P5-44 (MINOR). None of the Rev H 24 V supplies is chosen or sized.** Each machine needs its own supply. F1 is 3 A slow-blow, and motor current is not recorded. README:15 calls USB-C the Pi link, against README:34-38. The silkscreen still reads "ISOLATOR OR VBUS-CUT CABLE". The Rev G firmware enables a pull-up on STOP, and Rev H has a 4.7 k pull-down. Evidence: PR #160 a6d956c README.md:15, :19, :30, :34-41, :67; pcb/board.py:206-207; PR #189 main.py:135; decisions.md:130, :224. Verified (read 2026-12-21). Action: each machine's PR names a certified 24 V supply rated for motor plus logic, and records its class, floating output and leakage. Correct README:15. Set STOP to Pin.IN with no internal pull.

**P5-45 (MINOR). BOS-1 v1 takes ESP32 power from Pi USB, and its serial link is not isolated.** D-311 requires its own supply for the whole board, and D-267 puts each Pi link behind a USB isolator. The perfboard prototype that the #189 firmware is written for (firmware/bos1/main.py:6) joins station GND to the Pi's USB-to-serial adapter GND with no isolator, while the station runs from its own 5 V outlet (main.py:9-11). That is a departure from D-267 for the perfboard build now in use, as well as for board v1. BOS-1 has no actuator and goes offline after 3.5 s without a Pi line. Evidence: decisions.md:122, :253; PR #189 firmware/bos1/main.py:6, :9-11, :20-23, :45, :254; firmware/bos1/README.md:14; hardware/bos1/README.md:21-22, :41-43; #153 riley316 answer. Verified (read 2026-12-21). Action: record the perfboard build as a D-267 departure. Keep BOS-1 on the bench and off the Pi until its adapter is behind a USB isolator, and off the layout until v1.2. Ask riley316 whether its adapter goes behind an isolator.

**P5-46 (MINOR). The frog relay duty is worded as a "5 A district short".** A short reaches 6 A minimum and 10 A typical before the hardware trip. The G2R-1-E DC5 page rating is 16 A; its DC rating and coil-to-contact dielectric rating are not read. Evidence: decisions.md:192, :200; review/node-tc-bom-review-2026-12-21.md:11, :35, :46; turnout-wiring.html:220. Verified (read 2026-12-21). Action: state 10 A DC or more on the contacts. Read the datasheet before ordering.

**P5-47 (MINOR). Diagram rows 19 and 26 are incomplete.** Row 19 shows one frog feed, and an SPDT route relay needs both rails. Row 26 omits "at the far end of the bus" (D-412). Evidence: turnout-wiring.html:149, :220, :227; PR #147 installation.md:83-85; decisions.md:209. Verified (read 2026-12-21). Action: correct both rows before the diagram goes to main (D-419).

**P5-48 (MINOR). The CAN island reference and terminators are not settled, and the R1SX is not rated.** The island has no static drain. The SH-C30G has a built-in 120 ohm terminator, and the diagram adds another at the breakout, which gives 40 ohm on the bus. The R1SX isolation and light-load output (against the ISO1042's 5.5 V VCC2 limit) are not recorded. Evidence: review/nano-node-lamps-i2c-can-2026-12-21.md:181, :192, :234, :257; review/can-pi-gateway-2026-12-21.md:46, :131, :143, :161; turnout-wiring.html:100, :211; review/node-tc-bom-4-turnouts-2026-12-21.md:24. Verified (read 2026-12-21); the R1SX figures are unverified. Action: settle a single-point bleed. Use one terminator at the gateway end. Read the R1SX datasheet and add a minimum load or a regulated converter if needed.

**P5-49 (MINOR). With the KS0006 jumper removed, the feed to the shield terminal is not stated.** If the switched servo rail feeds it, the IR receivers and contact pull-ups share that rail. Evidence: review/turnout-interlock-2026-12-21.md:138, :146; turnout-wiring.html:138, :204, :216, :222. Verified (read 2026-12-21). Action: state the feed on the drawing. Power the TSSP4038 receivers and pull-ups from logic 5 V.

**P5-50 (MINOR). Full layout: the wye reverser needs its own presence proof and trip coordination.** Evidence: decisions.md:192; review/turnout-interlock-2026-12-21.md:456-464, :561; main docs/full-size-layout.md:71-72. Verified (read 2026-12-21); the reverser is not chosen, and BOOST_AUTO is named only on the booster page (unverified). Action: choose the reverser against the CSB1 trip settings when the track plan arrives.

**P5-51 (MINOR). The phase rule and the BD20 turn limit need confirming.** D-412 rule 6 assumes a command-station-to-booster gap. No source read states the RailSync-to-output delay. NCE Table 1 does not say whether it refers to continuous rating or short current. Evidence: review/dcc-feed-to-nodes-2026-12-21.md:12, :38; review/turnout-interlock-2026-12-21.md:27, :57, :62, :284; main nce-bd20.toml:11-13. Verified (read 2026-12-21); the delay and Table 1 are unverified. Action: write the rule as "terminal 1 of every output to red, every district gap close to 0 V AC". Read Table 1 in the printed manual before the 18 BD20s are bought (D-378).

**P5-52 (MINOR). Several first-run safeguards are not built.** These are the D-306 CHECKED gate and the D-307 checklist item (0 matches in lap-test.md, supervised-drive.md and the two scripts; S24 planned). POWEROFF has never been flashed, and dispatch-design.md still says it is commented out. The Throttle e-stop latch lasts only while the window is open. Evidence: decisions.md:257-258; main docs/safe-start-design.md:266-274; review/phase2-batch2-fix-prs.md:80-90; kitt/ex-csb1/myAutomation.ino:201-206; docs/dispatch-design.md:169, :195, :214; docs/throttle-design.md:171-173, :361-370. Verified (read 2026-12-21). Action: land S24 and the CHECKED gate before the first live lap or drive. Make the lap-test.md:252-256 reset check the first powered step on each CSB1. Move the latch and deadman out of the window before the Throttle is armed.

**P5-53 (MINOR). H6 cannot pass before power returns, and it is incomplete.** The BD20 DCC test and 6313's decoder test need power. H6 already lists the old Pi supply and power bar (family/H6-check-connected-equipment.md:18). The D-401 reuse items missing from H6 are the Active Cooler, the SSD (H1 covers NVMe recovery, not reuse) and the Turbine case (decisions.md:198). The hut 0 Mega's sensor shield is also missing; H6:13 lists the Mega only. H6:4 also holds powering anything on the layout until H2 is settled, and H2 is open (family/H2-find-120v-fault.md:3). Evidence: family/H6-check-connected-equipment.md:3-24; family/H2-find-120v-fault.md:3; decisions.md:198, :241; main hardware/wiring/inventory.toml:129. Verified (read 2026-12-21). Action: PQ-2. Add the Active Cooler, the SSD, the Turbine case and the hut 0 sensor shield to H6. Do H-B5B6-shorts with the H6 track inspection. Bring the H2 dependency into PQ-1 and the first power-on checklist.

**P5-54 (MINOR). Several records are out of date:**
- kitt-system.toml shows the Mega on Pi USB with no isolators.
- Part B open point 1 is answered by the TLP2361 in ex-csb1.toml.
- full-size-layout.md section 7 says Q-011 is undecided.
- The nano review's cable-cut row uses a gateway heartbeat, which D-400 removed.
- The safe-start rule "only a typed ON powers the track" omits boosters.
- PR #196 says no unloader is in development.
- The lift_relays note still waits on Q-054.

Evidence: origin/main hardware/wiring/kitt-system.toml:138, :383-392; ex-csb1.toml:135; review/turnout-interlock-2026-12-21.md:55, :247, :283; docs/full-size-layout.md:263-269; review/nano-node-lamps-i2c-can-2026-12-21.md:248; docs/safe-start-design.md:174-181; PR #196 docs/beer-delivery-runs.md:28, :257-264; inventory.toml:805; decisions.md:112, :197 (D-400), :223. Verified (read 2026-12-21). Action: correct each record in its next PR round. Close part B open point 1: the two CSB1 supplies are coupled only through the RailSync optocoupler.

### Owner questions

**PQ-1 (SAFETY). What must be true before the first power-on?** (P5-1)
- (a) D-215 as written: H6 passed and recorded, Q-011 decided.
- (b) As (a), plus a D-215 condition 3 recorded by Ron: the D-327 and D-331 parts fitted; GFCI TEST trips and RESET restores on both outlets; isolators in line; each supply's 0 V confirmed floating; the display cord type recorded and the H2 return path settled (family/H6-check-connected-equipment.md:4, :22; system-review.md:25-28, :59); feeder connector fitted; CSB1 reset bench check done with the feeders unplugged; T3/T4 set or the B5/B6 feeders off; and the written first power-on procedure followed.

Ron advises (b). It confirms the reading already in D-327, and under D-001 protection that is not recorded as fitted counts as absent. H6:4 already holds layout power until H2 is settled.

**PQ-2 (SAFETY). How does H6 count as passed, given that some items need power?** (P5-53)
- (a) H6 passes on its unpowered checks. The BD20 and 6313 stay disconnected at first power-on and are tested in a defined later step.
- (b) As (a), and the new CSB1 may be bench powered under D-264 terms before H6 completes: its own floating supply on a tested GFCI, a resistor load or short test track, no layout, no Pi, nothing from the fault.
- (c) Nothing is powered until every H6 item has passed.

Ron advises (a). (b) is reasonable only after the protection parts are fitted. (c) cannot be met. Under any option, powering anything on the layout also waits for H2 (family/H6-check-connected-equipment.md:4).

**PQ-3 (SAFETY). Which loads go on the layout GFCI bar, and where does the fridge compressor relay box plug in?** (P5-11, P5-21)
- (a) Everything on one GFCI bar, compressor included.
- (b) Layout low-voltage supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies (full-size-layout.md:282-283).
- (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one.
- (d) The compressor on an ordinary outlet.

Ron advises (b), with (c) if the register calls for it. A compressor trip should not drop the layout and the Pi. (d) leaves a modified mains appliance unprotected. A GFCI reset counts as a power-on needing the D-215 yes.

**PQ-4 (SAFETY). Should the old Pi supply be replaced regardless of H6?** (P5-12)
- (a) Buy the official 27 W supply (about $18.68 CAD) and retire the old one.
- (b) Reuse it if it passes H6.

Ron advises (a). H6 cannot test the supply's internal isolation.

**PQ-5 (SAFETY). The rest of Q-012: once the register is ready, adopt certified plug-in products only (cUL, CSA or cETL), one supply per job, a fuse per low-voltage branch and no home-built mains wiring?** (P5-20)
- (a) Yes, with the D-377 donor compressor as the one named exception, subject to the #172 statement.
- (b) Yes, and revisit D-377.
- (c) Not yet.

Ron advises (a), decided before the first power-on. D-403's shared 12 V supply with a fuse per node fits "one supply per job" if turnout control counts as one job.

**PQ-6 (SAFETY). At first power-on of the test oval, how are the two CSB1 used, and where are the district boundaries?** (P5-32)
- (A) One CSB1, A as MAIN for the whole oval and B as PROG. The second CSB1 is a spare. One district, one presence detector.
- (B) Command station A feeds booster RailSync (D-412) and B is PROG. The booster's A and B form two districts split at block gaps, each with a detector.
- (C) One CSB1 with A and B both MAIN, and no full-time programming track.

Ron advises A for the first supervised runs, moving to B after the D-395 booster bench checks pass.

**PQ-7 (SAFETY). After a short trips a district, may track power come back by itself?** (P5-3)
- (A) Latch the district off. EX-RAIL sets its locos to speed 0, and power returns only on a person's command.
- (B) Keep auto-retry, with locos set to 0 and a continuous-DCC delay before the district counts as live.
- (C) Firmware default.

Ron advises A, with B's delay as well, subject to a bench check that retry can be disabled. C conflicts with D-001.

**PQ-8 (SAFETY). On the test oval, what stops a train when the Pi stops during a supervised drive?** (P5-2, P5-4)
- (a) Keep the hand cut, defined as unplugging the feeders at J101, and record the 2026-12-11 acceptance in decisions.md.
- (b) Fit a latching TRACK POWER STOP before the first live run, wired so that releasing it cannot restore stored speeds, and proven on the bench.
- (c) As (b), plus a CSB1-side "Pi alive" expiry in EX-RAIL that stops every loco when the Pi stops refreshing it.

Ron advises (c): (b) before the first live run, and the expiry added with the D-400 latch work.

**PQ-9 (SAFETY). Make "analog (DC) mode off on every loco decoder" a standing rule?** (P5-5)
- Yes: CV29 bit 2 off (and any decoder-specific analog CVs) on every roster decoder, recorded in the roster and re-checked after any decoder reset.
- No.

Ron advises yes. The saved roster values for 645 and 6313 have bit 2 on; they come from DecoderPro files, possibly JMRI defaults, not from the decoders (main docs/safe-start-design.md:117-120, :125). Under D-001 they count as on until read from the decoders.

**PQ-10 (SAFETY). Which rule applies to the turnout nodes: D-242 as recorded, or D-403 and D-408?** (P5-26)
- (a) One shared certified floating 12 V supply of 60 W or more, with two buck regulators per node. Record that D-403 and D-408 amend D-242 for the turnout nodes.
- (b) One certified adapter per Mega: four 0 V groups and four more supplies on the GFCI bar.

Ron advises (a). The Pi's protection rests on the ISO1042, SH-C30G and USB isolator either way, and (b) adds GFCI leakage and mains plugs without adding a barrier.

**PQ-11 (SAFETY). How are installed turnout Megas flashed?** (P5-9)
- (a) On the bench only, with 12 V, DCC tap, frog feed and CAN unplugged first.
- (b) Buy one more USB isolator (about $51.00 CAD, repo figure, unverified) and flash from a PC through it, never from the Pi.
- (c) (a) now, adding (b) if in-place updates become routine.

Ron advises (c).

**PQ-12. Confirm Ron's reading of D-408 "powers EPICAC":** hut 0 drives the EPICAC lights from its own supply (psu_mega, barrel 7 to 12 V), the LEDs run from a separate 5 V supply, and USB is used for data only. Options: confirm, or state otherwise. Ron advises confirm. (P5-23)

**PQ-13 (SAFETY). Is the fridge barrel (#172) approved for detailed design as a Pi-commanded device?** (P5-11, P5-37)
1. Yes, on the elevator's conditions (D-265, D-267, D-287, D-294, D-333), plus the D-377 statement, a thermistor range fault, the compressor minimum off time and a door interlock.
2. Bench design only.
3. Not yet.

Ron advises 1, which matches D-426.

**PQ-14 (SAFETY). Should the feeder-unplug rule cover all mains tools that touch the track (soldering iron, rotary tool, heat gun)?** (P5-16)
1. Yes: feeders unplugged at the CSB1 and the tool on the GFCI outlet.
2. Battery or low-voltage tools only on the track.
3. Keep the rule to cleaning only.

Ron advises 1, preferring 2 where a battery tool exists.

**PQ-15. Does "lift" in D-344 mean the #173 basket lift only, or the track lift as well?**
1. Basket lift only; track lift purchases come back to the owner.
2. Both.

Ron advises 1. Q-044 is open and the track lift firmware on main fails unsafe (P5-15).

### Before the first power-on (ordered)

1. The owner answers PQ-1, PQ-2, PQ-3, PQ-5, PQ-6, PQ-7 and PQ-8, and the D-215 conditions are recorded.
2. The H6 unpowered checks pass and are recorded, including the D-401 Pi parts (Active Cooler, SSD, Turbine case) and the owned hut 0 Mega and shield. The display cord type is recorded (family/H6-check-connected-equipment.md:22), and the H2 return path is settled: confirmed if the cord is 3-prong, re-examined if it is not (system-review.md:25-28, :59; H6:4). H-B5B6-shorts is done unpowered and its cause recorded (P5-33).
3. The supply register is complete: each supply chosen with its mark, class, floating output, leakage and CAD price. The owner gives the purchase yes. This includes the 12 V supply of 60 W or more, two matching CSB1 supplies, psu_mega, psu_acc, node fuses and regulators, the GFCIs, the bar and the isolators (P5-17 to P5-23).
4. Both GFCIs are fitted, TEST trips and RESET restores, and the result is recorded (D-327, D-331).
5. The USB isolators are in line on CSB1-Pi and hut0-Pi, and on gateway-Pi when the gateway is connected. Nothing is on the Pi header (D-267).
6. The feeder connector at the CSB1 (J101/J103) is fitted, and the cleaning and power-off procedure is in docs/SAFETY.md (P5-41).
7. The test-oval stop is defined and wired so that releasing it cannot restore stored speeds (P5-2, PQ-8).
8. The written first power-on procedure is approved through an owner-approved PR.
9. The owner or the person at the hardware gives a yes in the session (D-215).
10. Each supply, unplugged from its load, reads DC 0 V open to the bar's earth pin.
11. Power the Pi alone on its own supply.
12. Power the CSB1 on its own floating supply, with the feeders unplugged and USB through the isolator. Run the reset bench check (lap-test.md:252-256), read the firmware version (H3), confirm POWEROFF, record what happens when DC is cut with USB connected, and set MAX_CURRENT.
13. Run the D-331 nuisance-trip test with every load planned for that bar switched on.
14. Plug in the feeders with T3/T4 in the non-shorting position or the B5/B6 feeders off, no loco on the rails, and only roster locos nearby (D-307, D-323). Type ON. Run the coin test at the far end of every block: it must trip, with short current at least twice the setting.
15. Connect the hut 0 Mega through its isolator on psu_mega.
16. Power the 12 V accessory supply. The nodes come up red with track power off, and show aspects only with track power on.
17. Locos last, programming track first. Read CV29 on every roster decoder and clear bit 2. Read 645's CV122 from the decoder (the saved CV122=3 may be a JMRI default, main docs/safe-start-design.md:117-119) and turn off "remember current speed".
18. Before the first live lap or drive: ONOVERLOAD handling as chosen in PQ-7, the D-306 CHECKED gate and S24 landed, and the D-400 latch expiry in place before any automated run.

### Unverified items

- Whether a GFCI is fitted at the layout or cleaning outlets today (H-GFCI-check, D-319 b); office circuit and breaker data (full-size-layout.md:36-39).
- Whether the display cord is 3-prong, which would earth the Pi through HDMI and decides whether the H2 return path reading stands (system-review.md:59).
- Certification mark, class and floating output of: both CSB1 supplies (not chosen), the Smart Hobby 15 V unit, the old psu_csb1, psu_mega, psu_acc, the Rev H 24 V supplies, the BOS-1 supply, the hub supply, the old CanaKit unit (model not recorded), and the official 27 W unit (its product page names no mark; the linked conformity documents at pip.raspberrypi.com were not read). The reading of "US (Type A)" as two-pin is plug-type convention.
- GST40A12-P1J: mark on the actual unit, leakage at 120 VAC (datasheet gives 0.75 mA at 240 VAC), Class I (inferred from the FG terminal and C14 inlet, not stated in words), whether DigiKey includes the C14 cord, and the price currency ($26.94 taken as CAD).
- Plug-in GFCI adapter listings ($26.99 and $45.98 CAD) and their marks; read 2026-12-19 and not re-read.
- Per-node 12 V budget (diagram estimate); PN532 current and servo stall current not measured; fuse selectivity; cold-start inrush of four nodes.
- SH-C30G current, isolation rating and terminator method; CSB1 USB draw when barrel-powered; total Pi USB draw against 1.6 A.
- 2N7000 drain rating (about 200 mA, not read); R1SX-0505 isolation and light-load output; G2R-1-E DC contact and coil-to-contact ratings; BD20 transformer insulation (none published); the 6N137 isolation rating of the part to be bought (5,300 V rms Vishay, 5000 VAC rms onsemi in the repo part file).
- KS0002 VIN/USB switch-over (T1) matching the Mega 2560 Rev3; KS0006 digital-side headers for D30 to D36.
- Replacement CSB1 behaviour: firmware version, default MAX_CURRENT, whether auto-retry can be disabled, whether a retry pulse passes the D-412 dynamic read, boot and reset output state, logic on USB when DC is cut, output on firmware hang, booster output on RailSync loss with the ONRAILSYNCOFF handler missing, single-output tripping, ONOVERLOAD on a booster, software trip response time, RailSync-to-output delay.
- Whether an EX-RAIL sequence can clear a latch set by serial `</ LATCH>`, and whether latches start cleared at boot.
- Whether a DC pulse trips a BD20 and how long its output stays active afterwards (sets the D-378 period); BD20 Table 1 basis; whether BD20 LOGIC depends on terminal 4.
- Decoder CV29 and CV122 values were read from DecoderPro files on the failed Pi, not from the decoders, and may be JMRI defaults (main docs/safe-start-design.md:117-119). 3176 and 688 are not recorded.
- The cause of the B5/B6 shorts and of B1's false OCCUPIED; the turnout model on the oval (SL-E88 or SL-E89); whether the blade-to-frog link is cut.
- Track voltage of the chosen CSB1 supplies; loco running, idle and stall currents.
- The CSB1 barrel-jack current rating.
- Fridge: donor model, refrigerant, starter and overload, compressor nameplate current, insulation condition, relay box make, trigger current and off-on-low behaviour; ESP32-S3 ADC1/ADC2 pin mapping.
- Rev H motor currents and resulting 24 V ratings; F1 footprint; whether the Zero's 5V pin is tied to VBUS; MicroPython decode and PWM behaviour after an exception.
- Elevator cart mass, counterweight and NEMA 17 detent torque; power-off hold of the elevator, basket lift and fridge barrel.
- Whether the BOS-1 perfboard's USB-to-serial adapter will sit behind a USB isolator (P5-45).
- Whether the Pi can see throttle commands given at the CSB1 console (D-425).
- Auto-reverser mode on a CSB1 output; reverser model not chosen.
- Keep-alive hold time (about 100 ms) and watchdog period (about 250 ms) are estimates; Mega bootloader watchdog and BOD fuse settings.
- Where the test-oval BD20 outputs land (hut 0 or the turnout Megas), and which district T1 to T4 sit in.
- The physical form of "the track power cut" on the test oval before the fault.
- Whether the D-327 parts are bought or approved (the dashboard Shopping panel and the dashboard state of H-GFCI-check and H-B5B6-shorts were not read).
- Every price in this section is a repo figure or estimate, not a quote.

## Communications (Phase 5, step 2)

Basis: Ron's Phase 5 step 2 workflow, 2026-12-22, merged from five area passes and corrected after two checker passes; main 3aeddf1, coordination 4a08327.

Moved here by Ron XV at 03:12 UTC 2026-12-22 (20:12 Vancouver 2026-12-21, UTC-7), coordination a8c6bf8, from review/phase5-step2-communications-2026-12-22.md (correction log review/phase5-step2-corrections-2026-12-22.md); text unchanged below this note. Since its base (coordination 4a08327) the owner recorded D-505 to D-521. Those that bear on it: Q-153 and Q-154 are answered (D-510 DR8 in principle with written confirmation; D-511 the unloader's safe state is plates open and can lowered, with a not-home hold), so where the text calls them open, read D-510 and D-511; D-506 (elevator loading track cut-out); D-509 (an e-stop at every station and a master e-stop for layout power, none through the Pi) and D-518 (an e-stop inside the wellness room; every delivery run a supervised live test); D-512 merged S57 (#236), so D-495 to D-497 are on main for KITT LINK (P5-112's 'open' refers to before that merge); D-516 (no core-user votes); D-519 (track lift on the full layout plan, not integrated until fully tested); D-520 (BOS-1's USB isolator bought now). Owner questions PQ-101 to PQ-123 and KQ-1 are on the dashboard as grouped cards Q-161 to Q-167.

This is a paper review (D-487). Nothing is built, bought, powered, edited, committed or posted (D-215, as amended by D-451). Five area readers read the sources on 2026-12-21 and 2026-12-22 UTC, covering USB and serial links to the Pi; the CAN network and gateway; DCC as a communications path; local buses inside a board; and the Pi side and people. Sources: main at 3aeddf1 (00:52 UTC 2026-12-22 (17:52 Vancouver 2026-12-21, UTC-7)); the coordination worktree, read at ced2e27 by the CAN and local-bus areas and at e11e6ab by the other three; PRs #121 (d41f9a7), #122 (1c1482b), #143 (b029ec3), #160 (a6d956c), #189 (681375a) and #193 (f984900); PR #147 (merged as 7c529fb); and issues #153, #172, #173 and #190. The PR heads were re-checked with gh on 2026-12-22 and are unchanged.

Re-base, 2026-12-22. Every decisions.md and questions.md line in this section was re-located by id at coordination 4a08327. Since the draft's base (ec12d55) the owner recorded D-494 to D-504 and Ron raised Q-151 to Q-158. Those that bear on this section: D-495 (every stop stays available in a remote session), D-496 (a running screen-sharing server counts as remote), D-497 (every remote KITT LINK session is view only, in every mode), D-498 (delivery run prompts may keep Enter defaults), D-501 (ordering points for now; the owner asks whether BOS-1 can link by CAN or a Cat cable), D-502 (wall hatches become research task R-wall-hatch), D-503 (today's BOS-1 USB link behind a USB isolator, until BOS moves to a station bus set out in this step) and D-504 (a separate debug mode per station). New coordination files that supersede or add to cited sources: review/specs-s44-s45-s57-2026-12-22.md (eacef6b), which replaces review/phase2-batch2-fix-prs.md:480-512, the S57 entry the draft cited; review/delivery-basis-of-design-2026-12-22.md (cd27037), which states the machine links' heartbeat and stop rules; and family/R-wall-hatch.md (D-502). PR #236 (S57, head 74b00b2, open) implements D-495 to D-497 in KITT LINK; its diff was not read. Main has moved past 3aeddf1 to a67f632 (f6e0f61, d74a80a, a67f632). Those merges change files cited here (docs/ARCHITECTURE.md, docs/DEPLOYMENT_READINESS.md, docs/full-size-layout.md, docs/lap-test.md, docs/link-monitor.md, docs/permission-modes.md, services/pi_services/lap_scheduler.py, link_debug.py and supervised_lap.py) and remove webapp/ (D-493). Main citations stay at 3aeddf1 and were not re-located on a67f632.

Duplicate findings from different areas are merged under one id, and each keeps every area's citations. A finding whose citations were all re-read on 2026-12-22 is labelled "Verified (read 2026-12-22)". Where only some were re-read, the label names them, and the rest are "read in the area pass, not re-read". A part of a finding marked UNVERIFIED stays UNVERIFIED. Step 1 findings P5-1 to P5-54 stand as written and are referred to, not repeated, except where a step 2 action states that it amends one. Severity levels are SAFETY, MAJOR and MINOR. D-001 applies throughout: a link, check or setting that is not built or recorded counts as absent, and a state that is not proven fresh counts as unsafe. Money is in CAD. D-408 (four Megas on CAN for the test track) is the working assumption until this evaluation settles it (decisions.md:205, owner 2026-12-22). Q-044 (hut link, CAN or RS-485) is deferred until after Phase 5 (questions.md:153); P5-134 gives the facts and Ron's recommendation and does not decide it.

### Summary

As decided, the command station CSB1 is the only authority that moves trains (D-001, D-228). It sends commands two ways: DCC on the rails, which takes loco speeds, turnout throws and signal aspects to the decoders and to a 6N137 tap on each turnout node (D-320, D-412); and RailSync to the booster CSB1, which drives districts A1 and A2 (D-440). DCC is one-way. The only proof that a command was acted on is the node's point contacts, reported on CAN. Feedback returns on CAN: four turnout Megas, each with an MCP2515 and an ISO1042, on a Cat5e chain to a listen-only SH-C30G gateway on the Pi with no gateway heartbeat (D-397, D-400, D-408). The Pi sets the CSB1 lined latch from those reports (D-249). The Pi reaches the command station CSB1, the hut 0 Mega, the gateway, the four Rev H machines on J5 and BOS-1 over its USB ports only, with nothing on the header (D-267). Each of these links is required to be isolated: a USB isolator for the CSB1 and the hut 0 Mega (D-327), for the gateway (D-400 (3)) and for today's BOS-1 (D-503), and the on-board ISO7742DWR on Rev H J5 (D-333). None of the USB isolators is fitted, and the BOS-1 perfboard and board v1 depart from D-267 until BOS-1's isolator is fitted (step 1 P5-45). Because the Pi connects to other boards only through its USB ports (D-267), no Pi-to-board link can be wireless (Ron's reading of D-267). D-344 (3) bars wireless on riley316's elevator, fridge and lift purchases. Whether other radios on layout boards may run (a CSB1 access point, the ESP32-S3 radios on Rev H and BOS-1, a wireless keyboard) is open (PQ-105, PQ-118). On main today two links exist: the CSB1 at /dev/ttyUSB0, held by one program at a time in turn ("whichever program has it open"), and the hut 0 Mega at /dev/ttyACM0, owned by mega_feed. Live laps and drives are refused in code and the Throttle window is a dry run, so nothing on main can drive a train today, apart from prog_reader's `<R>` read, which pulses the motor of a loco on the programming track (main 3aeddf1 services/pi_services/prog_reader.py:11-12).

On paper the physical layers are sound: the CAN pinout, isolation and bit rate suit the test track and a 170 ft layout, and the ISO1042 dominant time-out works at 125 kbit/s. The gaps are in identity, freshness, ownership and safe states above those layers:
- No device has a stable name or proves its identity before the first write. Two CSB1 share a USB id, and so may four Rev H adapters, so a replug can send a power string or a GO to the wrong board (P5-101, P5-102). The four Rev H adapters may share one powered hub, so one hub fault drops every machine link at once (P5-152).
- No link spec states each machine's own safe state when the Pi falls silent; the unloader needs its pusher retracted and locked out and its plates released, not only a stop (D-425, D-482; P5-102).
- No CAN message set, node id rule or freshness rule exists, and a repeated frame can look fresh (P5-105, P5-106, P5-123).
- Until route c, Pi software is the only source of "lined" for EX-RAIL (D-249, D-400). The latch and Pi-alive refreshes have no port owner (P5-103, P5-104).
- No designed path takes block occupancy to EX-RAIL, so EX-RAIL has none with the Pi offline (P5-107).
- District-live proof counts edges and accepts DC-mode PWM, retry pulses and noise. A district with power and no DCC cannot receive any DCC stop (P5-108, P5-109).
- A booster trip cannot be latched, reported or restored by a person as D-441 requires. The DCC-EX documented booster script re-powers A1 and A2 on ONRAILSYNCON; KITT's booster script is not written, and whether ONRAILSYNCON exists in the shipped firmware is UNVERIFIED (P5-110). D-440 leaves no dedicated RailSync output (P5-127).
- The Wi-Fi state of both replacement CSB1 is unknown, and the no-wireless condition of D-344 does not name them (P5-111).
- D-375, widened by D-497 to every remote KITT LINK session, is enforced on main only in the supervised drive. S57 (PR #236, open) covers KITT LINK; the lap, the Throttle window and the port-owner sockets have no remote check (P5-112).
- The three IR emitters share one drive, so crosstalk can read a fouled turnout clear (P5-113).
- On a hung turnout Mega the servo keeps driving, and with the drawn 2N7000 the keep-alive cannot cut servo power (P5-121, step 1 P5-10).
- On each turnout Mega the readers share the MCP2515's SPI bus, and the only PN532 driver KITT has blocks for up to 200 ms per wait; the loop time cannot be shown to meet the keep-alive (P5-118, P5-119).
- The Pi takes the CSB1's `<H>` echo as the point position (P5-125).

Loss of DCC against loss of CAN: a dead district fails safe at the node (signals red, nothing lined) and is reported on CAN. A CAN loss leaves the node acting on DCC; the Pi unlatches at expiry. With the Pi also down, only the D-441 Pi-alive expiry stops a moving train, and the D-400 expiry withdraws lined; neither is built (P5-117).

D-408: from the communications side, the Mega node removes the I2C expanders and their hung-bus hazards, and its cost is the SPI bus shared with the readers. Neither board has a runtime USB link (D-439). The CAN rules are written so they do not depend on the board (P5-141).

Q-044: the five areas reach the same recommendation. CAN is the one bus for every sensing and turnout node, with the Pi listen-only. Pi-commanded machines, and stations the Pi must answer such as BOS-1, stay off that bus, on their own isolated links. D-503 asks this step to set out the station bus for BOS (CAN or RS-485 on Cat5e, D-501 (3)); P5-134 includes it. The facts are in P5-134 and PQ-114, for the owner to decide after Phase 5.

Owner questions are PQ-101 to PQ-123.

### Map of links

| Link | Ends | Medium | Isolation | Who writes | Failure behaviour |
|---|---|---|---|---|---|
| Command station CSB1 serial | Pi; command-station EX-CSB1 (CH340C 1a86:7523) | USB serial, 115200 (answered by the lost CSB1). /dev/ttyUSB0 by kernel name; /dev/kitt/csb1-serial is a commented-out example | ADuM3160 (D-327), not fitted | One holder at a time, in turn: lap, drive (exclusive), dispatcher, prog_reader, Throttle (dry run), each with an allowlist; DecoderPro by hand (main CLAUDE.md:81) | EOF gives LinkDown; nothing reopens; the loco keeps its speed (accepted gap). Dispatcher sends `<Q>` every 10 s, stale at 30 s; the drive confirms each `<t>` within 1 s and sends nothing at steady speed (P5-101, P5-103, P5-114, P5-136) |
| Booster CSB1 serial | Pi; booster EX-CSB1 (same USB id; serial number UNVERIFIED) | None required for operation (review/turnout-interlock-2026-12-21.md:116); USB for flashing only (P5-101 action 6) | A second isolator if linked (turnout-interlock:116) | Undefined | Not seen by the Pi; trips not reported (P5-110). If linked, opening its port can reset it through DTR and RTS (hardware/parts/ex-csb1.toml:21; P5-135) |
| RailSync | A command station output; booster RailSync input | Pair from a command station output (D-412); which output is not settled (P5-127) | TLP2361 on the booster input | Command station | The DCC-EX documented script re-powers on ONRAILSYNCON; KITT's script is not written (P5-110). On loss, only an ONRAILSYNCOFF handler acts, and none is in the repo. A loco or lit car bridging a command-station-to-booster gap is a short unless the booster is in phase (review/dcc-feed-to-nodes-2026-12-21.md:38; turnout-interlock:62; P5-143) |
| DCC to decoders | CSB1 outputs (B2 on the command station; A1, A2 on the booster; PROG) to loco decoders | Rails | Floats with each CSB1 supply (step 1) | EX-RAIL; the Pi through allowlisted serial strings | One-way. A district with power and no DCC reaches no decoder with any DCC packet; CV11 not recorded (P5-109) |
| DCC tap to turnout node | District bus to each turnout Mega (D3) | Pair through a 6N137 | 6N137 (step 1 P5-24) | CSB1: accessory and signal packets, 3 copies, not refreshed | Edge count reads PWM, retry pulses and noise as live (P5-108); no aspect re-send (P5-124); a lost throw is not re-sent (P5-125) |
| District presence to CSB1 | 6N137 detector per district (D-440) to CSB1 | Proposed MCP23017 on the CSB1 Qwiic I2C | 6N137 | Detector | Not designed and not on the BOM (step 1 P5-32); a polled expander cannot count edges and can keep a stale "live" (P5-108) |
| Keep-alive pulse | Turnout Mega D7 to the keep-alive timer, which switches servo V+, the lamp rail and the frog-enable coil | Wire on the node board (turnout-wiring.html:205-206, :241) | n/a | Mega loop | The pulse stops on a hang or reset and the three switches drop together; the drawn 2N7000 cannot switch the servo or lamp rail (step 1 P5-10); the servo keeps driving until then (P5-121) |
| Stop paths | A person to the latching TRACK POWER STOP (D-441); a person to each Rev H board's local STOP on J6 (D-287) | Wire | n/a | A person | TRACK POWER STOP not designed; D-441 requires it wired so release cannot restore stored speeds, and it is the only stop for a powered district with no DCC (P5-109). J6 is wired closed to run with a pull-down (PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:17). No design reports either stop to the Pi. Q-152 (open) proposes one e-stop loop that drops the boosters and every station motor |
| Turnout node CAN | Four turnout Megas (MCP2515, ISO1042) and the SH-C30G | Cat5e chain, S-9.7.1.1 pinout, 125 kbit/s proposed, terminators at both ends | ISO1042 at each node (1060 Vrms); isolated island (D-397) | Nodes only; Pi listen-only (D-400) | No message set or freshness rule (P5-105); id not unique (P5-106); a bus fault can reset nodes (P5-117); a babbling node can starve the bus (P5-140) |
| CAN gateway to Pi | SH-C30G (gs_usb) to Pi can0 | USB; can0 is a network interface, not a tty | USB isolator (D-400 (3)) plus the adapter's unrated barrier | No program; listen-only is set by the host | can0 disappears on USB loss; no Pi code reads it; listen-only is not restored after a replug (P5-115) |
| Hut 0 Mega serial | Pi; hut 0 Mega (16U2 2341:0042); Grove RFID reader on its Serial2 | USB serial, 115200, /dev/ttyACM0 by kernel name in the systemd unit | ADuM3160 (D-327), not fitted | mega_feed only: lamp letters, '?', bar letters | Mega reports every 1 s; DTR reset after 3 s of silence (at most 3 in 60 s); occupancy stale at 5 s and counted occupied; reopens every 2 s (P5-101, P5-135) |
| BD20 outputs | BD20 per block to the hut 0 Mega (merged O&M) or a turnout Mega (D-456); not settled (PQ-115) | Wire; open collector read with the Mega pull-up | BD20 transformer (not rated) | BD20 | An open lead reads CLEAR; occupancy reaches EX-RAIL only through the Pi (P5-107) |
| BD20 loop-back (D-378) | A Mega pin pulsing a wire through each BD20 | Wire | n/a | The Mega that reads the BD20 | Not designed (step 1 P5-29); without it a dead output or open lead reads CLEAR (P5-107) |
| Hut 0 I2C | Hut 0 Mega to PCA9685 temperature bar (0x43) and planned EPICAC boards | I2C | None (one board group) | kitt_mega | 3 ms timeout, OE dark, retry each second; no safety output after D-421 (P5-146) |
| Turnout Mega SPI | Mega to MCP2515 (CS D53) and about 3 PN532 readers (CS D22 to D24) | SPI on D50 to D52; 6-core shielded reader leads to block ends | None between the readers and the MCP2515 | Mega | A reader or lead fault silences CAN (P5-118); reader cable not specified (P5-120); loop time not shown (P5-119) |
| Turnout Mega local I/O | Mega to servo (D9), contacts, IR emitters (D10 carrier) and receivers, lamps (TBD62083), frog relays | Wire | Keep-alive switched rails | Mega | Shared emitter drive (P5-113); the servo keeps moving on a hung loop (P5-121); a lamp lead touching 0 V lights the lamp (P5-122); D31 is both a contact input and the route relay gate (P5-147) |
| Rev H machine links (elevator, fridge, unloader pusher, basket lift) | Pi to Rev H J5, one board per machine | USB-to-serial adapter per board, model not chosen, on a shared powered hub (P5-152); /dev/ttyUSB*; 115200 | ISO7742DWR on the board (D-333) | No Pi service exists. Protocol (Rev G only): GO, STOP, RESET, STATUS, PING. J5 also takes the unloader's S7 train-release and interlock data to the Pi (D-425, D-481) | Board sends HB every 1 s; no Pi heartbeat; an adapter unplug looks like an idle line; RESET homes the cart (P5-102, P5-137). Safe state on Pi silence not stated per machine: elevator and fridge barrel stop and latch (D-267, D-437); unloader pusher retracted and locked out (D-425) and plates released (D-482; Q-153 open) |
| Rev H local | ESP32-S3-Zero to TMC2209 (write-only UART) and sensor inputs | Wire | n/a | Board | A driver register reset is not seen; an open input reads HIGH (P5-149) |
| BOS-1 | Pi to the BOS-1 station | Perfboard: 3.3 V USB-to-serial adapter, ttyUSB*; v1.x: ESP32-S3 native USB, ttyACM* (UNVERIFIED); 9600. The owner asks whether BOS-1 can link by CAN or a Cat cable (D-501 (3)) | None on the perfboard or v1 (step 1 P5-45); a USB isolator is decided for today's link (D-503), not fitted | No Pi service exists. Protocol: OK, NO, DONE, CANCEL, TEST | HB both ways at 1 s; the station goes offline at 3.5 s; order ids restart at 1 (P5-138). Board v1 takes power from the Pi's USB, against D-242 and D-311 (step 1 P5-45) |
| RFID | PN532s on the turnout Megas (SPI, D-409); Grove reader on hut 0; BOS-1's PN532 on the station | No reader on Pi USB | n/a | n/a | Reports on CAN (D-409); read rate not checked against tag dwell (P5-148) |
| Wellness room hatches | Pi or CSB1 to a hatch board | Not designed. A Rev H per hatch on J5 is one option (review/delivery-basis-of-design-2026-12-22.md:275) | n/a | Open: through the Pi, from the CSB1 like a turnout, or both (Q-155) | Command path, obstruction and power-loss behaviour wait for research task R-wall-hatch (D-502) |
| Camera stream | A camera "from the beer train" to the Pi (main 3aeddf1 deploy/systemd/system/kitt-camera.service:2) | Not designed; a stream from a moving train implies a radio link | n/a | n/a | No decision covers it; listed under P5-111 |
| Display | Pi HDMI to the display | HDMI | n/a | display_dashboard.py shows simulated values | No data link (P5-151) |
| Keyboard and mouse | Operator to Pi; the lost Pi used a Logitech Unifying wireless set | 2.4 GHz receiver on USB | n/a | Operator; the lap's ON and GO answers are typed on it | Not named in D-344 (P5-111, PQ-118); keystrokes readable by any usbmon reader (P5-131) |
| Pi processes and sessions | KITT LINK, port owners, developer and remote sessions | Unix sockets (0600, no peer check), datagram taps, usbmon | Unix user only | Port owners | D-375 and D-497 enforced on main only in the drive; S57 (PR #236) open (P5-112); the tap is dropped when no listener runs (P5-107); usbmon exposes the keyboard (P5-131) |
| Pi network | Pi to the office network (git, NTP, SSH, Claude sessions) | Wi-Fi or Ethernet, not recorded | n/a | n/a | SSH and firewall not specified (P5-132); scheduled laps wait for NTP sync (P5-150) |
| Track lift link | Pi or a hut to the lift board | Not designed (Q-044) | n/a | n/a | Lift firmware on main fails unsafe (step 1 P5-15) |

Sources for the table are the citations in the findings named in each row, and those given in the row.

### Findings

**P5-101 (SAFETY). Every serial port is opened by kernel name, the udev rules are commented out, and several devices share an identity, so a reboot or replug can send commands to the wrong board.** The only udev file has example lines, all commented out, that match vendor and product only. The map's /dev/kitt/csb1-serial therefore does not exist. The defaults in use are kernel names: /dev/ttyUSB0 for the CSB1 in the CLAUDE.md port table, prog_reader, the KITT LINK holder scan and the Schedule tab's run line, and /dev/ttyACM0 for the Mega, fixed in the mega_feed unit file. .env.example also sets RFID_READER_PORT=/dev/ttyUSB0. The lap help and the KITT LINK schedule text tell the operator to pass `--port /dev/ttyUSB0`. Kernel names follow enumeration order, which the repo already records as a hazard. The planned fix C44 is not merged and needs the CSB1's port name.

The decided device set makes this worse:
- (a) Two EX-CSB1 are bought (D-402, D-440). Each has an on-board CH340C, 1a86:7523, and a CH340 has no serial number (widely published, UNVERIFIED), so the two are told apart only by USB port path. The booster needs no USB link, but one is suggested for trip reports. If both are on USB, the lap's clear and power-on strings, prog_reader's `<R>` and any later Pi-alive refresh can reach the booster, which runs the same firmware and accepts them.
- (b) Up to four Rev H boards each use their own USB-to-serial adapter on J5, on one hub. The adapter model is not chosen. BOS1_PROTOCOL.md asks for a udev rule on the adapter's serial number, which a CH340 does not have, and its example opens /dev/ttyUSB0, the CSB1's name, with pyserial and no lock.
- (c) BOS-1 v1.x links through the ESP32-S3-Zero's own USB, which would enumerate as /dev/ttyACM* (UNVERIFIED). If it comes up first, it takes /dev/ttyACM0 from the hut 0 Mega. mega_feed then writes '?' to it 3 s after opening and keeps it open indefinitely, because with no READY and no reset pending it never resets or gives up. The hut 0 Mega goes unread and its occupancy goes stale and counts as occupied, which is the safe direction. Board v1 also takes its power from the Pi's USB, against D-242 and D-311 (step 1 P5-45; PR #189 hardware/bos1/README.md:41-43). D-503 puts today's BOS-1 USB link behind a USB isolator, not yet fitted.
- (d) link_usbmon follows the first 1a86:7523 it finds, so with two CSB1 or any CH340 adapter, KITT LINK and prog_reader's PROG-current trigger may follow the wrong device. PR #122 already requires its RS-485 adapter to have its own USB id and a unique serial number, not a CH340 (1c1482b docs/full-layout-block-control.md:249-251).
- (e) The Rev H machines share one command set (GO, STOP, RESET). The only Pi protocol written announces "HELLO BOS-ELEV 1.0", so firmware reused on another machine gives the same name. If two machine ports swap, a GO meant for one machine moves another, including the unloader plates (D-482 pinch hazard).

No transport checks what is on the port before its first write. SerialTransport writes allowlisted strings to whatever device the path names, and the supervised lap sends its clear sequence after a settle read without confirming that the device is the command-station CSB1. Opening a port can reset the board (main CLAUDE.md:84). Cross-family mistakes are low risk: DCC-EX ignores text outside `<>` (UNVERIFIED) and the Rev H protocol answers unknown words with NAK. Same-family mistakes are a motion hazard: command station to booster, or one Rev H board to another. Whether a CH340 replugged while its old fd is still held returns as ttyUSB1 is UNVERIFIED.

Evidence: main deploy/udev/99-kitt-devices.rules:8-11; services/dispatch/map.example.toml:11; services/pi_services/dispatch_map.py:51; CLAUDE.md:77-89; services/pi_services/prog_reader.py:48; services/pi_services/mega_feed.py:16-19, :75, :81, :231, :360-361; deploy/systemd/user/kitt-mega-feed.service:32; services/pi_services/link_monitor.py:63; services/pi_services/lap_scheduler.py:859; services/pi_services/link_schedule.py:282; services/pi_services/.env.example:18; services/pi_services/link_usbmon.py:34, :111-127; services/pi_services/dccex_serial.py:204-216, :222-228, :251-269, :353-354; services/pi_services/supervised_lap.py:831-840; hardware/parts/ex-csb1.toml:21; docs/epicac.md:48, :126-131; docs/full-size-layout.md:245-248 (all main 3aeddf1). decisions.md:199 (D-402), :237 (D-440), :279 (D-482); review/turnout-interlock-2026-12-21.md:116, :166; review/phase2-batch2-fix-prs.md:860-866 (C44). PR #189 681375a firmware/bos1/BOS1_PROTOCOL.md:11, :59; firmware/beer_elevator/PI_PROTOCOL.md:27, :46-54; hardware/bos1/README.md:41-43. PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:36. #153 riley316 04:15:12 UTC 2026-12-20 (BOS-1 v1.1 link is the ESP32's own USB); #153 riley316 03:24:33 UTC 2026-12-21 (issuecomment-7900534264) and owner-login reply 03:35:37 UTC 2026-12-21 (issuecomment-7900713388) (one Rev H per machine, own adapter, shared hub). decisions.md:323 (D-311), :300 (D-503), :368 (D-242); PR #122 1c1482b docs/full-layout-block-control.md:249-251; system-review.md:293 (P5-45). Verified (read 2026-12-22) for ex-csb1.toml:21, CLAUDE.md:77-89, hardware/bos1/README.md:41-43, PR #160 README:36, the two #153 comments of 2026-12-21 and every decisions.md, system-review.md and PR #122 citation; the other citations read in the area pass, not re-read. Action, before any second USB serial device is connected to the replacement Pi:
1. Write deploy/udev/99-kitt-devices.rules with a /dev/kitt/<role> name for every link: csb1-cs, csb1-booster if linked, hut0-mega, elevator, fridge, pusher, basket-lift, bos1. Key a device that has a serial number on it; key a device with none (the CSB1's CH340, cheap adapters) on ID_PATH, the physical port, and label those Pi and hub ports. The port map replaces the two-row table in CLAUDE.md.
2. Every live open uses only a /dev/kitt name. Transports refuse /dev/ttyUSBn and /dev/ttyACMn in live mode. Correct the `--port` examples, the systemd unit, .env.example and CLAUDE.md:79-82.
3. Check identity before the first write and after every reopen. CSB1: tell the command station from the booster before any power or speed string, for example by a distinct EX-RAIL PRINT at start-up or the `<=>` track-mode reply (UNVERIFIED on the replacement firmware, H3). Mega: mega_feed sends nothing, not even '?', until the USB id matches 2341:0042 or a READY arrives. Rev H and BOS-1: P5-102. On a mismatch, close the port.
4. Buy J5 and BOS-1 adapters with unique serial numbers (FTDI or CP2102N class), not CH340. Correct BOS1_PROTOCOL.md:11 and :59 in #189.
5. link_usbmon selects the CSB1 by the same rule as the udev name, and C44 follows the port map.
6. Keep the booster CSB1 off the Pi except for flashing. This is a precondition for P5-135: opening a linked booster's port can reset it and clear a latched trip.
7. Bench check: unplug and replug a held CH340 and record the new name.
See PQ-101.

**P5-102 (SAFETY). The Rev H J5 protocol has no Pi heartbeat and no board identity, a Pi RESET makes the cart move, and no Pi-side owner or per-message movement list exists for any machine or for BOS-1.** Only the Rev G elevator protocol exists. The board sends HB every second. The Pi-to-board commands are GO, STOP, RESET, STATUS and PING. The protocol has no Pi heartbeat, so the D-267 stop on a missed Pi heartbeat has nothing to time against; step 1 P5-13 records that poll_pi() never checks for one. On J5 the board cannot detect a USB disconnect: the ISO7742DWR outputs go high when the far side is unpowered (D-287; TI datasheet not read), so a pulled adapter looks like an idle UART, and silence is the only signal. The PR #160 README still promises a stop "on a USB disconnect".

GO arms the cart. RESET clears STOPPED or FAULT, then the board restarts and homes, which is a movement caused by a Pi command with no person involved; P5-13 accepts RESET as a trigger for motion after start. STOP is never refused. Only the start-up HELLO names the board, with no role and no board tag, and STATUS gives state but no identity.

Devices that can move hardware on a Pi command: the elevator cart (D-265, D-294); the fridge barrel (D-437); the unloader plates, which close at up to 48 N and are unguarded (D-426, D-480, D-482); the gondola lift (D-426, D-427); and the track lift, which fails unsafe on main (D-435, step 1 P5-15). The four Rev H boards run related firmware on identical adapters, so GO on a swapped port moves the wrong machine. The pusher is the case D-425 locks out unless the Pi has confirmed the train stopped. BOS-1 has no actuator (step 1 P5-45); a TAP is a request, and any train movement comes from the Pi's delivery path.

No Pi service owns any of these ports on main. beer-delivery-runs.md lists the elevator service as NEW and gives an estimated 3 s for a lost heartbeat. KITT LINK's tap, holder scan and pane titles know two links only (csb1 and rfid), and so does the CLAUDE.md port table. D-002 already requires one owner per serial port and a new feature that needs a port it does not own to be off by default. D-375, widened by D-497, makes every remote KITT LINK session view only, and D-495 keeps every stop available in it, so each owner needs to know which messages move hardware; no such list exists. full-size-layout.md already asks for one owner per bus adapter and for a silent board to make its blocks UNKNOWN; nothing on the Pi does either. The D-425 interlock and the D-481 train interlock depend on this path: J5 takes the unloader's S7 train-release and interlock data to the Pi (D-425).

No link spec states what each machine does when the Pi falls silent. One stop-and-latch rule for every Rev H machine does not fit the unloader. D-425 requires the pusher to be retracted and locked out whenever the Pi has not confirmed the train stopped, and D-482 says that for the unloader plates "a stop that only cuts power is not enough", because a hand can stay trapped; the plates must release. Q-153 (open) asks the owner to confirm that the unloader's safe state on link loss, STOP or power loss is plates open and can lowered. The delivery basis of design records the elevator stop on a missed heartbeat or USB loss as decided (D-267, D-287) and not yet written in firmware, and lists the unloader lockout under D-425. The four J5 adapters may share one powered hub (#153 owner-login reply 03:35:37 UTC 2026-12-21), so silence from every machine at once is a hub fault, and each board must reach its own safe state on its own (P5-152). D-504 gives each station its own debug mode in KITT LINK, apart from the track debug mode; which interlock each station debug mode may relax is not yet stated.

Evidence: PR #189 681375a firmware/beer_elevator/PI_PROTOCOL.md:27, :40, :42, :46-54, :52, :56-66; firmware/beer_elevator/main.py:117, :342-344; firmware/bos1/BOS1_PROTOCOL.md:28-40. PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:16, :84-86. decisions.md:95 (D-225), :120 (D-265), :122 (D-267), :130 (D-333), :172 (D-375), :222 (D-425), :223 (D-426), :232 (D-435), :234 (D-437), :277 (D-480), :278 (D-481), :279 (D-482), :340 (D-294), :347 (D-287). system-review.md:212 (P5-13), :216 (P5-15), :293 (P5-45). main 3aeddf1 docs/beer-delivery-runs.md:151, :248; services/pi_services/link_tap.py:35; services/pi_services/link_monitor.py:63, :66-67; CLAUDE.md:22-23, :56-58, :77-82, :89; docs/full-size-layout.md:270-274. #153 riley316 03:24:33 UTC 2026-12-21 (Rev H for elevator, fridge, pusher and basket lift on J5); #173 owner-login 05:25:05 UTC 2026-12-21 (S7 and interlocks over J5); #173 riley316 00:07 UTC 2026-12-22 (issuecomment-7931187866, a bay for two Rev H boards); #153 owner-login 03:35:37 UTC 2026-12-21 (issuecomment-7900713388, shared powered hub). decisions.md:24 (D-002), :292 (D-495), :294 (D-497), :295 (D-498), :301 (D-504); questions.md:25 (Q-153), :24 (Q-154). review/delivery-basis-of-design-2026-12-22.md:38, :40, :290-291, :305-306, :355-356. Verified (read 2026-12-22) for every decisions.md and questions.md citation, system-review.md:212, :293, the delivery basis lines, PR #160 README:16-17 and the #153 comments of 2026-12-21; the other citations read in the area pass, not re-read. Action: before the Rev H firmware PR is approved, the protocol adds:
1. A Pi heartbeat line (HB or PING) at 1 s. When no Pi line arrives within a set time, the board goes to its own safe state and latches it. The safe state is stated per machine in its link spec: the elevator cart and the fridge barrel stop and latch STOPPED (D-267, D-437); the basket lift stops and latches; the unloader pusher is retracted and locked out (D-425) and the plates release as the R-unloader-pinch evaluation sets out (D-482; Q-153). riley316 proposes the timeout, and the owner approves it with the firmware stop (D-333).
2. An identity reply to PING and STATUS: role, NODE- tag (D-225) and firmware version.
3. RESET accepted only as a person's command at the Pi's own screen, relayed by the Pi, never from automation and never from a remote session (D-497); the board does not home until a separate GO-HOME or GO. This amends step 1 P5-13's action (system-review.md:212), which accepts "RESET or GO" as the trigger for motion after start. D-498 lets the delivery run's checklist, ON and GO prompts keep Enter defaults; it does not cover RESET. Q-154 (open) asks the owner for the related rule that no station moves after power-up or RESET until the Pi has confirmed the train state.

Write a link spec on the Pi for each machine and for BOS-1 before the link is used, under D-002. Each spec states the single owner program (off by default, CLAUDE.md:89), how it opens its /dev/kitt name (P5-101), the heartbeat each way and the device's own timeout, the device's safe state on Pi silence (item 1), the identity check on HELLO, the state shown on silence (UNKNOWN), its tap into KITT LINK, an exact allowlist, and which station debug mode (D-504), if any, may relax which interlock. Each Pi-to-device message is classed as stop (always allowed, from a local or a remote session; D-495 says a stop moves nothing), move (GO, RESET and any homing or cycle command) or display and read. The owner sends a move message only after the identity matches, the session is local under D-497 (P5-112) and the device's interlocks (D-425 for the unloader) pass, and logs who sent it and from which session. 3 s without a board HB, an unexpected HELLO or a reopen counts as STOPPED and unknown, so the train is held (D-001, D-425). Test-pin the message classes in each firmware PR. See PQ-102.

**P5-103 (SAFETY). The D-441 Pi-alive expiry and the D-400 and D-249 latch refresh need one standing CSB1 writer, and the port model has none.** D-441 requires an EX-RAIL Pi-alive expiry that stops every loco when the Pi stops refreshing it. D-400 requires the lined latch to expire unless the Pi refreshes it. D-249 and T-turnout-confirmation have the Pi's CSB1 port owner send `</ LATCH>` and `</ UNLATCH>` from within the drive and dispatch path. No single owner exists to send them:
- The CSB1 port belongs to "whichever program has it open", and CLAUDE.md lists a lap, the dispatcher, JMRI and the WebThrottle.
- The lap and the drive open it per run and close it after; the drive keeps it exclusively for the whole run.
- prog_reader borrows it whenever it is free.
- The dispatcher probes only every 10 s, and the drive sends nothing at steady speed.
- DecoderPro stays on the Pi on the same port, because PROG is on the command station (D-440).

Whenever the port changes hands, or DecoderPro has it, the refresh stops and every loco stops. That is the safe direction, but whether a train keeps running would depend on which program has the port. The allowlist has no LATCH, UNLATCH or Pi-alive string, and it can be widened only by an owner-approved PR (D-255). The writer also needs the CAN feedback, and there is no Pi-side CAN code (P5-115). The main risk is a refresher that proves only that a process is alive: if it keeps the CSB1 timer fed while the CAN feed, the hut 0 occupancy feed or the CSB1 replies are stale, the expiry never fires.

Evidence: decisions.md:24 (D-002), :110 (D-255), :197 (D-400), :237 (D-440), :238 (D-441), :360 (D-249). family/T-turnout-confirmation.md:26-35. review/can-pi-gateway-2026-12-21.md:122-124, :136-140. main 3aeddf1 CLAUDE.md:79-89, :97-98, :161-162; services/pi_services/dccex_serial.py:35-40; services/pi_services/prog_reader.py:5-17; services/pi_services/lap_scheduler.py:773-775; services/pi_services/supervised_drive.py:21-23, :1042-1052, :1381-1382; services/dispatch/map.example.toml:14; services/ (no match for can0, AF_CAN or SocketCAN). Read in the area pass, not re-read. Action: design one standing CSB1 broker on the mega_feed pattern, as a SAFETY design PR for the owner, before the D-249 EX-RAIL sketch change:
- It keeps the command-station port open permanently, with flock and TIOCEXCL, as CLAUDE.md:86-88 already requires.
- It is the only writer of the Pi-alive refresh and of LATCH and UNLATCH. The lap, the drive, the guardian path, the dispatcher and prog_reader become its clients, each with its own allowlist.
- It sends the refresh only while every input the CSB1 relies on is fresh: CSB1 replies within the probe period, the CAN node reports (P5-105, P5-115) and hut 0 occupancy (P5-107). Any stale input stops the refresh.
- The expiry is shorter than the shortest approach to a turnout or occupied block, with the refresh at no more than half of it. The command strings go through an owner-approved PR (D-255).
- DecoderPro programming runs only with the broker stopped and track power off, so the expiry stopping everything is the intended result.
- Bench test the expiry: kill the broker; pull the USB on each side of the isolator; stop the CAN feed; hang the Pi. Record the time to stop for each.

**P5-104 (SAFETY). Until route c, Pi software is the only source of "lined" for EX-RAIL, and the rules for what sets a latch are not written.** Under D-249 and D-400, EX-RAIL counts a turnout lined only while a latch set by the Pi is set. The Pi sets it from the node's CAN report. Until the CSB1-side bridge (route c) exists, Pi software is the only path for "lined". A Pi fault that sets the wrong latch, or keeps one set, lets an EX-RAIL sequence move a train over points that are not proven. The node forces its own signals red when its turnout is not lined, but EX-RAIL automation does not read the lamps, so that override does not stop a train a sequence is driving. The latch writer does not exist: main's Throttle refuses `</ LATCH>` and `</ UNLATCH>`, the dispatcher refuses them, and one owner for the CSB1 port is only "partly enforced". The Throttle's refusal is unconditional in code today, but its stated reason is that the block lasts "until the IR foul sensors are fitted", which records an intent to lift it. A LATCH typed by hand would set "lined" with no sensed position, which defeats D-249 and the rule below that only the broker sends LATCH. D-249 and D-400 already decide the first build: the Pi's CSB1 port owner sets the confirmation, route c is the later upgrade, and the latch expires on its own before any automated run. Step 1 P5-4 covers the expiry; this finding covers what sets the latch; P5-103 covers which process writes it. Evidence: decisions.md:197 (D-400), :360 (D-249); review/turnout-interlock-2026-12-21.md:409, :714-715, :721-722, :735; family/T-turnout-confirmation.md:24-33; main 3aeddf1 services/pi_services/throttle_modes.py:207, :228-229; docs/dispatch-design.md:36; docs/permission-modes.md:324, :329; system-review.md:181 (P5-4). Verified (read 2026-12-22) for decisions.md, throttle_modes.py:207, :228-229, dispatch-design.md:36 and permission-modes.md:324; the other citations read in the area pass, not re-read. Action: specify the latch writer in the T-turnout-confirmation design PR:
- one latch per turnout and position (T-turnout-confirmation.md:24);
- set only from a fresh, sequence-advanced state frame (P5-105) from the expected node id (P5-106), showing that position, IR clear and the district live;
- cleared on any other frame, on staleness, on any gateway error and at every start, with no cached state kept across a restart;
- the P5-103 broker is the only process whose allowlist includes `</ LATCH>`;
- tests with fakes for a duplicate id, a stale copy and a backward sequence.
Make the Throttle's LATCH and UNLATCH block permanent: change the reason at throttle_modes.py:228-229 so it no longer says "until the IR foul sensors are fitted", and pin the block with a unit test, in the next Throttle PR the owner approves. Record the owner's answer on the remaining restriction (PQ-103).

**P5-105 (SAFETY). No CAN message set, frame format or freshness rule exists for the turnout nodes.** Main still marks the bit rate and message format "TO CONFIRM". The node heartbeat and feedback timeouts are still to be set, and the report format waits on the bus choice. The only frame rules on record are proposals: a rolling sequence counter in every node frame, and every latch dropped on a reported overrun. Three CAN behaviours mean that the arrival of a frame does not prove it is fresh:
1. With a listen-only gateway, a node that is the only one powered gets no ACK and retransmits the same frame without end (can-pi-gateway:143, est.; ISO 11898-1 not read). What the gateway then delivers is UNVERIFIED. If a transmitter's ACK-error flag starts at the ACK delimiter, every receiver, the listen-only gateway included, sees a form error and discards the frame, so the Pi sees silence or error frames (Ron's reading of the standard, not read). If the gateway's controller delivers the frame anyway, the Pi receives copies of an old frame. Either way the node must count as stale or unknown.
2. The MCP2515 retransmits a pending frame by itself. That it keeps doing so while the Mega is in reset or hung is an inference (separate chip, own crystal), not bench-checked.
3. Frames can be lost between the bus and the Pi (SH-C30G buffer, USB, Pi load).

Under D-001 a stale "lined" or "clear" that looks fresh is the unsafe case. The data already assigned to CAN is safety data: position, IR, refusals, heartbeat and district-live; per-beam IR detail; reader faults and tags (D-409 condition 3); and on the full layout the BD20s read by the nearest node. Evidence: main 3aeddf1 docs/om/full-layout.md:20-21, :87, :135; docs/full-size-layout.md:297. family/T-turnout-confirmation.md:44. review/can-pi-gateway-2026-12-21.md:106, :122-124, :143. review/turnout-interlock-2026-12-21.md:422. PR #193 f984900 docs/turnout-clearance-sensors.md:216. decisions.md:23 (D-001), :206 (D-409), :244 (D-447). Verified (read 2026-12-22) for can-pi-gateway:143, PR #193 :216 and decisions.md:206; the other citations read in the area pass, not re-read. Action: before any node firmware is written (it belongs with the D-447 Mega version), a CAN message specification goes to main as a docs PR the owner approves. Minimum content:
- (a) 125 kbit/s and 11-bit identifiers. 11-bit is an estimate that keeps an LCC route c option open (can-pi-gateway:106).
- (b) Identifier = message class, then node id.
- (c) Safety data only in state frames: each frame states the full current state of its turnout (position, IR, district-live, keep-alive, refusal code), never a change alone.
- (d) A sequence counter that advances on every transmission and a boot counter that advances on every reset. The Pi counts a report fresh only if the sequence has advanced and the frame is within the max age (P5-123). A repeated or non-advancing sequence is stale.
- (e) A fixed report period, plus an immediate frame on any change.
- (f) RFID tags repeated in the following state frames as "last tag, age".
- (g) A diagnostic frame with reset cause, firmware build id, TEC, REC and bus-off count.
- (h) The node resets the MCP2515 over SPI first thing at boot (also P5-147).
- (i) Any gateway overflow or error frame drops every latch (can-pi-gateway:124).
Bench tests: one node alone with the gateway and no other ACKing node (record what the gateway delivers; the Pi must count that node stale or unknown either way); the Mega held in reset with a frame pending; a forced gateway overflow.

**P5-106 (SAFETY). Nothing makes a node's CAN id unique or proves which turnout a node reports.** No node id scheme exists. Whether the KS0002 Mega has a unique id the 2560 firmware can read is UNVERIFIED, so the id will be a firmware constant or a stored value. With two nodes on one id, frames sent at different times are accepted as one node, so T1's "lined" can stand for T2; frames sent at the same moment with different data cause bit errors and error frames for the whole bus, because arbitration does not separate identical identifiers (standard CAN behaviour; ISO 11898-1 not read). D-387 gives each turnout its own controller and its own confirmation, and a wrong id defeats that. The RS-485 proposals covered this case with a DIP-switch address plus the hut's serial number, so a duplicate shows at start-up, and a commissioning proof that board N sits at block N. The test-track Megas are tagged MEGA-NODE-TC-01 to -04 (D-444). No equivalent rule exists for CAN. Evidence: decisions.md:184 (D-387), :241 (D-444); main 3aeddf1 docs/full-size-layout.md:275-276, :287-288; docs/om/products.md:14; PR #122 1c1482b docs/full-layout-block-control.md:203-216. Read in the area pass, not re-read. Action: in the P5-105 specification:
- The node id equals the turnout id. It is written once to EEPROM at commissioning and reported with the D-444 tag and the firmware build id.
- The Pi accepts a node only when its id, tag and turnout match the inventory row.
- A sequence or boot counter that steps backward, or two interleaved sequences under one id, marks that id UNKNOWN and raises an alert.
- Commissioning, for each node and after any board swap: with servo power off, move each turnout's points by hand and confirm that only the expected id reports a change, and only for that turnout.

**P5-107 (SAFETY). No designed path takes block occupancy to EX-RAIL, where the BD20 outputs land is not settled, and the only Pi path today is a best-effort tap.** The route sequence has the CSB1 check by BD20 that the blocks on the route are clear, and the role list puts BD20 occupancy on the command station side. The planned wiring puts it on the Pi's side instead, and the landing point differs between records:
- The merged O&M (#147) wires each BD20 LOGIC to the hut 0 Mega (D24 to D29) through the sensor shield, with BD20 V+ from that Mega, and the delivery design confirms the BD20s go to hut 0 over USB and fails the arrival check as UNKNOWN when hut 0 is stale.
- D-456 puts each BD20 in the box nearest its block's feeder, which is a turnout box.
- The diagram leaves the landing open ("existing path, to confirm").
- On the full layout each block's BD20 is read by the nearest node and reported on CAN to the listen-only Pi, and the OCC lines mega_feed reads need a CAN replacement.

The BD20 output is open collector, read with the Mega's internal pull-up, so an open lead reads CLEAR; from a turnout box to hut 0 the lead runs across the table beside the track feeders. D-378's loop-back test is the agreed guard against a dead output and is not designed (step 1 P5-29).

mega_feed's only output on the Pi is the link tap, a non-blocking datagram that is dropped when no listener runs. Its listener is KITT LINK, which is not a safety device, and which runs occupancy.py. Staleness is handled there (a Mega reading is UNKNOWN after stale_s, 5 s), but no service-grade interface exists for the dispatcher, the delivery run service or the P5-103 broker, and nothing returns occupancy to the CSB1. In every case EX-RAIL gets occupancy only through the Pi, and no design says how, or what EX-RAIL does with the Pi offline. CLAUDE.md requires EX-RAIL to stay safe with the Pi offline, and D-001 counts unknown as occupied.

Evidence: review/turnout-interlock-2026-12-21.md:434, :495, :689, :697-698; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:228, :260. main 3aeddf1 docs/om/full-layout.md:20-21, :27, :31-32, :122-124; docs/om/installation.md:33-40, :66-79, :121; docs/test-track-sensors/README.md:45; docs/beer-delivery-runs.md:191, :278; firmware/arduino/kitt_mega/kitt_mega.ino:15-16; services/pi_services/mega_feed.py:1-6; services/pi_services/link_tap.py:8-12, :35; services/pi_services/occupancy.py:31-33, :168; CLAUDE.md:17-20, :75. decisions.md:23 (D-001), :96 (D-228), :175 (D-378), :253 (D-456). system-review.md:261 (P5-29), :466. Verified (read 2026-12-22) for decisions.md and system-review.md:466; the other citations read in the area pass, not re-read. Action: state the occupancy path in the system design before the D-447 Mega version. The landing and the EX-RAIL path are owner choices (PQ-115); the first two items are Ron's proposals until the owner answers. The merged O&M (#147) lands the BD20s on hut 0 today.
- Proposal: land each BD20 on the turnout Mega in its own box, on a short lead, and report it on CAN in the turnout's state frames (P5-105). Drive the D-378 loop-back from the same Mega, and grant CLEAR only on a passed loop-back newer than its period. Correct docs/om/installation.md (landing and supply) in its follow-up round.
- Proposal, for EX-RAIL, one of: (a) the Pi sets a positive, expiring "block clear" latch per block on the CSB1, under the P5-104 rules, so with the Pi offline every such block counts occupied and nothing runs; or (b) each BD20 output that EX-RAIL must see is wired to a CSB1 sensor input through an optocoupler powered from the CSB1 domain (step 1 P5-28's rule), so EX-RAIL keeps occupancy with the Pi offline. With a shield fitted the CSB1 has no free GPIO (hardware/parts/ex-csb1.toml:24), so (b) would need an expander, with the read-path problems in P5-108.
- If hut 0 keeps any BD20, mega_feed gets a defined consumer interface (a Unix socket with sequence-numbered, monotonic-timestamped OCC records) separate from the tap; occupancy logic runs in a service, with KITT LINK only displaying it; each consumer checks freshness; a lost hut 0 link marks every hut 0 block occupied; and the P5-103 refresh stops when the feed is stale.
- Bench case: Pi offline, an EX-RAIL route requested, the route refused.

**P5-108 (SAFETY). District-live proof counts edges, so it accepts waveforms that are not DCC, and the CSB1-side detectors have no read path that can tell DCC from a steady or PWM level.** D-412 rule 2 has the node count DCC edges and treat a steady level of either value as a dead district; rule 3 applies the same circuit to the CSB1-side detectors that D-440 requires per district. Edges also come from a CSB1 output in TrackManager DC or DCX mode (which the Throttle blocks because "DC modes run every loco uncontrolled"), from each CSB1 auto-retry pulse into a short (step 1 P5-3, inference), and from a noisy or intermittent tap. In each case the node would report its district live while no speed, stop, throw or aspect packet can be decoded. D-395 requires a "fresh DCC-presence proof".

The CSB1-side detectors are not on the BOM (step 1 P5-32). The only read path proposed is a 6N137 read on an MCP23017 on the CSB1's Qwiic I2C (J105, 3.3 V), as an EX-RAIL sensor. The interlock note says the output is "high only while DCC is present", but a 6N137 output follows the waveform, and no stage is described that turns it into a steady level. Problems with that path:
- A polled expander samples the opto output at the HAL poll rate. It sees a random level, cannot count edges, and so cannot tell DCC from a steady level (the P5-5 case) or from PWM.
- A hung or reset I2C bus, or a dead expander, leaves the EX-RAIL sensor at its last value unless the HAL marks the device failed. DCC-EX HAL behaviour on a runtime I2C error is UNVERIFIED.
- The bus would leave the CSB1 board on a cable to the detectors, which the nano note advises against.
- With a shield fitted, the CSB1 has no free GPIO for a direct input.
A stale or false "live" makes a dead district's blocks read CLEAR on their BD20s, against D-001 and D-395. A retriggerable monostable after the 6N137 (the local-bus area's proposal) gives a steady level from edges, which meets rule 2 as written, but it still accepts DC-mode PWM and retry pulses; only packet decoding rejects them.

Evidence: decisions.md:23 (D-001), :192 (D-395), :209 (D-412), :237 (D-440). review/dcc-feed-to-nodes-2026-12-21.md:33-35; review/turnout-interlock-2026-12-21.md:471, :485, :494; review/nano-node-lamps-i2c-can-2026-12-21.md:154. main 3aeddf1 services/pi_services/throttle_modes.py:224-225; hardware/parts/ex-csb1.toml:23-24. system-review.md:179 (P5-3), :183 (P5-5), :267 (P5-32). Verified (read 2026-12-22) for decisions.md, dcc-feed-to-nodes:33-35, turnout-interlock:494, throttle_modes.py:224-225, ex-csb1.toml:23-24 and system-review.md:179, :183; the other citations read in the area pass, not re-read. Action. The first item changes the rule D-412 records ("treats no DCC edges for a short window as a dead district") and rule 2 of review/dcc-feed-to-nodes-2026-12-21.md:34, both under D-395, so it is Ron's proposal for the owner (PQ-116):
- Proposal: define "live" as valid packets (preamble and checksum good) decoded at a minimum rate within a set window, not as edges. Node firmware counts good packets from NmraDcc's packet callback.
- On the CSB1 side, design a conditioning stage that gives a steady level only for decoded DCC (for example a small decoder with its own watchdog), and do not rely on an I2C poll of the raw opto output. If an expander path is kept: mount the expander at the CSB1 end of the cable; wire one expander input to a fixed reference so EX-RAIL can detect a stuck or reset bus; and write the EX-RAIL rule that any expander or bus error marks every district dead.
- Add the detectors and their conditioning parts to the BOM.
- Bench cases, each of which must read dead within the set window: DC-mode PWM; a retry pulse train into a short; steady DC of each polarity; an open tap; a noisy tap; SDA held low; the expander unplugged.

**P5-109 (SAFETY). A district with power and no DCC cannot receive any DCC stop, and whether D-438 stops a loco already moving there is decoder-specific (UNVERIFIED).** D-438 turns analog mode off (CV29 bit 2 off). What a decoder with analog mode off does on a steady DC level, on PWM or on a retry pulse train is decoder-specific: some decoders brake on DC, others may keep their last speed. No decoder manual or NMRA text was read, so this is UNVERIFIED for every roster decoder. On a district at a steady level, or with anything other than DCC on it, no speed packet and no e-stop reaches the loco. This happens on a booster with RailSync lost and no POWEROFF in ONRAILSYNCOFF (step 1 P5-5), or on a command station or booster ESP32 hang, where the output state is UNVERIFIED. NMRA defines a decoder packet time-out (CV11) that stops a decoder after a period with no valid packets. Nothing in the repo records CV11 for any roster loco, and whether the decoders support it is UNVERIFIED. The node turns its signals red (D-412), but a signal does not stop a train (step 1 P5-34). EX-RAIL ESTOP, the Pi's `<!>` and the supervised stop sequence reach only districts that have DCC. In this state the only stop that does not depend on the decoder is removing power. Evidence: decisions.md:209 (D-412), :235 (D-438), :238 (D-441); system-review.md:183 (P5-5), :271 (P5-34), :452; review/turnout-interlock-2026-12-21.md:57; main 3aeddf1 docs/lap-test.md:130. Verified (read 2026-12-22). Action:
1. At the D-438 programming session, read and record CV11 on every roster decoder, set a few seconds where it is supported, and record decoders that do not support it. In the same record, state each decoder's behaviour on a steady DC level and on PWM with analog mode off, from its manual or a bench check.
2. Proposal, for the owner (PQ-117), because it replaces the handler in the interlock note ("stops trains in and towards that district", turnout-interlock:494): make the reaction to a dead district a power removal on that district: on the command station, a district-dead event from the P5-108 detectors runs POWEROFF on that output; on the booster, ONRAILSYNCOFF powers both outputs off.
3. With the owner's yes, record on the bench each CSB1's output state with a meter and scope when its firmware hangs and when RailSync is removed.
4. The latching TRACK POWER STOP (D-441) stays the person's stop for this case.

**P5-110 (SAFETY). Booster districts A1 and A2 cannot meet D-441 as designed: nothing can latch, report or restore a booster trip, and the documented booster script re-powers on RailSync by itself.** D-441 requires that after a trip the district latches off, EX-RAIL sets its locos to speed 0, and power returns only on a person's command. The DCC-EX documented booster script uses ONRAILSYNCON to set the outputs to BOOST and power them (turnout-interlock:57), and the DCC-EX store says the CSB1 configures itself as a booster when RailSync is detected; the interlock note says to treat the script as required (:58). KITT's booster script is not written: a search of main 3aeddf1 finds no BOOSTER_INPUT, ONRAILSYNCON or ONRAILSYNCOFF. Whether ONRAILSYNCON exists in the firmware that will run is UNVERIFIED (:589). A booster running the documented script would re-power A1 and A2 whenever RailSync returns, with no person's command at the booster, and the command station's stored speeds would resume through it. RailSync returns after each retry pulse of the output that feeds it (step 1 P5-3, P5-127) and after any break in the RailSync pair. The booster sees only RailSync (:476), so it cannot tell a person's restore at the command station from a RailSync pair that breaks and reconnects, or from a retry on the feeding output. A trip on A1 or A2 stays inside the booster: RailSync has no return path, whether ONOVERLOAD fires on a booster is UNVERIFIED, and the booster needs no USB link, so a person has no way to restore a latched booster district and the command station has no way to zero "its locos". The command station's EX-RAIL has no map of which loco is in which district (no occupancy input in the sketch). D-440 names the ONRAILSYNCOFF handler as a precondition but says nothing about ONRAILSYNCON or how a booster district is restored. Evidence: decisions.md:237 (D-440), :238 (D-441); review/turnout-interlock-2026-12-21.md:57, :58, :91, :116, :476, :589; system-review.md:179 (P5-3); main 3aeddf1 kitt/ex-csb1/myAutomation.ino:10-11 (and no match for BOOSTER_INPUT or ONRAILSYNC on main). Verified (read 2026-12-22). Action: write KITT's booster script, through an owner-approved PR, so that ONRAILSYNCOFF powers both outputs off and ONOVERLOAD latches the output off with no auto-retry. How a latched booster district is restored, and so what ONRAILSYNCON may do, follows the owner's answer to PQ-104; until then ONRAILSYNCON does not power on by itself. Whatever the answer, a RailSync break or a retry on the feeding output must not restore a booster district (D-441), so the RailSync pair is fixed in place and the feeding output has auto-retry disabled (PQ-111). What the command station does on any district-dead event follows the owner's answer to PQ-117. Write the restore into the drill once decided.

**P5-111 (SAFETY). The no-wireless condition is not checked on either replacement CSB1 or on the ESP32 boards, the booster has no KITT configuration, and the rule is worded per purchase.** The CSB1 is the only authority for motion (D-001). Each board has an ESP32-WROOM-32E module with an on-board antenna. KITT's command station config turns Wi-Fi and Ethernet off, a test pins it, and myAutomation.ino relies on Wi-Fi being off so that no phone throttle such as Engine Driver can reach the CSB1. That config takes effect only once flashed, which needs the owner's yes and a firmware backup first. The replacement boards arrive with the maker's firmware, whose version (H3) and Wi-Fi state were not read. The booster runs EX-CommandStation with its own config (BOOSTER_INPUT, WIFI_LED) and EX-RAIL script, and neither is on main; a search of main finds no BOOSTER_INPUT, ONRAILSYNCON or ONRAILSYNCOFF. The interlock note suggests asking the seller to ship the booster configured. If either board runs an access point with a throttle server, anyone in the open office can drive trains or switch power with no Pi, allowlist, speed caps, stop sequence or logs; a booster reachable from a phone could set an output to MAIN and generate its own DCC on A1 or A2, a second authority against D-001 and D-228. Whether DCC-EX's optional Bluetooth serial is off by default was not read. D-451 lets power return once the isolators are procured, so this check falls before the first power-on.

D-267 already decides that the Pi connects to other boards only through its USB ports, so no Pi-to-board link can be wireless (Ron's reading of D-267, decisions.md:122). D-344 (3) forbids wireless communication for riley316's elevator, fridge and lift purchases; D-377 and D-435 repeat it. Neither decision names a board's own radio when it is not a Pi link: a CSB1 access point, the Bluetooth of a CSB1 or the Pi, or the ESP32-S3 radios on BOS-1 and the unloader's boards. D-501 (1) defers the web ordering app, so ordering for now is from KITT LINK in person or from BOS-1 only. Radio-capable boards in the design: the Pi 5 (Wi-Fi and Bluetooth; published specification, not read); both CSB1; every Rev H board and BOS-1 (ESP32-S3-Zero, Wi-Fi and BLE). The fridge was first planned on an ESP32. The #189 firmware imports no network module, so the ESP32-S3 radios are off only because the firmware never starts them; no rule or test checks this, and whether boot.py enables WLAN or WebREPL is not known. Files on main still plan wireless: firmware/README.md (MicroPython ESP32 nodes, UART-to-MQTT gateways), fridge_controller.ino:3 ("onboard WiFi", step 1 P5-42), epicac.md:55 (a board on Wi-Fi/MQTT), full-size-layout.md:369 ("wired or Wi-Fi") and kitt-camera.service:2 (a camera stream "from the beer train"). The lost Pi used a Logitech Unifying wireless keyboard and mouse, and the lap's ON and GO answers are typed on it; D-344 does not say whether the rule covers that input. The PN532 readers are 13.56 MHz radio sensors the owner approved (D-409, D-410), so the rule's wording needs to name RFID sensing as allowed.

Evidence: main 3aeddf1 kitt/ex-csb1/myConfig.h:20-22; kitt/ex-csb1/myAutomation.ino:58-59; tests/unit/test_lap_scheduler.py:365-370; hardware/parts/ex-csb1.toml:17-18, :25; CLAUDE.md:56-58, :127-130; docs/hardware-reference.md:32; firmware/README.md:5-6, :17, :46; firmware/fridge_controller/fridge_controller.ino:3; docs/epicac.md:55; docs/full-size-layout.md:369; deploy/systemd/system/kitt-camera.service:2. decisions.md:23 (D-001), :96 (D-228), :141 (D-344), :174 (D-377), :199 (D-402), :206 (D-409), :207 (D-410), :232 (D-435), :237 (D-440), :248 (D-451). review/turnout-interlock-2026-12-21.md:57, :59, :66-69, :116. system-review.md:287 (P5-42). PR #189 681375a firmware/bos1/main.py:20-23; firmware/beer_elevator/main.py:24-26; hardware/bos1/README.md:18. PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:15. #172 body (riley316, 2026-12-20): control intended to be an ESP32 with MicroPython. decisions.md:122 (D-267), :298 (D-501). Verified (read 2026-12-22) for decisions.md:122, :141, :206, :207, :237, :298, hardware/parts/ex-csb1.toml:17-18, :25, kitt-camera.service:2, turnout-interlock:57, :59, :116 and PR #160 README:15; the other citations read in the area pass, not re-read. Action, before track power:
- Add the booster's config to main (BOOSTER_INPUT, ENABLE_WIFI false, ENABLE_ETHERNET false) with its EX-RAIL script and the P5-110 handlers, under the same pinned test, through an owner-approved PR.
- On each CSB1, with the feeders unplugged: read the start banner, scan for a DCC-EX access point, then, with the owner's yes and a firmware backup (CLAUDE.md:128-130), flash KITT's config before any rail is connected. Record the banner and scan result for each board in ex-csb1.toml.
- Each MicroPython board's boot.py turns WLAN (STA and AP) and Bluetooth off explicitly, with no WebREPL, and the firmware PRs include that file. A phone scan at commissioning shows no access point from any ESP32 board.
- Add a CI test that fails if any firmware under firmware/ imports network, bluetooth, espnow or webrepl.
- The keyboard for the ON and GO answers, and the Pi's Bluetooth, per the owner's answer to PQ-118 (Ron advises a wired keyboard and Bluetooth off).
- Correct the files listed above in their next PR round.
See PQ-105, PQ-106 and PQ-118. The Pi's own Wi-Fi is in PQ-113.

**P5-112 (SAFETY). D-375, widened by D-497, is enforced on main only in the supervised drive; S57 (PR #236, open) covers KITT LINK, while the lap, the Throttle window, the port-owner sockets and a shell outside KITT LINK have no remote check, and a new or unlisted screen-sharing server is not detected.** D-375 allows developer mode from a remote session, but such a session must not move anything. D-497 widens this: every remote KITT LINK session is view only, in every mode (normal, admin and developer). Remote means SSH, tmux, screen, mosh or a running screen-sharing server, which counts as remote even with no viewer connected, so a session at the Pi's own screen is view only while such a server runs (D-496). The refusals are train control, throttle debug, turnout or servo moves, orders, MUTE, HALT acknowledgements, blocks confirmed by eye, order requeues and backup restores; every stop stays available (D-495). On main the only remote check is in supervised_drive.py, which looks at environment variables and walks the parent processes and does not look for screen-sharing servers; its own docstring says a remote desktop looks like a local terminal and is caught only by checklist item 6, "You can see the whole oval from this keyboard". Developer mode itself has no remote check: `dev` plus the Pi password is enough. permission-modes.md records "Nothing refuses SSH or X forwarding", and its N14 row still says developer mode is refused remotely, best effort. Its 4.2 bullet says screen sharing "can only be detected by looking for those servers, and a new one would not be caught". The S57 spec (review/specs-s44-s45-s57-2026-12-22.md, eacef6b) replaces review/phase2-batch2-fix-prs.md:480-512, rewrites S57 to "allow, read-only", adds a scan for known screen-sharing servers and a latch, and leaves outside S57 the drive, the lap and the Throttle window started from a remote shell without KITT LINK. The spec predates D-497 and limits the refusal to developer mode; PR #236 (head 74b00b2, open) is titled for D-495 to D-497, and its diff was not read. Starting and answering the supervised lap needs developer mode; KITT LINK runs the lap in its own terminal widget or in lxterminal, so the lap sees a local terminal even when KITT LINK is viewed over VNC or Raspberry Pi Connect, and the lap checks only that stdin is a TTY. The port owners' control sockets accept any process of the same Unix user: the lap control socket and the mega_feed lamp socket are 0600 with no peer check. The D-223 intent path (up, down, stop, finish, estop) is not built (D-279) and would follow the same pattern. The owner runs Claude sessions on the Pi, and a shell of that user can open /dev/ttyUSB0 directly. Nothing moves today only because live laps and drives are refused in code and the Throttle window is a dry run; the gap opens as soon as D-302 and D-323 lift or the Throttle window is armed. Evidence: decisions.md:93 (D-223), :172 (D-375), :292 (D-495), :293 (D-496), :294 (D-497), :355 (D-279); questions.md:183 (Q-047 note: the owner runs Claude sessions on the Pi); review/specs-s44-s45-s57-2026-12-22.md:3-4, :201, :204-205, :209, :211, :240-241 (S57). PR #236 74b00b2 (title only). main 3aeddf1 services/pi_services/supervised_drive.py:28-33, :250-254, :286-300; docs/supervised-drive.md:32-33, :110-111; services/pi_services/kitt_admin.py:709-713; docs/permission-modes.md:139, :330, :355-361; docs/link-monitor.md:288-292; services/pi_services/link_debug.py:4-7, :42; services/pi_services/lap_scheduler.py:675-676, :698-701; services/pi_services/throttle_gui.py:3-5, :79; services/pi_services/kitt_mute.py:16-19, :162-165; services/pi_services/mega_feed.py:494-502. Verified (read 2026-12-22) for every decisions.md and questions.md citation, the S57 spec lines, PR #236's head and title, and permission-modes.md:330, :355-361; the other main citations read in the area pass, not re-read. Action: enforce D-375 as widened by D-497 in the processes that write to devices, not only in KITT LINK, before D-302 or D-323 lifts or the Throttle window is armed:
1. Every request that can cause movement or change state is refused unless the requesting process is local by the D-497 definition: no SSH, mosh, tmux or screen ancestor or environment, and no screen-sharing server running (D-496). The refusal list is D-497's, plus machine GO and RESET (P5-102). This covers the lap start and its ON and GO answers, drive intents, Throttle sends, the machine and BOS-1 owners and order paths. Every stop stays allowed from any session (D-495).
2. Port-owner sockets read the peer with SO_PEERCRED and apply (1) to that peer.
3. A scan by known process names misses a new or renamed server (permission-modes.md:358-360). Whether any screen-sharing server may be installed on the KITT Pi at all is the open question in PQ-107.
4. S57 per the spec at eacef6b and D-495 to D-497, as built in PR #236 (open). The lap, the drive and the Throttle window started from a shell outside KITT LINK need the same check, in their own PR (specs:240).
See PQ-107.

**P5-113 (SAFETY). The diagram drives all three IR emitters from one carrier and one MOSFET, so a fouled beam can read CLEAR through crosstalk.** The diagram puts the 38 kHz carrier on D10 (Timer2), and that pin "drives the emitter MOSFET"; the cable schedule says "Emitters through a MOSFET", one drive for all three. PR #193 section 4.3 item 1 explains the problem with a shared drive: a receiver whose own beam is blocked can still see a neighbouring emitter and read CLEAR, which it calls "the unsafe direction". Driving each emitter on its own, in turn, makes the emitter-off test catch crosstalk. Owner question N3 (per-beam or shared drive) has no answer in decisions.md; D-416 settled only the receiver pair and the carrier source. The emitters are rated for a 12 m barrier and the beam here is under 0.1 m, so the stray-light margin is large (inference). Under D-001 and D-204, a foul that reads CLEAR lets a throw drive the points into a car. The Mega has about 19 free digital pins, so per-beam drive costs no pin budget. Evidence: review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:222, :239, :242; PR #193 f984900 docs/turnout-clearance-sensors.md:92, :113, :129-141, :178-183, :334; decisions.md:23 (D-001), :74 (D-204), :213 (D-416). Read in the area pass, not re-read. Action: use per-beam emitter drive on the turnout Mega: three enable pins, each gating the shared D10 carrier into its own emitter transistor. The IR cycle fires one emitter per slot and reads all three receivers in every slot; a receiver that sees a beam other than its own reads UNKNOWN. Bench case: each emitter on alone, and the other two receivers must read no beam. See PQ-108.

**P5-114 (MAJOR). The supervised lap and the dispatcher open the CSB1 without TIOCEXCL, and the lap does not check for other holders.** CLAUDE.md:86 says owners use flock plus TIOCEXCL on the CSB1. SerialTransport sets TIOCEXCL only when exclusive=True. The supervised lap keeps exclusive off "exactly as before", and so does the live dispatcher. A program that does not use flock (DecoderPro, a serial monitor, Web Serial, or the pyserial example in BOS1_PROTOCOL.md:59) can share the byte stream. The drive closes that gap with TIOCEXCL and a holder check after the open; the lap has neither. If another reader takes the CSB1's start-up banner or `<p0>`, the lap's restart checks before and after ON can miss a restart. CLAUDE.md:81 still lists JMRI and the WebThrottle as normal owners. Live laps are refused today (D-481, D-302). Evidence: main 3aeddf1 CLAUDE.md:81, :86; services/pi_services/dccex_serial.py:189, :224-228, :353-354; services/pi_services/lap_scheduler.py:382-384, :773-775; services/pi_services/supervised_drive.py:1168-1174, :1381-1382; services/pi_services/supervised_lap.py:831-850; PR #189 681375a firmware/bos1/BOS1_PROTOCOL.md:59; decisions.md:278 (D-481), :332 (D-302). Read in the area pass, not re-read. Action: in the fix PR that follows the P5-103 design, open the lap and the dispatcher with exclusive=True and the SoleOwnerPort holder check. Correct CLAUDE.md:81: DecoderPro only, with track power off and no KITT program running. Add a unit test asserting that every live CSB1 transport is exclusive.

**P5-115 (MAJOR). No Pi-side CAN reader or can0 owner exists, and listen-only is host configuration that nothing on main sets, checks or restores after a replug.** D-400 sets the SH-C30G as listen-only behind the USB isolator, with no gateway heartbeat. Listen-only is set by the host; no bought adapter enforces it in hardware, so D-228 depends on the Pi configuration: ListenOnly=yes in systemd-networkd, a start-up check, and no Pi service opening a transmit socket. Whether the KITT Pi uses systemd-networkd or NetworkManager is UNVERIFIED. A search of services, deploy, kitt, firmware and docs on main finds no can0, AF_CAN, SocketCAN, gs_usb or slcan. The om page asks where the reader lives and says mega_feed's OCC and TAG lines need a CAN replacement. can0 comes and goes with USB re-enumeration ("USB loss removes can0"). If it comes back up by a plain `ip link` command, it does so without listen-only, and the gateway then ACKs frames and sends error frames, against D-400 (2). A user with sudo can also turn listen-only off. can0 is a network interface, not a tty, so flock does not apply and any number of processes may read it. The reverse risk: a reader waiting on a socket after can0 has gone may see silence, not an error; it must then treat every node as unknown and drop every latch. The Pi sees controller overflow and bus errors only if the reader subscribes to error frames (the SocketCAN error filter; Linux documentation not read). Evidence: decisions.md:96 (D-228), :197 (D-400); review/can-pi-gateway-2026-12-21.md:16, :34-35, :124, :135, :162, :164-168; main 3aeddf1 docs/om/full-layout.md:116-118, :122-124; CLAUDE.md:77. Read in the area pass, not re-read. Action:
- Add a deploy file that brings can0 up only in listen-only mode at 125 kbit/s: a systemd-networkd .network with ListenOnly=yes matched on the adapter's USB path, or a udev rule that runs one checked script. Nothing else may bring can0 up.
- Before the nodes are powered with the Pi, a design PR for one owner program for can0 (the CAN successor to mega_feed). It refuses to start, and raises an alarm, unless `ip -details link show can0` reports LISTEN-ONLY at 125000; it re-checks on a period and on every interface change; it never writes a frame; it subscribes to error frames and drops every latch on overflow or a bus error; it treats interface loss, or no frame from a node within its report period, as that node unknown and stops the P5-103 refresh; it decodes frames into the occupancy, foul_ir, turnout and RFID inputs under the P5-105 rules; and it runs dry by default.
- On receipt of the adapter, run the checks in can-pi-gateway:164-168 (open point 8).

**P5-116 (MAJOR). The Pi is kept from commanding a node over CAN only by host configuration and by nothing being written yet, and it can cause a throw through the CSB1 by design.** Over CAN: a Pi service that opens can0 in normal mode can transmit any frame (P5-115). D-400 removed the gateway heartbeat, so no node function needs to receive a frame, but no record requires nodes to ignore received frames. Two open proposals would put Pi-to-node messages on a bus: street lamp switching from the Pi over CAN, and PR #121's Pi-to-hut LOCK, UNLOCK, ASPECT, APPROACH, OS and STOPPED lines, which PR #121 defines for the hut link. Either, if sent on the node CAN bus, makes the Pi a transmitter there, against D-400 (2); which bus the hut link uses is Q-044, still open. D-396 left the street lamp switching path open (CAN or DCC), with Ron's advice then CAN; that advice predates D-400 (2), under which a Pi-to-node lamp message needs a transmitting gateway. The interlock note asks the owner the same question (turnout-interlock:740). Through the CSB1: the Throttle allows `<T id 0|1>` by hand after a Pi-side IR check; the dispatcher refuses `<T>`; EX-RAIL routes started with `</ START n>` throw turnouts through EX-RAIL, and the Throttle refuses routes that set turnouts. A node cannot tell a throw EX-RAIL started from one the Pi asked for; it applies its IR and route-in-use checks to every DCC path. D-228 does not mention a by-hand throw sent through the Pi. Evidence: review/can-pi-gateway-2026-12-21.md:35; decisions.md:96 (D-228), :197 (D-400); review/turnout-interlock-2026-12-21.md:418, :740; PR #121 d41f9a7 docs/dcc-accessory-turnouts.md:262-267; main 3aeddf1 services/pi_services/throttle_modes.py:256, :361-367, :378-387; docs/dispatch-design.md:36; PR #193 f984900 docs/turnout-clearance-sensors.md:216. decisions.md:193 (D-396). Verified (read 2026-12-22). Action: node firmware rule: the MCP2515 acceptance masks and filters reject every identifier, and the firmware has no receive handler; the node still ACKs in normal mode. Bench test: send frames at every identifier from a second, active adapter and show that no state changes. Any future Pi-to-node function goes to the owner as a change to D-400. Ron's recommendation for the street lamps is DCC accessory packets from EX-RAIL, the same path as aspects (D-320), for the owner to decide (PQ-119). On receipt, check whether the Pi kernel drops transmit requests on a listen-only interface (UNVERIFIED). See PQ-109 and PQ-119.

**P5-117 (MAJOR). A fault on the CAN bus can reset every node it touches, and since D-400 nothing defines what a node does when its CAN link fails.** Layer 3 feeds the watchdog "only from the main loop after every I2C and CAN check passes", the nano note sets the same rule, and adds a boot lock after N resets in a row. "CAN check" is not defined. If it includes bus state, a fault on the feedback bus stops the watchdog feed on the nodes it affects: a cut cable, a missing terminator, a lone node with no ACK, or bus-off. Those nodes reset and then boot-lock, and the keep-alive drops on each: frog dead, lamps dark, servo power off (D-397). A fault on a bus that is for feedback only then removes local control, which conflicts with D-400's rule that the nodes do not depend on the gateway; a dead frog under a moving loco stalls it. Bus-off itself is short: the MCP2515 recovers after 128 x 11 recessive bits, 11.3 ms at 125 kbit/s. Whether the chosen MCP2515 library blocks on a dead bus is UNVERIFIED. The nano table's node actions on bus-off and cable cut rely on a gateway heartbeat that no longer exists (step 1 P5-54), and its open point 4 asks what a node does when the heartbeat is lost; nothing has replaced it.

Loss of DCC against loss of CAN, from the sources. DCC brings commands and aspects into a node, and CAN takes its reports out (D-228).
1. DCC lost at a node (dead district or cut tap), CAN working: no throws, stale aspects, red signals, lined lost, and the node reports its district dead on CAN (D-412). The CSB1 learns of it only through the Pi unless it has its own detectors (step 1 P5-32).
2. CAN lost at a node, DCC working: the node keeps throwing points and showing aspects received on DCC. Its lined reports stop, the Pi unlatches at expiry, EX-RAIL then withdraws the proceed, and the node's aspect window runs out (P5-124). This needs a running Pi, or the D-400 CSB1 expiry, which is not built (step 1 P5-4).
3. Both lost, or CAN lost with the Pi down: only the D-441 Pi-alive expiry stops a moving train; the D-400 expiry withdraws "lined", so EX-RAIL grants no new route through the turnout. Neither is built (step 1 P5-4).
If the BD20s land on the nodes (P5-107), a CAN loss is an occupancy loss as well. A node can still detect that it cannot transmit (error counters, bus-off).

Evidence: review/turnout-interlock-2026-12-21.md:409, :420, :422, :430; review/nano-node-lamps-i2c-can-2026-12-21.md:141, :151, :186, :195, :245, :248, :258; review/can-pi-gateway-2026-12-21.md:136-140, :143-144; decisions.md:96 (D-228), :194 (D-397), :197 (D-400), :209 (D-412), :238 (D-441), :244 (D-447); system-review.md:181 (P5-4), :267 (P5-32), :273 (P5-35), :311-320 (P5-54), :466; main 3aeddf1 docs/om/full-layout.md:28, :51-52, :116. Read in the area pass, not re-read. Action: write the failure table above into the Mega NODE-TC design (D-447), and define:
- The "CAN check" that gates the watchdog is the MCP2515's own health over SPI (configuration registers read back, mode correct), not bus state.
- TEC, REC, error passive, bus-off and a missing ACK are counted and reported. They never stop the keep-alive or the watchdog feed.
- Every CAN call is non-blocking and bounded in time.
- A local rule that does not need the gateway: on repeated bus-off, error-passive for longer than a set time, or no successful transmission for longer than the Pi's max age, the node forces its signals red (an override that can only lower an aspect) and reports nothing as lined, and it keeps local turnout control.
- Bench tests with at least two active nodes (step 1 P5-35): CAN_H shorted to CAN_L; cable open; both terminators removed; one node alone. Loop time and keep-alive must not change in any of them.
- Keep the D-400 latch expiry and the D-441 Pi-alive expiry as preconditions for any automated run.

**P5-118 (MAJOR). The PN532 readers share the MCP2515's SPI bus on each turnout Mega, so a fault in a reader or its roadbed lead silences the node on CAN, and D-409 condition 3 cannot be met as drawn.** On each Mega, the MCP2515 (CS D53) and about 3 PN532 readers (CS D22 to D24) share D50 to D52. The reader leads are 6-core and run to boards in the roadbed at the block ends (D-456, three readers per box); SPI beyond about 0.5 m is a bench item (D-409 condition 5). Faults that load or drive SCK, MOSI or MISO corrupt every SPI transfer, the MCP2515's included: a core shorted to 0 V or 5 V or a crushed cable; a reader whose MISO does not go high impedance when deselected (UNVERIFIED for the red PN532 V3 board); or a reader with its 5 V rail off, back-powered from SCK, MOSI and SS through its input protection (inference). The node then goes silent on CAN; the Pi expires the latch and marks the turnout UNKNOWN (D-249, D-400), which is the safe direction. But the node cannot report the reader fault that D-409 condition 3 requires, a reader fault takes the turnout out of service, against condition 3 ("never changes turnout, frog, lamp or lined state"), and under the rule in P5-117 the node may reset. Other facts: whether the red PN532 V3 can connect to a 5 V Mega directly is open; the firmware switches bit order per device with SPI.beginTransaction; the nano note keeps all SPI traffic out of ISRs; on the Nano design the SPI served only the MCP2515, because the readers were on separate controllers. Alternatives on the Mega: Serial1 to Serial3 are free, and the PN532 board supports HSU, for which no firmware exists; and the ATmega2560 USARTs have a master SPI mode (datasheet not read: UNVERIFIED). Evidence: review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:157, :207, :225, :233-235, :259; review/rfid-bom-test-oval-2026-12-21.md:28, :32-34, :40-41; decisions.md:197 (D-400), :206 (D-409), :253 (D-456), :360 (D-249); main 3aeddf1 docs/test-track-sensors/README.md:18; review/nano-node-lamps-i2c-can-2026-12-21.md:190-191; review/rfid-13mhz-2026-12-20.md:10, :90; review/turnout-interlock-2026-12-21.md:371; review/dcc-feed-to-nodes-2026-12-21.md:37; handoff/owner-work-list-2026-12-20.md:74. Read in the area pass, not re-read. Action: keep the MCP2515 alone on the hardware SPI, wired on the node board only, under 100 mm. Move the readers to another interface (PQ-110). No SPI in any ISR. If the shared bus stays: a tri-state buffer on each reader lead enabled only by that reader's CS, series resistors at the Mega, and buffers disabled when the reader rail is off. Bench test: short each reader line in turn to 0 V and to 5 V, and turn the reader rail off; CAN reports must continue and name the fault. This belongs in owner work list item J (owner-work-list-2026-12-20.md:74).

**P5-119 (MAJOR). The loop time with readers is not shown to meet the interlock timing, the only PN532 driver KITT has blocks for up to 200 ms per wait, and the order of pass time, keep-alive and watchdog is not written.** The timing figures on record are all estimates: keep-alive about 100 ms and watchdog about 250 ms; an IR cycle of 600 us bursts, about 4 ms for three beams, every 10 ms, with a 300 ms settle; accessory and signal packets sent 3 times and not refreshed; a tag over an antenna for 68 to 455 ms, and one InListPassiveTarget exchange of "a few tens of milliseconds". D-409 conditions 1, 2 and 4 require a bounded time slice per loop, the safety tasks first, and a measured loop time. No turnout firmware exists. The RFID BOM says SPI is used "as the BOS-1 firmware already does", and that driver blocks: each command waits for the PN532 ready bit twice (ACK, then response), up to the command timeout (200 ms for InListPassiveTarget), sleeping 2 ms per poll. A reader whose MISO reads low (unpowered, or a lead shorted to 0 V) never reports ready, so each poll costs the full timeout. Computed from these figures: three healthy readers at a few tens of ms each come close to the 100 ms keep-alive estimate; with one to three faulty readers a pass takes about 200 to 600 ms, 2 to 6 times the estimate. The keep-alive then drops over and over (frog dead under trains, turnout UNKNOWN), which is the safe direction but makes the turnout unusable and invites lengthening the keep-alive, which would lengthen every hang-to-dark time. D-409 condition 4 says "both readers", but the diagram has about 3 per Mega.

The keep-alive must drop before the watchdog fires, and the watchdog is fed only after a pass in which every check succeeded; with readers, D-409 condition 3 means a reader fault must not stop the feed or the keep-alive. Some Mega 2560 bootloaders loop after a watchdog reset, which PR #143's wdt_bench tests for; D-216 covers "this board" only, and the KS0002 bootloader is unknown (step 1 P5-36). A watchdog reset loop on a turnout Mega is safe (no keep-alive pulse, no heartbeat) but silent. Hut 0 (kitt_mega) has no AVR watchdog and relies on mega_feed's DTR reset and the Pi's 5 s staleness; after D-421 it drives no safety output. If the SS pin (D53) were an input pulled low, the SPI would leave master mode and SPI.transfer would wait for ever (ATmega2560 behaviour, datasheet not read); the diagram makes D53 the MCP2515 CS output, which avoids this.

Evidence: decisions.md:86 (D-216), :206 (D-409); review/nano-node-lamps-i2c-can-2026-12-21.md:124-125, :141, :151, :156; PR #193 f984900 docs/turnout-clearance-sensors.md:143-148, :156; review/dcc-feed-to-nodes-2026-12-21.md:11; review/rfid-13mhz-2026-12-20.md:52-59; review/rfid-bom-test-oval-2026-12-21.md:41; PR #189 681375a firmware/bos1/main.py:86-99, :102-113, :143, :149; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:99, :207, :235; review/turnout-interlock-2026-12-21.md:373, :430; PR #143 b029ec3 firmware/arduino/wdt_bench/wdt_bench.ino:2-6, :16-18; main 3aeddf1 firmware/arduino/kitt_mega/kitt_mega.ino:59-60; services/pi_services/mega_feed.py:17-30; services/pi_services/occupancy.py:168; docs/block-lights.md:97-103; system-review.md:273 (P5-35), :275 (P5-36). Read in the area pass, not re-read. Action: put these into the node firmware requirements:
- (a) Do not port the BOS-1 driver. Write the reader driver as a state machine: send a command and return, then read the status byte (or an IRQ line) on later passes. At most one SPI transaction per reader per pass. Bound every wait with a per-reader timeout that marks the reader FAULT. Set the passive-activation retries as BOS-1 does (main.py:143).
- (b) A loop budget: the worst-case pass (all readers faulted, CAN retries, DCC interrupt load) under a quarter of the keep-alive (proposal).
- (c) Measured order: worst-case pass time < keep-alive < watchdog period. Set the keep-alive and watchdog from the measured worst case, and never lengthen them to fit readers.
- (d) Feed the watchdog only after the safety tasks (DCC, contacts, IR, frog checks, CAN read-back) pass. Keep the reader tasks out of the feed criterion, each bounded by its own timeout.
- (e) Clear MCUSR and disable the watchdog in .init3, as wdt_bench does. Run wdt_bench on each KS0002 before enabling the watchdog. Set D53 as an output in the first lines of setup.
- (f) Record the longest pass time and report it on CAN.
- (g) Run the D-409 condition 4 bench check with 3 readers, and repeat it with one reader unplugged, with one lead's MISO shorted to 0 V, and with the reader rail off.

**P5-120 (MAJOR). Reader cable signal integrity is not specified: no lengths, SPI clock, logic levels, termination, chip-select pull-ups, shield rule or insulation from the rails.** D-409 condition 5 requires each reader within a short lead of its Mega, checked on the bench at the oval's real distances. D-456 puts the readers at block ends, three per box. No reader position or lead length is recorded. The diagram asks for a bench check beyond about 0.5 m. The cable is 6-core shielded (SCK, MISO, MOSI, SS, 5 V, GND), "as short as possible", with Dupont connectors at the reader. Not stated: pairing; the shield termination point; the SPI clock (BOS-1 runs 1 MHz); series termination; CS pull-ups. Every Mega pin is an input during reset and the bootloader, so CS floats and deselection is not guaranteed. Logic levels: whether the V3 board's PN532 I/O runs at 3.3 V, and whether its MISO high reaches the ATmega2560 VIH (0.6 VCC = 3.0 V, datasheet not read), is UNVERIFIED; on a lead beside DCC feeders that margin is small. Insulation: the board sits in a pocket under the rails, with joiners, feeders and frog leads nearby. An exposed pad or the shield touching a rail or feeder joins track DCC to the node 0 V and to all four nodes' shared group (step 1 P5-26, P5-27). Dupont connectors are friction fit. Evidence: decisions.md:206 (D-409), :253 (D-456); main 3aeddf1 docs/test-track-sensors/README.md:45, :53-55; docs/om/installation.md:46-62; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:225, :259; PR #189 681375a firmware/bos1/main.py:27; review/rfid-13mhz-2026-12-20.md:48; system-review.md:251 (P5-26), :253 (P5-27). Read in the area pass, not re-read. Action: on the drawing:
- Record each reader's position and measured lead length.
- Set the reader SPI clock at 1 MHz or less (proposal; confirm with a scope at the longest lead).
- Fit 33 to 100 ohm series resistors at the Mega on SCK, MOSI and each SS (estimate).
- Fit a 10 kohm pull-up on every CS line at the node, the MCP2515's included.
- Bond the shield to node 0 V at the node end only.
- Use latching connectors.
- Insulate the reader board and shield from rails, joiners, feeders and frog leads with a stated material, and keep joiners and feeders out of the pocket.
- On the bench, measure the MISO high level, and add a level translator if it is under about 3.5 V (proposal). Do this on the first readers received under D-410 (decisions.md:207): the owner tentatively approved the full order, 13 readers and 50 stickers for $306.50 CAD before tax and shipping, and the $45.40 CAD bench lot was Ron's advice (P5-153).

**P5-121 (SAFETY). On a hung loop the servo keeps moving and every other output keeps its last state; only the keep-alive stops them, the D-413 stop waits on the loop, and with the drawn 2N7000 the keep-alive cannot cut servo power.** Raised from MAJOR on 2026-12-22: step 1 P5-10 found that the drawn 2N7000 cannot switch the servo rail, so with the parts as drawn the servo can keep driving the points into a fouling car with no time limit. That is the D-204 and D-413 hazard, which P5-113 rates SAFETY for the same consequence. Once step 1 P5-10's part change is made, the remaining gap (a foul acted on only at the keep-alive drop, about 100 ms) is MAJOR. What a stalled loop (interrupts still on) does to each output as drawn:
- Servo (D9): the Servo library makes its pulses from a timer interrupt, so the servo keeps driving to its last commanded position (inference from the library structure). The foul check and the D-413 "stop where it is" run in the loop, so a foul during a move is acted on only when the stall ends or the keep-alive cuts servo power (about 100 ms, estimate).
- Lamps (D37 to D49, A0 to A2, TBD62083): the pins keep their last levels. The driver pull-downs act only in reset. The lamps go dark only when the keep-alive drops the lamp rail.
- Frog-enable (D8 through a 2N7000, coil on the keep-alive rail): stays energized until the keep-alive drops.
- Route relay: hardware, not affected.
- CAN: the heartbeat and lined repeats stop if they are sent only from the loop, and the Pi expires the latch.
So every output that must change on a hang depends on the keep-alive switches; step 1 P5-10 found the 2N7000 unable to switch two of them, and P5-25 found the drawn rail order wrong. In a slow loop the keep-alive may cut servo V+ while the Mega still sends pulses, which can feed the servo electronics through the signal pin (inference, UNVERIFIED). After a reset, the Servo default of 1500 us drives the points toward mid-travel unless writeMicroseconds comes before attach. Evidence: review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:205-206, :216, :218-219, :223; review/nano-node-lamps-i2c-can-2026-12-21.md:129, :150, :152, :156; PR #193 f984900 docs/turnout-clearance-sensors.md:194-203; decisions.md:74 (D-204), :194 (D-397), :210 (D-413); system-review.md:193 (P5-10), :249 (P5-25). Verified (read 2026-12-22). Action:
- (a) Run the IR emitter cycle and the foul-during-move check in a timer interrupt. On FOULED or UNKNOWN during a move, that interrupt detaches the servo and drops D8 at once, so D-413 does not wait on the loop.
- (b) Drive the servo signal to a known low level whenever the keep-alive output is off (read the keep-alive output back on a spare pin), and fit a series resistor in the servo signal (proposal).
- (c) Call writeMicroseconds(sensed end) before attach, and attach only after the contacts prove a position.
- (d) Fit the keep-alive switches as step 1 P5-10 and P5-25 set out.
- (e) Bench: stall the loop for 50, 100 and 500 ms during a move with a beam blocked, and record the servo travel after the block.

**P5-122 (MAJOR). The lamps are sink-wired to a common rail, so a lamp lead touching 0 V lights that lamp, a proceed aspect included, while the rail is live.** The TBD62083APG is a sink driver. Each LED is common to the switched lamp rail, with one resistor per lamp and 30 AWG or magnet wire to each lamp. A cathode lead that touches node 0 V completes the circuit without the driver (a mast bonded to 0 V, or nicked magnet wire against any 0 V conductor). The lamp then lights whatever the aspect says, until the lamp rail is cut. A driver channel that fails short does the same. Nothing detects either fault. The nano note's source wiring (short to 0 V = dark) is not available with a sink driver. Lamps are display only and stop nothing (D-320, step 1 P5-34), so the hazard is a person reading a false proceed. D-397 addition 2 requires lamps "wired so the PCA9685 off state is dark (source wiring, or the lamp rail switched by the keep-alive), with the PCA9685 OE cut by the keep-alive in hardware". With no PCA9685 (D-408), the OE clause has nothing to act on, and the keep-alive-switched lamp rail, one of the two wirings D-397 names, is the only hardware path to dark on a hung loop. That the TBD62083 inputs have pull-downs is from the diagram; the datasheet was not read (UNVERIFIED). Evidence: review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:223-224, :264; review/nano-node-lamps-i2c-can-2026-12-21.md:68-73; decisions.md:194 (D-397), :205 (D-408), :314 (D-320); system-review.md:271 (P5-34). Verified (read 2026-12-22). Action: after the datasheet check of the TBD62083 pull-downs, put to the owner Ron's reading that, for the Mega node, D-397 addition 2 is met by the keep-alive-switched lamp rail with the TBD62083 inputs pulled down (PQ-121). It is a reading of an owner SAFETY decision, not a decision. Build rules: masts and lamp bodies have no connection to any 0 V; lamp leads are insulated and strain-relieved. Bench and commissioning check: with every channel off and the lamp rail live, every lamp is dark. If the owner wants a short to 0 V to read dark, that needs source (high-side) drivers, which is a part change.

**P5-123 (MAJOR). The CAN freshness timing chain has no figures, and the Pi's existing stale times are seconds long.** The delay from a change at a node to EX-RAIL acting has five parts: the node's report period, the gateway and USB, the Pi's max age, the Pi's `</ UNLATCH>` write, and EX-RAIL's reaction. The D-400 expiry is the backstop when the Pi stops. None is set. Figures already in the repo: PR #121 sets the max age at 2.5 x the report period, 2.5 s at 1 Hz; PR #193 applies the same rule to the IR state from CAN; on main a repeating detector reads UNKNOWN after stale_s = 5.0 s; mega_feed treats the Mega as silent after 3.0 s. An HO train at scale 60 mph moves 0.31 m/s: about 0.8 m in 2.5 s and 1.6 m in 5 s (computed). Bus load limits the report period: at 125 kbit/s, worst-case 8-byte extended frames allow 781 frames/s. Computed loads: 40 nodes at 5 frames/s, 200 frames/s, 26 %; 40 nodes at 10 frames/s, 51 %; the test track's 4 nodes at 10 frames/s, 5 %. Step 1 P5-34 covers EX-RAIL's reaction and the stopping distance. Evidence: decisions.md:197 (D-400); family/T-turnout-confirmation.md:44; PR #121 d41f9a7 docs/dcc-accessory-turnouts.md:368-370; PR #193 f984900 docs/turnout-clearance-sensors.md:289-290; main 3aeddf1 kitt/layouts/oval-4x8/occupancy.toml:31; services/pi_services/occupancy.py:113, :168; services/pi_services/mega_feed.py:89; PR #122 1c1482b docs/full-layout-block-control.md:192; review/can-pi-gateway-2026-12-21.md:36, :113; system-review.md:271 (P5-34). Read in the area pass, not re-read. Action: set the figures in the P5-105 specification from the stopping distance. The worst-case time from the last good frame to EX-RAIL acting, at the route's top speed, must fit inside the distance from the stopping point to the turnout's fouling point, less the braking distance. Keep the full-layout bus load under about 30 % (design estimate) at the chosen period. Give CAN turnout and IR state their own max age; do not reuse the 5 s stale_s. Measure freshness on the Pi's monotonic clock (can-pi-gateway:36). Measure the gateway latency on the bench.

**P5-124 (MAJOR). Nothing keeps signal aspects fresh: no signals are defined, nothing re-sends them, and no re-send period or node window is set.** D-320 requires red until a fresh aspect arrives and red again if aspects stop; the interlock note forces red when no fresh aspect arrives within "the repeat period". The CSB1 sends each accessory and signal packet 3 times and does not refresh it, so EX-RAIL must send each aspect again on a fixed period. The flashed sketch defines no signal (no DCC_SIGNAL or DCCX_SIGNAL on main) and has no re-send sequence. Whether the replacement firmware sends signal packets at all is open (D-320, H3). Whether an EX-RAIL RED, AMBER or GREEN on a signal already showing that aspect sends a packet again is UNVERIFIED. Not set or measured: the re-send period, the node's freshness window, and the DCC track time used by up to 16 lamps per turnout on four turnouts. A window shorter than the period drops signals to red in normal service; a long window delays the drop to red after EX-RAIL withdraws a proceed (step 1 P5-34). NmraDcc decodes edges in an interrupt and hands packets to the sketch from the loop; its buffer depth is UNVERIFIED. If the loop is stalled across all three copies, a red aspect is lost and the node keeps showing the earlier aspect, possibly a proceed, until the window expires; a lost throw is safe (no move). D-412's dead-district read counts edges in the interrupt and is not affected. Evidence: decisions.md:209 (D-412), :314 (D-320); review/dcc-feed-to-nodes-2026-12-21.md:11, :34; main 3aeddf1 kitt/ex-csb1/myAutomation.ino:25-30; review/turnout-interlock-2026-12-21.md:118, :255, :408-410, :433, :565; system-review.md:271 (P5-34). Read in the area pass, not re-read. Action: choose DCC_SIGNAL or DCCX_SIGNAL after the H3 firmware read and a bench check. Write an EX-RAIL sequence that sends every head's current aspect again on a fixed period (proposal: 500 ms), and set the node window as a fixed multiple of it (proposal: about 2.5 periods); record both. Measure on the bench the packet load with every head refreshing and locos running and confirm that loco speed refresh is not delayed; measure the time span of the three copies on a CSB1 output and require the worst-case loop pass to be well under it. The node counts missed or late packets and reports the count on CAN. Bench case: stall the loop while a downgrade is sent, and record the time to red. Include the window in the P5-34 stopping-distance check.

**P5-125 (MAJOR). The Pi takes the CSB1's `<H>` turnout reply, which only echoes the last command, as the point position, and a lost throw is never sent again.** With DCC accessory turnouts the CSB1 gets nothing back from the points. Accessory packets are one-way and sent 3 times with no refresh. The CSB1's turnout state, and the `<H id 0|1>` it reports, is the last command. The Link Monitor on main takes `<H>` as live position once turnouts_reported = true. The occupancy engine takes turnouts "as the CSB1 reported them", and path_ahead and the APPROACHING block light use the same states. link_layout.py itself says "a command sent is not a fact", yet `<H>` is that command reported back. A throw refused by the node (IR, D-204), lost in a dead district (D-412), or missed while the node was resetting would still show as done. The only proof of position is the node's contacts, reported on CAN and set on the CSB1 as a latch by the Pi (D-249). EX-RAIL also sends each throw once: nothing sends it again while a route waits for the latch, so one missed packet leaves the route waiting with no retry. ROUTE 101 sends CLOSE and starts the loco at once; D-302 already stops it until the D-249 work. Whether the CSB1 sends stored turnout positions again at power-on is UNVERIFIED. Evidence: review/dcc-feed-to-nodes-2026-12-21.md:11; main 3aeddf1 docs/om/full-layout.md:51; services/pi_services/link_layout.py:12-14, :475, :491-496; docs/link-monitor.md:1027-1030; services/pi_services/link_occupancy.py:13, :341-345; services/pi_services/link_locos.py:10; services/pi_services/block_lights.py:28-30; kitt/ex-csb1/myAutomation.ino:108-112; CLAUDE.md:54; decisions.md:332 (D-302), :360 (D-249); review/turnout-interlock-2026-12-21.md:428, :735. Read in the area pass, not re-read. Action: on the Pi, take turnout position only from the node's CAN report of the sensed position, and treat `<H>` only as the requested position. Make this change in the same PR round as docs/link-monitor.md:1027-1030 and the occupancy input, before turnouts_reported is set to true. In the D-249 EX-RAIL design (T-turnout-confirmation step 2), send the throw again a set number of times while waiting for the latch, then stop, alarm and refuse the route. Bench test: send a throw into a dead district and another with the beam broken; the Pi must show the turnout not lined.

**P5-126 (MAJOR). A node lowers its signals only when its own district is dead, so a head that leads into another district can show proceed into a dead one.** The node override forces red when "the district-live flag for its district is false". D-440 splits A1 and A2 at block gaps, and the oval has a lamp at each block entrance. A head on a node in a live district that guards the entrance to a dead district is not lowered by that node, while the BD20s in the dead district read clear. The only protection is EX-RAIL checking that the district ahead is live, which needs the CSB1-side detectors, which are not designed and not on the BOM (step 1 P5-32, P5-108). Which districts T1 to T4 and the straights belong to is not settled. Evidence: review/turnout-interlock-2026-12-21.md:409, :471, :494, :496; decisions.md:237 (D-440); main 3aeddf1 kitt/layouts/oval-4x8/README.md:131; system-review.md:267 (P5-32), :466. Read in the area pass, not re-read. Action, a proposal for the owner because it changes the approved NODE-TC design (D-395, D-412) (PQ-120): add a node rule: every head that leads into a district other than the node's own shows red unless the node has proof of that district too. Either give such a node a second DCC presence input on the district ahead (same circuit, packet-based per P5-108, each tap isolated from the other and from the node's ground as dcc-feed rule 4 requires), or place district gaps so that no head leads across a district boundary. EX-RAIL checks that every district a route enters is live. Bench case: kill the district ahead while the node's own district stays live.

**P5-127 (MAJOR). D-440 leaves no dedicated command station output for RailSync, which D-412 requires.** D-412 says the booster takes its RailSync feed from a dedicated command station output. D-440 puts district B2 on one command station output and PROG on the other. A CSB1 has two outputs unless an EX-MotorShield8874 is stacked as tracks C and D; the config says none is fitted, and the inventory lists it as planned. RailSync can therefore only come from B2's output. Per DCC-EX, a short on a block fed from the booster-feed output makes the booster cut all its outputs. Consequences: a short in B2 or on the RailSync pair drops all three districts; each B2 retry pulse cycles the booster (P5-110); a mode or power change on B2 from the Throttle drops A1 and A2 (P5-145). A hard short ends in the safe direction, but all districts are tied to B2, and booster power follows B2's retries. Evidence: decisions.md:209 (D-412), :237 (D-440); questions.md:50 (Q-128); review/turnout-interlock-2026-12-21.md:47, :77, :80-81, :249; main 3aeddf1 kitt/ex-csb1/myConfig.h:7-9. Verified (read 2026-12-22). Action: put the choice to the owner (PQ-111) and record it as an amendment to D-412 or D-440. Until then, the Throttle blocks mode changes on the output that feeds RailSync (P5-145).

**P5-128 (MAJOR). There is no accessory address plan or addressing convention for the four turnout nodes and their signals, and the flashed sketch sends throws to addresses 100 and 101.** The flashed sketch defines TURNOUT(1, 100, 0) and TURNOUT(2, 101, 0), which docs/link-monitor.md describes as turnouts for a different track, and ROUTE 101 sends CLOSE to both every time a lap starts. The candidate oval sketch has VIRTUAL_TURNOUT placeholders only. The only address plan on main gives one address per hut (201 to 206, from PR #121), and D-408 replaced that with one Mega per turnout. myConfig.h leaves DCC_TURNOUTS_RCN_213 unset. The node firmware must use the same address arithmetic, or a node acts on another turnout's command. The inventory records hut 203 as "linear 809-812", one convention, never chosen as a rule. Signal heads also use accessory addresses, and their range must not overlap the turnouts'. A throw to the wrong address is refused while the IR beams are not clear, but otherwise it moves the wrong points. The DCC-EX address arithmetic with and without RCN-213, against NmraDcc's address modes, was not read. Evidence: main 3aeddf1 kitt/ex-csb1/myAutomation.ino:29-30, :108-112; docs/link-monitor.md:1024-1026; kitt/layouts/oval-4x8/myAutomation.ino:35-38; hardware/wiring/inventory.toml:501, :518, :535; kitt/ex-csb1/myConfig.h:30-31; decisions.md:205 (D-408), :332 (D-302); PR #193 f984900 docs/turnout-clearance-sensors.md:32-33, :216. Read in the area pass, not re-read. Action: keep one address table (each turnout and each head, per node) in the layout folder, used by both the sketch and the node firmware builds. Choose the RCN-213 convention once and set it on both sides. Each node reports its addresses in its CAN start-up frame. A commissioning step checks that each address moves only its own turnout and lamps. Remove or re-address TURNOUT 1 and 2 under the D-302 S14 work before any node is connected to the track.

**P5-129 (MAJOR). The Cat5e colour rule on main conflicts with the LCC pinout in the diagram and with D-412.** main docs/om/full-layout.md puts CAN-H on blue, CAN-L on white/blue and ground on the brown pair, leaves orange and green spare, and makes RJ45 jacks optional. In T568A and T568B, the blue pair is pins 4 and 5 and the brown pair is pins 7 and 8. The diagram and the BOM use RJ45 jacks wired to S-9.7.1.1: pin 1 CAN_H (white/orange), pin 2 CAN_L (orange), pins 3 and 6 CAN_GND, pins 4, 5, 7 and 8 not connected. D-412 keeps pins 4 and 5 open. The om rule follows PR #122's RS-485 wiring, with pair 1 for data and pair 2 for ground. A node wired to the om page and one wired to the diagram do not communicate. That fails safe, but commissioning fails, and the gateway's screw-terminal breakout has two conflicting references. The om rule's ground on pins 7 and 8 uses S-9.7.1.1's PWR_NEG and PWR_POS, and an LCC device that uses bus power would join them. Neither document has the "CAN, NOT ETHERNET" labelling. Evidence: main 3aeddf1 docs/om/full-layout.md:76-77, :89-96, :100-101; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:140, :209, :212; review/node-tc-bom-4-turnouts-2026-12-21.md:36; review/nano-node-lamps-i2c-can-2026-12-21.md:207, :215, :235-238; decisions.md:209 (D-412); PR #122 1c1482b docs/full-layout-block-control.md:264; review/can-pi-gateway-2026-12-21.md:10, :94. Read in the area pass, not re-read. Action: in the next O&M PR, correct the om colour rule to the S-9.7.1.1 pinout, so both documents use one wiring table. Add to commissioning: every lead checked straight through, pin for pin; 60 ohm across pins 1 and 2 with power off; every jack and lead labelled "CAN, NOT ETHERNET", on a cable colour the office network does not use.

**P5-130 (MAJOR). Readers on turnout Megas work on the oval only because every block end is at a turnout; on the full layout most readers would be beyond SPI reach.** On the oval every block end is at a turnout (6 blocks, 4 turnouts, gaps just past each frog), which is why D-456 can put three readers in each turnout box. The full layout is about 100 ft with 11 turnouts. The RFID note assumes 21 BD20 blocks and states that many blocks have no turnout and so no turnout controller. The owner requires everything to work on the full layout over CAN. A reader metres from the nearest turnout Mega is not the short lead D-409 condition 5 requires. D-408 is not final until this evaluation, and a Nano node cannot take readers (SRAM and timing limits). Evidence: decisions.md:205 (D-408), :206 (D-409), :253 (D-456); main 3aeddf1 docs/om/installation.md:46-47; review/turnout-interlock-2026-12-21.md:300, :314; review/rfid-13mhz-2026-12-20.md:10, :88, :90; review/rfid-bom-test-oval-2026-12-21.md:5, :40. Read in the area pass, not re-read. Action: for the full layout, plan reader controllers on CAN, one per block group, with the same isolated CAN interface as the turnout nodes (the RFID note's original recommendation). Keep D-409 for the oval, conditional on the D-409 bench checks passing (Ron's advised $45.40 CAD bench lot, D-410; P5-153). Settle the reader-controller question with the D-408 board decision, since it applies whichever board is chosen. See PQ-112.

**P5-131 (MAJOR). usbmon exposes keyboard input to every process of the desktop user, including the Pi password used for admin and developer mode.** setup-usbmon.sh gives the desktop user's group read access to /dev/usbmonN, mode 0640, and the script itself warns that anything running as that user can then read all USB traffic, including what a USB keyboard types. EPICAC reads /dev/usbmon0, which covers every bus. Admin and developer mode, and therefore X13 and X14, are gated by the Pi's own sudo password checked through PAM, typed on the layout keyboard. Any SSH login or Claude session running as the desktop user can therefore capture the password, which gives it sudo and developer mode and defeats the D-375 limit by a side route. Evidence: main 3aeddf1 deploy/link-monitor/setup-usbmon.sh:10, :13-15, :37; services/pi_services/epicac.py:6, :46; docs/epicac.md:22; docs/permission-modes.md:19, :132; CLAUDE.md:104-105. Read in the area pass, not re-read. Action: move the usbmon reader into a small service under a separate user. It reads only the device behind the CSB1's mapped port (P5-101) and the byte counts EPICAC needs, and publishes decoded CSB1 lines and counts on a local socket. Remove the desktop group's usbmon rule (the script's `--undo`). Until then, do not run setup-usbmon.sh on the replacement Pi while SSH or remote sessions are enabled.

**P5-132 (MAJOR). The Pi's network exposure is not specified: SSH, MQTT, remote access and its network link.** The deployment guide enables SSH, with the login given as `pi@<pi-ip>`. It does not say whether password login stays on, and its firewall item is unticked. The Mosquitto snippet offers `listener 1883 0.0.0.0` and `allow_anonymous true` as choices. The MQTT topics include sensor state and command intents, and ARCHITECTURE.md calls MQTT the message bus between all components. If a later service took occupancy or orders from a broker reachable over the LAN, any device in the office could publish "free" or a new order. The orders webapp bound 127.0.0.1 by default and had no authentication; it was removed from main after 3aeddf1 (d74a80a, D-313, D-493). The Pi needs a network for git fetch, the Claude sessions run on it, and NTP (P5-150). Not recorded: whether it joins the office network by Wi-Fi or Ethernet, how SSH is set up, and whether wayvnc or Raspberry Pi Connect is installed. Evidence: main 3aeddf1 docs/DEPLOYMENT_READINESS.md:73, :95-99; deploy/mosquitto/kitt.conf:9-10, :23; docs/MQTT_TOPICS.md:11, :16, :22; docs/ARCHITECTURE.md:17, :28; services/pi_services/.env.example:2-6; webapp/backend/api.py:489 (removed by d74a80a); CLAUDE.md:150, :164-167; docs/permission-modes.md:358; decisions.md:321 (D-313), :290 (D-493), :293 (D-496). Read in the area pass, not re-read, except decisions.md:290, :293 and permission-modes.md:358 (verified, read 2026-12-22). Action: record the replacement Pi's network setup in the commissioning doc: the network link; SSH by key only, with no password login and no default `pi` account; a firewall that allows SSH only; a screen-sharing server only as the owner answers PQ-107 (under D-496 the Pi's own screen is view only while one runs); if MQTT is ever used, Mosquitto on localhost only with no anonymous access. Add a rule that no occupancy, interlock or motion input reaches the Pi over a network protocol; layout inputs use USB links only (D-267). See PQ-113.

**P5-133 (MAJOR). A link failure reaches the operator only through KITT LINK panes, the Mega lamp and the run's terminal; the Alarms tab is not built and has no source for the new links.** D-001 says that an ambiguous sensor state means STOP and alert. Where a link failure is shown today: KITT LINK's panes and staleness labels (KITT LINK is not a safety device and shows nothing when closed); the track-power lamp through the Mega, whose watchdog flashes red after 3 s; and the supervised run's own terminal. The Alarms tab is a design only, its six owner questions are unanswered (severities, who acknowledges, notifications, other outputs), and its planned sources still name RS-485 hut links. It has no source for can0 down, bus-off or error counters; a turnout node gone silent; the gateway not in listen-only; a machine or BOS-1 link gone silent; or the D-441 Pi-alive expiry firing on the CSB1. Booster trips (A1, A2) do not reach the Pi directly; they show up only as lost district-live proof through the nodes (P5-110). The Alarms mock-up gives times with no zone (05:48:12), against D-358. Evidence: main 3aeddf1 CLAUDE.md:54-55, :75; services/pi_services/mega_feed.py:31-34; docs/kitt-link-alarms.md:3, :24-38, :71-94, :123-134; decisions.md:126 (D-271), :155 (D-358), :237 (D-440), :238 (D-441); review/turnout-interlock-2026-12-21.md:116, :285. Read in the area pass, not re-read. Action: build the Alarms tab after the link owners exist (P5-102, P5-115), with the sources listed above; any link that falls silent stays ACTIVE until it reports again. Add one local indication of a critical link loss that works without KITT LINK, such as the EPICAC panel or the LIVE TEST light (Alarms question 4), as its own design. Have EX-RAIL print a distinct line when the Pi-alive expiry or a latch expiry fires, so the CSB1 pane and the log show it. Ask the six Alarms questions together with this.

**P5-134 (MAJOR). Q-044 (hut link, CAN or RS-485): facts for the owner and Ron's recommendation. Not decided; deferred until after Phase 5.** The question: Q-044 asks whether CAN replaces the RS-485 hut link (M-04) or runs beside it. It is deferred until after Phase 5 (questions.md:153).

What has changed since it was asked:
- CAN turnout nodes are approved (D-207, D-228), with the cabling of D-397 and a listen-only gateway with no heartbeat (D-400). Its failure model is set: loss of can0 or of a node gives unknown, and latches expire.
- The test-track Megas are on CAN (D-408), and the BD20s and readers sit in the turnout boxes (D-456).
- On the full layout each node reads the nearest BD20, and a long block with no turnout gets a node of the same kind. Under D-408 as the working assumption (not final until this evaluation, decisions.md:205), every sensing node in the current design is therefore a CAN node.

What would still need a hut link:
- Pi-commanded machines: the track lift (Q-044 "the lift bus", D-257), and the elevator, fridge, unloader and basket lift, which are on Rev H J5 to the Pi over USB (D-333, D-425).
- The wellness room hatches, if commanded through the Pi. Q-155 also offers a command from the CSB1 like a turnout, or both; research task R-wall-hatch comes first (D-502).
- The elevator's cart-at-bottom signal, if it becomes a CSB1 input (Q-154, DR8), is a CSB1-side wire, not a hut link.
- BOS order stations. Today's BOS-1 link goes behind a USB isolator until BOS moves to a station bus, CAN or RS-485 on Cat5e, to be set out in this step (D-503). The owner asks whether BOS-1 can link to the Pi by CAN or a Cat cable, because USB limits where a station can stand, and requires the full layout to allow more BOS stations, trains and lifts (D-501 (2), (3)). BOS-1 needs answers from the Pi (OK, NO, DONE, CANCEL), so on CAN it would need a transmitting gateway, which D-400 (2) excludes on the node bus.
- USB reaches about 5 m, has too few Pi ports and gives names that swap (P5-101), so a machine far from the Pi needs a longer link. A wireless Pi link is excluded (D-267; D-344 for riley316's machines).

Physical layer:
- Both use a differential pair on a Cat5e daisy chain with 120 ohm at each end; RS-485 also needs bias resistors at one point.
- Reach: RS-485 1200 m at 100 kbit/s; CAN 300 m at 125 kbit/s, less 6 m per node. Both cover the 52 m (170 ft) layout.
- Node count: RS-485 32 unit loads, or 256 with 1/8-load parts; CAN about 48 per LCC segment.

Protocol:
- CAN has CRC, ACK, retransmission and fault confinement in hardware. RS-485 has none of these in hardware; PR #122 adds CRC-16, byte stuffing and sequence numbers.
- RS-485 is polled: a node never sends on its own, about 4 ms per hut, and 3 missed polls mark a hut lost. RS-485 has no bus arbitration, so huts cannot report unsolicited without a master (Ron's engineering reading; no standard read).

Authority:
- On RS-485 with the Pi as master, the Pi transmits every cycle, and the adapter that polls can send anything. Polling for sensor data does not by itself conflict with D-228, which forbids a Pi service commanding a turnout. PR #122's frame also includes Pi commands, turnout THROW included (1c1482b docs/full-layout-block-control.md:245-246), and that part conflicts with D-228.
- On CAN, listen-only at the Pi is host configuration; no bought adapter enforces it (P5-115). An RS-485 bus polled by a master other than the Pi, with a receive-only transceiver at the Pi (driver enable tied off), would be listen-only at the Pi in hardware (Ron's engineering reading); no such master is designed. Machines need Pi commands (D-425), so a machine on the turnout CAN bus would need a transmitting gateway, which D-400 excludes.
- On a Pi failure, a polled RS-485 bus with the Pi as master goes silent at once, and CAN nodes keep broadcasting. That difference matters only once a listener other than the Pi exists (route c). Each hut must fail safe on its own in either case.
- DCC side: under D-228 neither bus takes commands to the nodes; Cat5e pins 4 and 5 stay open under D-412 whichever is chosen.

Node and Pi side:
- On a Mega, RS-485 uses Serial1 and an enable pin. CAN uses SPI and an interrupt pin, shared with the readers (P5-118). If the readers move to PN532 HSU (PQ-110 (a)), all three spare UARTs are used and none is left for RS-485.
- At the Pi, RS-485 needs one isolated adapter read as a plain serial port; PR #122 already requires one with its own USB id and a unique serial number, not a CH340 (1c1482b docs/full-layout-block-control.md:249-251). CAN uses the decided SH-C30G as can0, a network interface that cannot be confused with a tty.
- With both buses the Pi would need two gateways, two readers, two silence models and two sets of Alarms sources.

Parts: the CAN parts are on the approved order list. For RS-485 only a candidate chip is recorded.

Evidence: questions.md:153 (Q-044); decisions.md:77 (D-207), :94 (D-224), :96 (D-228), :112 (D-257), :130 (D-333), :141 (D-344), :194 (D-397), :197 (D-400), :205 (D-408), :209 (D-412), :222 (D-425), :253 (D-456), :399 (M-04); system-review.md:102. main 3aeddf1 docs/om/full-layout.md:20-21, :28, :53; docs/full-size-layout.md:249-253, :259-274; docs/epicac.md:48; docs/inventory.md:163; firmware/arduino/kitt_mega/README.md:29; hardware/parts/max485.toml:10. handoff/owner-work-list-2026-12-20.md:73. PR #122 1c1482b docs/full-layout-block-control.md:171-172, :190, :199, :226-254, :265-267. review/nano-node-lamps-i2c-can-2026-12-21.md:204; review/can-pi-gateway-2026-12-21.md:16, :29-30, :35, :143; review/turnout-interlock-2026-12-21.md:371; review/test-track-order-list-2026-12-21.md:11-13, :43-45; review/rfid-bom-test-oval-2026-12-21.md:41. decisions.md:122 (D-267), :298 (D-501), :299 (D-502), :300 (D-503); questions.md:24 (Q-154), :23 (Q-155). Verified (read 2026-12-22) for every decisions.md and questions.md citation and PR #122 :245-246, :249-251; the other citations read in the area pass, not re-read. Recommendation (Ron's, for the owner to decide; not a decision): CAN is the one bus for every sensing and turnout node on the full layout, with the Pi listen-only, as decided, and no RS-485 hut bus for those nodes. Pi-commanded machines stay off the node bus: within USB reach of the Pi, each uses USB through an isolator (J5); beyond USB reach, each uses a dedicated isolated point-to-point link, for which RS-485 with PR #122's framing and sequence rules suits; never the turnout CAN segment. BOS order stations follow the same rule, because the Pi answers them: within USB reach, USB through an isolator (D-503); for the more stations D-501 (2) requires, a station bus separate from the node bus on which the Pi transmits (RS-485 polled with PR #122's framing, or a second CAN segment with an active gateway), never the turnout CAN segment. Confirm after the test-track bench checks (listen-only behaviour with two or more nodes powered, bus-off and recovery, isolation and the island reference) and once the full-layout track plan and the service block location are known; re-ask with the full-layout proposal. Once the owner decides, correct M-04 and the RS-485 rows (Alarms 3.2, EPICAC "huts"). See PQ-114.

**P5-135 (MINOR). Reset-on-open and port probes are UNVERIFIED on the replacement Pi and CSB1, and mega_feed does not clear HUPCL itself.** The repo states that "this Pi" has HUPCL off, so reopening does not reset the Mega. That Pi was lost. mega_feed's open_port uses tty.setraw, which leaves HUPCL as it is; the CSB1 transport clears HUPCL itself. The one-open-no-reset check was done on the lost CSB1 without an isolator. Whether the new Pi OS image runs ModemManager or brltty, which probe or claim CH340 and ACM devices and toggle DTR, is not recorded. A probe byte during the Mega's bootloader stops the sketch from starting. All of these fail toward a stopped or unknown state (a Mega reset makes occupancy stale and counted occupied; a command station CSB1 restart leaves track power off), except on the booster. If the booster CSB1 is linked on USB (P5-101 (a)), any open of its port or a ModemManager or brltty probe can reset it through the CH340's DTR and RTS auto-reset (hardware/parts/ex-csb1.toml:21). A reset clears a latched trip, and with RailSync present a booster running the documented script would re-power A1 and A2 by itself (P5-110), against D-441. They cost availability, and an unexpected CSB1 restart during a run is a step 1 P5-2 case. Whether a non-KITT program that changes DTR and RTS one at a time resets the CSB1 is UNVERIFIED (lap-test.md tested only the simultaneous case). Evidence: main 3aeddf1 services/pi_services/mega_feed.py:16-19, :24-25, :41, :108-120; services/pi_services/dccex_serial.py:232; firmware/arduino/kitt_mega/README.md:106, :139; docs/link-monitor.md:1104, :1284; docs/lap-test.md:218-230; CLAUDE.md:12; system-review.md:177 (P5-2). Read in the area pass, not re-read. Action: in mega_feed.open_port, clear HUPCL explicitly (cflag &= ~HUPCL) and update the docs to say the code does it. First power-on checklist on the new Pi: `systemctl status ModemManager brltty`, and disable either if present, or add udev ENV{ID_MM_DEVICE_IGNORE}=1 on the /dev/kitt devices; with the ADuM3160 in line, repeat the one-open check on the command-station CSB1 and record whether it restarts; repeat it for prog_reader's open and close. Keeping the booster off the Pi except for flashing (P5-101 action 6) is a precondition; include the booster in the ModemManager and brltty check.

**P5-136 (MINOR). A hung CSB1, or a disconnect the isolator does not pass on, is seen only at the drive's next command, and the map's link timings have no source.** The drive confirms every `<t>` within 1 s but sends nothing at steady speed, so a hung CSB1 or a silent link at constant speed is seen only at the next key press or the attention timers. The guardian lists "USB cable pulled" and "CSB1 freezing" as not covered, which matches the accepted gap. Whether an ADuM3160 passes a downstream unplug to the Pi as a USB disconnect is UNVERIFIED; if it does not, the transport gets silence, not EOF and LinkDown. The map's heartbeat_stale_s 30, confirm_timeout_s 120 and request_ttl_s 300 have no source document, and the baud is marked UNVERIFIED; 115200 was answered by the lost CSB1. Evidence: main 3aeddf1 services/pi_services/supervised_drive.py:149-156, :1050-1052; services/pi_services/drive_guardian.py:34-37; CLAUDE.md:66-70; services/pi_services/dccex_serial.py:320-323; services/dispatch/map.example.toml:12, :15-17; docs/lap-test.md:221-224. Read in the area pass, not re-read. Action: bench check with the isolator in line: unplug the CSB1-side lead and record whether the Pi logs a disconnect and the transport raises LinkDown. Set the map's stale and refresh times from the P5-103 expiry design, and record the source in the map comment. After D-441 is built, add a periodic `<Q>` or Pi-alive exchange to the drive, so that a silent CSB1 aborts the drive within the refresh period.

**P5-137 (MINOR). The fridge's Pi link is J5, but its link-loss behaviour is not stated.** riley316 puts the fridge on Rev H board 2, with the link to the Pi on J5 and the compressor switched through a plug-in relay box from an LED output. D-437 approves detailed design on the elevator's conditions. #172 still asks which controller runs it and how it reports to the Pi (question 6); #172 itself says only "an ESP32 with MicroPython", and the Rev H placement is not yet in a PR. D-437 approves the fridge on the elevator's conditions, which include D-267: the board stops by itself on a missed Pi heartbeat or a USB disconnect. The requirement is decided. What the board does with the compressor and the barrel when the Pi heartbeat is lost, when the board restarts, or when it reconnects is not yet stated or designed by riley316. The compressor's minimum off time after a board start is stated as a code requirement. Evidence: #153 riley316 03:24:33 UTC 2026-12-21; #172 body (riley316, 2026-12-20), question 6; #172 owner-login 07:22:56 UTC 2026-12-21; decisions.md:122 (D-267), :234 (D-437); system-review.md:212 (P5-13). Verified (read 2026-12-22) except the #172 body, read in the area pass, not re-read. Action: ask riley316 to state in #172: on a missed Pi heartbeat, the barrel stops and latches, and cooling continues on the board's own thermostat logic under the sensor-fault and minimum-off rules, because it does not depend on the Pi; after a restart or reconnect, the barrel does nothing until a Pi GO with a matching identity (P5-102); the compressor starts only after the minimum off time from board start.

**P5-138 (MINOR). BOS-1 protocol: a late answer, a station restart or a stale id can put the station and the Pi out of step.** The station waits 4 s for an answer to a TAP, then shows the order as refused, and NAKs an OK, NO, DONE or CANCEL whose id it does not expect. The protocol's Pi example starts the delivery as soon as it sends OK, so a late OK can start a delivery that the station shows as refused. The station numbers each TAP as (taps - 1) % 9999 + 1 from a counter that starts at 0 on every boot, and accepts a Pi answer for the pending id or the shown order id, so after a restart a late OK or DONE for an old id can match a new tap with the same number. The Pi cannot tell a new order 1 from an old one except by HELLO. TEST sets any ring state. The card is identified by UID only; a copied UID matters for the beer limit, not for safety (UID cloning is published, not verified here). The station sends HB every second, goes offline after 3.5 s with no line from the Pi, and has no actuator (step 1 P5-45). This is an order-accounting fault, not a motion fault: the Pi decides deliveries. Evidence: PR #189 681375a firmware/bos1/main.py:44-47, :233-238, :257-297, :376-379, :391-397; firmware/bos1/BOS1_PROTOCOL.md:13, :19, :21, :26, :32, :42, :70-78; hardware/bos1/README.md:29; system-review.md:293 (P5-45). Read in the area pass, not re-read. Action: in the Pi-side BOS-1 owner (P5-102): key orders on the Pi's own id and the card UID; start a delivery only after reading `ACK OK <id>`; on `HELLO BOS-1` or any NAK, drop every pending order from that station and ignore station ids not seen since that HELLO; send TEST only from admin mode; log the UID with each order. Record in the BOS-1 link spec that the station is display and request only. Ask riley316 whether the station can add a boot nonce to TAP lines.

**P5-139 (MINOR). Bit rate, length and termination are not settled for the full layout, and the gateway end terminator is on a removable lead.** 125 kbit/s is proposed but not decided. The MCP2515 crystal is 8 MHz, and the library setting must match it; a mismatch gives a node that cannot communicate (estimate; safe direction). Test track: 4 nodes and the gateway on patch leads between the four boxes beside the turnouts (D-456), a few metres in all; no length limit applies. Full layout: 170 ft is 51.8 m of track; the chain is estimated at 60 to 90 m (PR #122) or 45 to 80 m (nano note). At 125 kbit/s the LCC rule is 300 m less 6 m per node, less twice each stub, which allows 35 nodes at 90 m and 41 at 52 m (computed). Node count: 11 turnouts, a node for each long block without a turnout, and service nodes; the planning guess is 20-plus boards. Stubs stay on the node board. The gateway sits at one end of the chain, with that end's terminator at its breakout, so unplugging the gateway's Cat5e lead removes one end terminator; step 1 P5-48 covers the SH-C30G's own terminator. The om bench test uses 100 ft of Cat5e, while D-224 asks for room for 170 ft. Evidence: review/nano-node-lamps-i2c-can-2026-12-21.md:202-204, :211-212; review/can-pi-gateway-2026-12-21.md:166; main 3aeddf1 docs/om/full-layout.md:28, :87, :103-106, :135; docs/full-size-layout.md:250; review/node-tc-bom-4-turnouts-2026-12-21.md:12, :50; PR #122 1c1482b docs/full-layout-block-control.md:163-165; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:100, :209, :211-212; decisions.md:94 (D-224), :253 (D-456); system-review.md:299 (P5-48). Read in the area pass, not re-read. Action: fix 125 kbit/s and the 8 MHz MCP2515 setting in the P5-105 specification, and check the bit rate at commissioning. Count the nodes when the full-layout track plan arrives; above about 35 nodes on one chain, split it into two segments, each with its own gateway. Run the bench test on 90 m of Cat5e. Fix the breakout and its terminator permanently at the chain end, and disconnect the gateway on the USB side only; any change on the Cat5e side is a CAN wiring change that needs the 60 ohm check.

**P5-140 (MINOR). A babbling node can starve the bus, and the recorded mitigation relies on the removed gateway heartbeat.** A node with a firmware fault can send valid frames at a high-priority identifier back to back and delay every other node's frames. The ISO1042 dominant time-out (1.2 to 3.8 ms) releases only a TXD held dominant; it does nothing against a stream of valid frames. The nano table's mitigation says "the gateway heartbeat gets the highest priority", and D-400 removed that heartbeat. The other nodes' reports then age out and their turnouts and blocks go UNKNOWN (the safe direction), so the whole layout stops. The time-out does not conflict with 125 kbit/s: the longest legal dominant run, an error flag with superposition, is 12 bits, or 96 us (computed; ISO 11898-1 not read). Evidence: review/nano-node-lamps-i2c-can-2026-12-21.md:192, :246-247; decisions.md:23 (D-001), :197 (D-400). Read in the area pass, not re-read. Action: in the P5-105 specification, rank identifiers by message class, then node id; add a per-node transmit rate limit in firmware; the Pi counts frames per identifier and, above a set rate, marks that node FAULT (UNKNOWN) and raises a bus alarm. Bench test: one node sends its highest-priority identifier back to back.

**P5-141 (MINOR). Nano node (D-395) against Mega node (D-408): what changes for communications.** Pins: the Nano has CAN on D10 to D13 with the interrupt on D3 and DCC on D2; the Mega has SPI on D50 to D53 with the interrupt on D2 and DCC on D3. SPI: on the Nano it served only the MCP2515; on the Mega it also serves up to three PN532 readers (D-409, P5-118). I2C: the Mega design drops the MCP23017 and PCA9685, and the lamps go on plain pins through TBD62083APG drivers (D-408), so a hung I2C bus can no longer stop the node's CAN reports, which removes the hazards in the nano note. RAM: 8 KB against 2 KB, so the Nano RAM bench check no longer applies (step 1 P5-35). The Mega has three free UARTs, usable for readers or a later serial link. Each Mega has a USB-B port (step 1 P5-9); neither board has a runtime USB link (D-439). A Nano node cannot take readers, and on the full layout most readers are beyond SPI reach of any turnout node whichever board is chosen (P5-130). Unchanged on either board: the CAN physical layer, the ISO1042 and the listen-only gateway (D-397, D-400). The full-layout board is TO CONFIRM. Evidence: review/nano-node-lamps-i2c-can-2026-12-21.md:33-34, :41, :98-162; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:233-234; review/rfid-13mhz-2026-12-20.md:88; review/turnout-interlock-2026-12-21.md:371; decisions.md:194 (D-397), :197 (D-400), :205 (D-408), :206 (D-409), :236 (D-439), :244 (D-447); main 3aeddf1 docs/om/full-layout.md:112-113; system-review.md:191 (P5-9), :273 (P5-35). Read in the area pass, not re-read. Action: write the CAN specification and the node CAN rules (P5-105, P5-116, P5-117) so they do not depend on the board, so the D-408 choice can still change without rework. Record the shared SPI (P5-118) as the main communications cost of the Mega, and the removal of I2C as its main gain. Feed both into owner work list item J.

**P5-142 (MINOR). The D-409 bench checks measure loop time, not lost DCC packets, with readers and CAN running.** NmraDcc decodes in the interrupt on the DCC input pin (D3 in the drawing). D-409 condition 2 puts the DCC input first, and condition 4 measures loop time against the keep-alive. Code that masks interrupts or delays the DCC interrupt (library SPI or I2C transfers, the servo timer) can corrupt bit timing without changing loop time. Whether the chosen libraries do this is UNVERIFIED. Lost packets fail safe (a stale aspect, a missed throw), but they drop signals to red in normal service and, with the packet-based proof of P5-108, can make a live district read dead. Evidence: decisions.md:206 (D-409); review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:233; review/dcc-feed-to-nodes-2026-12-21.md:37; system-review.md:273 (P5-35). Read in the area pass, not re-read. Action: add to the D-395 bench list (step 1 P5-35): count good and bad DCC packets on each Mega over a fixed time with all readers polling, CAN at its full frame rate, the servo moving and the lamps on, against a pass threshold set before the test.

**P5-143 (MINOR). The merged commissioning procedure has no DCC communication checks.** docs/om/commissioning.md step 5 proves one turnout but not its DCC path. Step 6, the coin test, has no check that the booster is in phase (D-412 rule 6, step 1 P5-51); a loco or lit car bridging a command-station-to-booster gap out of phase is a short (turnout-interlock:62). Step 6 also says that in each district the command station's short protection must trip and the district latches off until a person restores it (D-441). On A1 and A2 the booster trips, not the command station, and as designed a person has no way to restore the booster's latch (P5-110), so step 6 cannot be passed on A1 and A2 until PQ-104 is answered. The oval README says a loco bridging a gap is normal in DCC because every block has the same DCC signal (paraphrase); across a command station to booster gap that is true only when the booster is in phase. Missing checks: the node acts only on its own addresses; no DCC (tap unplugged) gives red and not lined; steady DC and DC-mode PWM read dead (P5-108); the aspect window expires (P5-124); the district-dead report reaches the Pi over CAN; removing RailSync powers A1 and A2 off (D-440). Evidence: main 3aeddf1 docs/om/commissioning.md:79-95, :97-100; kitt/layouts/oval-4x8/README.md:118; review/dcc-feed-to-nodes-2026-12-21.md:38; review/turnout-interlock-2026-12-21.md:62; system-review.md:273 (P5-35), :305 (P5-51). Read in the area pass, not re-read. Action: add these checks to the commissioning procedure, split as step 1 P5-35 proposes: bench checks first, powered checks after D-215. Qualify README.md:118 for district gaps. Rewrite step 6 for A1 and A2 per the answer to PQ-104.

**P5-144 (MINOR). D-440's district names B1 and B2 are also the names of blocks B1 and B2.** D-440 calls the programming track B1 and the command station's district B2. Elsewhere, B1 is the west curve block that includes T1 and T4, and B2 is the east curve with T2 and T3. The programming track is a separate 1 ft piece, not connected to the oval. A reader could take B1 to be the programming track's block and wire the DCC tap or district of T1 and T4 to the PROG output. No node should be on that output. Evidence: decisions.md:237 (D-440); questions.md:50 (Q-128); main 3aeddf1 kitt/layouts/oval-4x8/myAutomation.ino:18-19; docs/om/installation.md:106; kitt/layouts/oval-4x8/README.md:129-130; kitt/layouts/oval-4x8/diagram.toml:98-104. Read in the area pass, not re-read. Action: if the owner agrees (PQ-123), rename the districts in the docs, the wiring drawing and the D-440 record so they cannot be read as block names, and state in the drawing that no node taps the PROG output.

**P5-145 (MINOR). The Throttle can change the mode of the output that feeds RailSync.** After confirmation, the Throttle allows `<= X MAIN|PROG|OFF|NONE` on any output. Under D-440 the RailSync feed is a command station output (P5-127). A confirmed mode change on that output drops A1 and A2. Setting it to PROG feeds a programming waveform to the booster. What the booster does with that is UNVERIFIED; it could pass service-mode packets, CV writes included, to every decoder on A1 and A2 at full power. The Throttle already refuses raw writes to protected CVs, CV29 included (throttle_modes.py:218). DC modes and JOIN are already blocked. Evidence: main 3aeddf1 services/pi_services/throttle_modes.py:218, :224-226, :270; decisions.md:237 (D-440). Verified (read 2026-12-22). Action: block now, in the Throttle, every `<= X ...>` mode change on the command station output that feeds RailSync (B2's output under D-440, P5-127), and lift the block only as the owner's answer to PQ-111 allows.

**P5-146 (MINOR). Hut 0's I2C bus now drives only non-safety displays and kitt_mega handles a hung bus correctly; records still plan safety boards on that bus.** kitt_mega uses an I2C timeout of 3 ms with a TWI reset, keeps OE HIGH (dark) until every channel is written, releases OE on any error with a retry each second, and checks MODE1 each second. It has no nine-clock bus clear (Wire has none), and the PCA9685 has no reset pin, so a board that pulls SDA low stays dark until its power is cycled; that fails dark and is acceptable for a display. The bus serves the temperature bar (0x43) and the planned EPICAC boards (0x58 to 0x5B). Records on main still place safety outputs on it, all superseded by D-408 and D-421: signal boards at 0x40 and 0x41; turnout servos at 0x42; block lights at 0x46; turnout stop lights at 0x48 to 0x4B; turnout IR on hut 0 pins (ir_t1 to ir_t4). PR #193 section 7 also maps IR onto hut 0 pins. Evidence: main 3aeddf1 firmware/arduino/kitt_mega/kitt_mega.ino:120-132, :343-410, :509-510; docs/epicac.md:106, :110; docs/block-lights.md:5, :189-193; hardware/wiring/inventory.toml:154-156, :173-190, :1395, :1444; docs/hardware-reference.md:73; review/nano-node-lamps-i2c-can-2026-12-21.md:105, :115; PR #193 f984900 docs/turnout-clearance-sensors.md:250-264; decisions.md:205 (D-408), :218 (D-421). Read in the area pass, not re-read. Action: in the next docs round, mark those rows and the hut 0 address plan superseded, and state that hut 0's I2C bus drives no safety output. Any EPICAC driver code follows kitt_mega's bounded pattern (timeout, return-code check, OE dark on error, one retry per second per board) so a faulty EPICAC board cannot delay the OCC lines. Keep WS2812 off hut 0, as epicac.md:110 already says.

**P5-147 (MAJOR). The turnout Mega's timer, interrupt and start-up rules are not recorded, and one contact node is also the route relay gate, so a firmware error on D31 can energise the route relay against the sensed position.** Raised from MINOR on 2026-12-22. Timers: the Servo library, NmraDcc, the Timer2 carrier (D-416) and millis share the Mega's timers; the allocation is not recorded, and which timer each library takes on the 2560 is UNVERIFIED. Interrupts: DCC is on D3 and the MCP2515 INT on D2. The CAN interrupt handler should only set a flag (nano note, estimate). SPI used inside any interrupt would collide with a reader transaction unless it is declared to the SPI library. MCP2515 start-up: the MCP2515 is not reset with the Mega; it keeps its mode and any pending transmit, and in normal mode keeps acknowledging frames while the Mega is in its bootloader (inference). It has 2 receive buffers. Shared contact node: D31 (reverse contact) is the same node as the P-MOSFET gate for the route relay (contact closed, gate low, coil on), pulled up to 5 V through 10 kohm. If firmware sets D31 as an output driven LOW, the node goes low and the relay energises against the sensed position. A 1 kohm series resistor between the node and the pin does not prevent this, because the gate draws no current: the node sits at about 0.45 V with the 10 kohm pull-up (computed). That defeats D-397 addition 1, under which the route relay follows the point contacts directly in hardware, and sets the frog to the wrong polarity, which shorts the district when a loco crosses. The short trips the district, so the result is a stop, not unprotected motion; it rates MAJOR. Noise: the IR emitters (about 60 mA pulsed at 38 kHz) and the relay coils are on the logic regulator, sharing 0 V with SPI, CAN and the DCC opto output, and servo current returns through the same node 0 V (inference). Evidence: review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:60, :207, :218, :233, :239, :248-249; review/nano-node-lamps-i2c-can-2026-12-21.md:191, :195; decisions.md:194 (D-397), :213 (D-416); turnout-wiring.html:217. Verified (read 2026-12-22). Action: the firmware spec lists the timers and interrupts each library uses, with a compile-time check. No SPI use in any interrupt. At boot, the node sends an SPI RESET to the MCP2515 before it rejoins (P5-105 (h)), and sets the receive masks to reject every frame (P5-116). Separate D31's sense input from the gate node so the pin can only read, for example a diode with a series resistor, or a buffer (proposal); fit about 1 kohm between each other contact node and its Mega pin (proposal). Bench case: set D31 as OUTPUT LOW and then HIGH, with the points in each position; the route relay must not change. Move the IR emitters and coils to the accessory regulator. Use a star 0 V at the node terminal strip, with the servo return run direct to its regulator.

**P5-148 (MINOR). RFID read throughput: with fields switched one at a time, nothing checks each reader's revisit time against the tag dwell, and no maximum train speed is recorded for it.** A tag is over an antenna for 455 ms at 15 mph scale down to 68 ms at 100 mph. One exchange takes a few tens of ms, and the BOS-1 150 ms poll can miss a tag at 60 mph. D-409 condition 1 switches the fields one at a time. D-456 puts three readers per box at block ends, likely within the roughly 150 mm interference distance of each other (inference: positions not drawn), so all three readers on a Mega would alternate. At an assumed 30 ms per exchange (estimate), each reader gets one attempt about every 90 ms, so two attempts per pass need a dwell of at least 180 ms. The dwell is about 6825/v ms at v mph scale (from rfid-13mhz:54-57), so two attempts are not assured above about 38 mph scale; at 60 mph the dwell is 114 ms, about 1.3 attempts (computed). The two readers of a block sit at opposite block ends on different Megas, so direction comes from the order in which reads reach the Pi (pair_window_s). A missed read leaves identity or direction unknown, which is the safe direction but stops dispatch. Evidence: review/rfid-13mhz-2026-12-20.md:52-61; review/rfid-bom-test-oval-2026-12-21.md:50-51; decisions.md:206 (D-409), :253 (D-456); main 3aeddf1 services/pi_services/occupancy.py:170; kitt/layouts/oval-4x8/occupancy.toml:75-88; review/rfid-bom-test-oval-2026-12-21.md:45. Verified (read 2026-12-22). Action: set the maximum scale speed over readers, and require at least two read attempts per dwell at that speed. Alternate fields only between readers within the interference distance found on the bench. Time-stamp each read on the Mega and send the stamp in the CAN frame. Add a reader-pair-at-speed case to the D-410 bench checks; the $45.40 CAD bench lot Ron advised already includes a loco at about 60 scale mph over a reader pair (review/rfid-bom-test-oval-2026-12-21.md:45).

**P5-149 (MINOR). Rev H's TMC2209 configuration is write-only, and the fail state of each Rev H input depends on a sensor polarity the README does not state.** The Rev H README sets the TMC2209 UART as write-only from GP43 through 1 kohm, so a driver register reset goes unseen by the firmware. That the TMC2209 resets on a supply undervoltage and falls back to its pin and OTP defaults is datasheet behaviour not read (UNVERIFIED). Inputs: 10 kohm pull-up to 3V3, 4.7 kohm series, 100 nF, so an open lead reads HIGH. That is safe only if HIGH means "at limit" or "stop" for each sensor, and the README gives no polarity per input. The STOP input on J6 is closed-to-run with a pull-down, which is correct. Evidence: PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:16-18, :22; system-review.md:214 (P5-14), :287 (P5-42). Read in the area pass, not re-read. Action: re-write the driver configuration periodically and after every motor-supply switch closure, or wire the single-wire UART for read-back (UNVERIFIED on this board). State in the README, for each input, the sensor and the polarity, so that an open lead reads the safe state (normally closed contacts to 0 V: HIGH = at limit or stop).

**P5-150 (MINOR). Clocks and logs: three audits still write naive local times, the install does not check the zone or NTP, and the audits do not record whether a session was local or remote.** Three records still stamp naive local ISO times with no zone: the admin audit, the Throttle audit and roster edits. The fix is UL3 in the D-358 audit and is not merged; UL1, UL2, UL5, UL6 and US1 to US6 are merged. The installer has no step that prints the zone and NTP state (UD1, not merged), and the Pi's zone is not recorded. Scheduled laps wait for systemd-timesyncd to report a sync unless `--allow-unsynced-clock` is given, so whether automation can run depends on the Pi's network (P5-132). The Pi 5's RTC needs an optional battery that is not recorded. The admin audit, where developer-mode use and the D-375 limits will be recorded, logs the Pi user but not whether the session was on the local seat or remote. CAN frames will have SocketCAN wall-clock stamps; freshness must use the monotonic clock. Device messages include no time. Evidence: main 3aeddf1 services/pi_services/kitt_admin.py:364; services/pi_services/throttle_gui.py:1227; services/pi_services/link_locos.py:410; services/pi_services/lap_scheduler.py:35, :77, :273-274, :597, :853; hardware/parts/raspberry-pi-5.toml:807-811; review/utc-time-audit-2026-12-21.md:109, :143, :151, :157-159, :176; decisions.md:155 (D-358), :227 (D-430), :228 (D-431), :240 (D-443); review/can-pi-gateway-2026-12-21.md:36. Read in the area pass, not re-read. Action: land UL3 and UD1. Add a session-origin field (local, or remote with the D-497 reason: SSH, tmux, screen, mosh or a running screen-sharing server, D-496) to every admin and Throttle audit line (P5-112); logind alone does not detect a running screen-sharing server. At commissioning, record the zone (UTC), the NTP source and whether an RTC battery is fitted. The CAN reader's freshness and latch timing use the monotonic clock only.

**P5-151 (MINOR). Several records describe the communications design out of date:**
- CLAUDE.md:77-82 lists only the CSB1 and the Mega and names JMRI and the WebThrottle as normal CSB1 owners. It omits the booster CSB1, four Rev H J5 adapters, the BOS-1 adapter and the CAN gateway (a network interface with no tty). CLAUDE.md:12-14 says the replacement Pi and command station are not chosen; D-401 and D-402 chose them.
- link_tap knows only the links csb1 and rfid, and mega_feed taps the Mega as rfid although it reports occupancy and lamps.
- .env.example still sets RFID_READER_PORT=/dev/ttyUSB0, the CSB1's port.
- display_dashboard.py shows simulated values; shown on the layout display, they would present invented fridge readings.
- permission-modes.md N14 says developer mode is refused remotely, and link-monitor.md lists "the SSH refusal" as not built, with no D-375 or D-497 wording (P5-112); S57 (PR #236, open) changes N14.
- PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:15-16 calls the ESP32-S3-Zero's USB-C port "the link to the Pi (D-267)" and J5 a "Backup link"; D-333 makes J5 the only layout link, as the README's own :36 says.
- mega_feed, link-monitor.md and the kitt_mega README say "this Pi has HUPCL off"; that was the lost Pi (P5-135).
- ARCHITECTURE.md and firmware/README.md describe an MQTT and UART-to-MQTT bus that the decisions do not include.
- Alarms 3.2 and EPICAC section 1 still name RS-485 hut links.
- main docs/test-track-sensors/README.md:84-86 puts the fridge and unloader on the box-to-box data cable; D-333 and D-425 put them on Rev H J5 to the Pi.
- PR #122 records the RS-485 bus as decided while Q-044 is open, and its frame includes a Pi-commanded THROW, against D-228.
- PR #121 has Pi-to-hut LOCK, UNLOCK and ASPECT lines; D-320 superseded them, and D-400 excludes them on CAN.
- The nano note's "node floods" row names the removed gateway heartbeat; step 1 P5-54 covers only its cable-cut row (P5-140).
- The om drawings still show a Mega as the CAN gateway (marked TO CONFIRM).
- docs/om/installation.md:148 says a booster "may be needed later", but D-440 and docs/om/products.md:12 have one now.
- docs/link-monitor.md:1027-1030 plans SERVO_TURNOUT on the CSB1; D-412 replaced that with DCC accessory turnouts decoded on the nodes (P5-125).
- inventory.toml dcc_in_t1 puts the DCC input on the hut 0 Mega at D2, and the RFID rows still reserve D19 for it; under D-408 each turnout Mega has its own DCC input, drawn on D3.

Evidence: main 3aeddf1 CLAUDE.md:12-14, :77-82, :89; services/pi_services/link_tap.py:35; services/pi_services/mega_feed.py:24, :41, :108-120, :662; services/pi_services/.env.example:18; services/pi_services/display_dashboard.py:29, :44-50, :170-173; docs/permission-modes.md:330, :355-361; docs/link-monitor.md:291-292, :1027-1030, :1104, :1284; firmware/arduino/kitt_mega/README.md:106, :139; docs/ARCHITECTURE.md:12-28; firmware/README.md:5-6, :17; docs/kitt-link-alarms.md:94; docs/epicac.md:19; docs/test-track-sensors/README.md:84-86; docs/om/full-layout.md:11-13; docs/om/installation.md:83-94, :148; docs/om/products.md:12; hardware/wiring/inventory.toml:1344, :1358, :1408-1425. PR #122 1c1482b docs/full-layout-block-control.md:36, :239-246. PR #121 d41f9a7 docs/dcc-accessory-turnouts.md:262-267. PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:15-16, :36. review/nano-node-lamps-i2c-can-2026-12-21.md:247-248; review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html:233. decisions.md:96 (D-228), :103 (D-235), :130 (D-333), :197 (D-400), :198 (D-401), :199 (D-402), :205 (D-408), :209 (D-412), :222 (D-425), :237 (D-440), :314 (D-320); questions.md:153 (Q-044); system-review.md:311-320 (P5-54). Read in the area pass, not re-read. Action: correct each record in its next PR round; the KITT LINK and deploy items go in the next documentation bundle (D-235). Change the CLAUDE.md lines only through a PR the owner approves at its head, replacing the port table with one row per link: /dev/kitt name, owner program, isolation, baud, heartbeat each way, timeout action, allowlist, and default off or on. Add tap link names per link (hut0, elevator, fridge, pusher, basket_lift, bos1, can). Remove RFID_READER_PORT from .env.example. Mark display_dashboard as a scaffold that refuses to run without `--simulate` until it has a real data source. For PRs #121 and #122, state that the CAN design and D-228, D-320 and D-400 supersede the Pi-to-node messages. Add nano:247 to the step 1 P5-54 list. Correct PR #160 README:15-16 in its next round.

**P5-152 (MAJOR). The four Rev H J5 adapters may share one powered hub, which is a common-cause loss of every machine link, and no tally of Pi USB ports, hubs and isolators exists.** The owner-login reply on #153 allows boards linked on J5 to share a powered USB hub, "since J5 is already isolated". A hub reset, a lost hub supply or a hub fault drops every machine link at once, and on return the adapters re-enumerate, so kernel names can change (P5-101). Each board must then reach its own safe state on silence (P5-102). What powers the hub is not recorded. The J5 adapters power only the isolated side of the ISO7742DWR (PR #160 README:36), each Rev H board runs from its own 24 V supply (D-333), and D-242 keeps USB for data only, so the hub supply must not feed any board. D-267's own wording for Rev H sends the USB footprint through a USB isolator and the isolated-UART footprint (J5) through a USB-to-serial adapter, so the J5 path's barrier is the on-board ISO7742DWR, and the #153 reply treats it as enough for a shared hub. Devices on Pi USB under the current decisions: the command station CSB1 (isolator, D-327), the hut 0 Mega (isolator, D-327), the SH-C30G (isolator, D-400 (3)), the J5 hub with up to four adapters, BOS-1 (isolator, D-503) and the keyboard and mouse; the booster only for flashing (P5-101). That is at least six devices against the Pi 5's USB-A ports (four in the published specification, not read: UNVERIFIED), so at least one more hub is needed, and no record says which links share a hub or an isolator. A shared isolator or hub ahead of the CSB1 or the gateway would make one fault drop those links together. Evidence: #153 owner-login 03:35:37 UTC 2026-12-21 (issuecomment-7900713388); decisions.md:122 (D-267), :130 (D-333), :197 (D-400), :300 (D-503), :307 (D-327), :368 (D-242); PR #160 a6d956c hardware/beer_elevator/control_board/revH/README.md:36. Verified (read 2026-12-22). Action:
- In the P5-101 port map, record each Pi USB port, each hub and its supply, and each isolator, with the device on each. No hub feeds power to any board.
- Proposal: the command station CSB1 and the gateway each on their own Pi port and isolator, not behind the J5 hub or a shared isolator.
- Bench case: cut the J5 hub's supply with every board running; each board reaches its own safe state, and the Pi shows every machine UNKNOWN and holds the train.

**P5-153 (MINOR). D-410 asks Ron to evaluate the RFID approach in Phase 5 and advise on the purchase; from the communications side the reader part holds, and its connection to the Mega does not yet.** D-410 tentatively approves in full the test-track RFID approach (readers on the turnout Megas, D-409) and its purchase: 13 PN532 V3 readers and 50 plain MIFARE Classic 1K stickers, with allowances, $306.50 CAD before tax and shipping, the reader price an estimate. The owner places the order. Ron's advice was the $45.40 CAD bench lot first: 2 PN532 V3 ($30.00 CAD, estimate) and 10 plain stickers ($15.40 CAD), testing read range through cork and ties, two readers 150 mm apart, a loco at about 60 scale mph over the pair, and a sticker read through the owner's insulation under a metal chassis. Communications findings that bear on it: the readers share the MCP2515's SPI bus (P5-118); the only driver blocks (P5-119); the reader cable is not specified (P5-120); on the full layout most blocks are beyond SPI reach of a turnout node (P5-130); read throughput at speed is not checked (P5-148); and where the readers connect on each Mega is open (PQ-110). Every PQ-110 option keeps the same PN532 V3 board, so these findings change the wiring and firmware, not the reader part (Ron's reading; HSU on the V3 board is UNVERIFIED). The bench lot does not test the shared-bus fault cases (P5-118) or the loop budget (P5-119), which need a turnout Mega with an MCP2515. Evidence: decisions.md:206 (D-409), :207 (D-410); review/rfid-bom-test-oval-2026-12-21.md:45. Verified (read 2026-12-22). Action: put Ron's advice to the owner (PQ-122).

### Owner questions

**PQ-101 (SAFETY). May Ron fix the USB port map (which device goes in which labelled Pi or hub port) as part of the first power-on procedure, and require adapters with serial numbers for J5 and BOS-1?** (P5-101, P5-152)
Every port default is a kernel name and the udev rules are commented out. Both CSB1 have a CH340C with the same USB id; that it has no serial number is widely published but UNVERIFIED. No transport checks identity before its first write. Q-157 is answered for BOS-1's isolator (D-503); the adapter type is still open.
- (a) Yes: /dev/kitt names keyed on serial number, or on the labelled physical port where there is none; identity checked before the first write; FTDI or CP2102N class adapters for J5 and BOS-1.
- (b) Kernel names, with a manual check at each start.

Ron advises (a). (b) depends on a person noticing a swap, which D-001 does not accept.

**PQ-102 (SAFETY). D-002 already gives every serial port one owner and keeps a new feature off by default. For each machine and BOS-1 link, may Ron add a written link spec (identity check, heartbeat each way, the device's safe state on Pi silence, message classes, allowlist) and refuse every other program, Claude sessions on the Pi included?** (P5-102, P5-152)
The Rev H protocol has no Pi heartbeat and no identity, and RESET makes the cart home. No Pi service exists for any machine or for BOS-1. The owner runs Claude sessions on the Pi (questions.md:183). Q-153 and Q-154 (open) ask for the unloader's safe state and for no station motion after power-up or RESET until the train state is confirmed.
- (a) Yes: a link spec for each link before it is used.
- (b) No link spec; each service is reviewed as it comes, under D-002 alone.

Ron advises (a). The link spec is what makes a silent or swapped board safe; (b) leaves the safe state on Pi silence unstated.

**PQ-103 (SAFETY). D-249 and D-400 stand: the Pi's CSB1 port owner sets "lined" in the first build, the latch expires on its own before any automated run, and route c is the later upgrade. Is route c also required before any unsupervised automated run through a turnout?** (P5-104)
A Pi fault that sets the wrong latch, or keeps one set, lets a sequence move a train over points that are not proven, and the node's red override does not stop a train an EX-RAIL sequence is driving. The condition is the P5-104 latch-writer rules.
- (a) Yes: supervised runs only until route c exists.
- (b) No: D-249 and D-400 as written, for all automation.

Ron advises (a). An unsupervised run has no person to catch a wrong latch.

**PQ-104 (SAFETY). How is a latched booster district (A1 or A2) restored after a trip?** (P5-110)
D-441 requires power to return only on a person's command. A booster trip is not reported to the command station or the Pi. The booster sees only RailSync, so it cannot tell a person's restore at the command station from a RailSync pair that breaks and reconnects, or from a retry on the feeding output. Whether ONRAILSYNCON exists in the firmware that will run is UNVERIFIED. Restoring automatically when RailSync returns would conflict with D-441 and is not offered.
- (a) A person restores it from the command station: track power off and on on the output that feeds RailSync, with every loco e-stopped first. This also drops and restores B2 (and PROG, if the whole command station is cycled). If the command station's supply is cycled, it may reset, needing the P5-101 identity check and a new P5-103 broker link; whether it resets with USB connected through the isolator is UNVERIFIED. It meets D-441 only with the feeding output's auto-retry disabled (PQ-111) and the RailSync pair fixed in place.
- (b) A person restores it at the booster: its own reset button (SW101, hardware/parts/ex-csb1.toml:25) or a wired reset, with every loco e-stopped first. B2 and PROG are not touched. The booster script must then not power on from RailSync alone; whether EX-RAIL on the booster can latch until a local input is UNVERIFIED.

Ron advises (b), once a bench check shows the booster script can hold its outputs off until the local reset. It ties the restore to a person at the booster and does not depend on RailSync behaviour. Otherwise (a).

**PQ-105 (SAFETY). D-267 already makes every Pi-to-board link USB only. Must every radio on a layout board also be off (both CSB1, and the ESP32-S3-Zero on Rev H and BOS-1), with 13.56 MHz RFID sensing named as allowed?** (P5-111)
D-344 (3) bars wireless only on riley316's elevator, fridge and lift purchases. Every CSB1, Rev H and BOS-1 board has an on-board radio. A CSB1 access point would accept phone throttles with no Pi, allowlist or caps.
- (a) Yes: radios off on every layout board, checked at commissioning; RFID sensing allowed.
- (b) D-344 as worded, per purchase.

Ron advises (a). A radio left on is a second path to the CSB1 or a machine (D-001, D-228).

**PQ-106 (SAFETY). Make "Wi-Fi and Bluetooth confirmed off on both CSB1" a condition of the first track power-on, alongside D-451?** (P5-111)
The replacement CSB1 arrive with firmware whose version (H3) and Wi-Fi state are unknown, and the booster has no KITT config on main.
- (a) Yes: start banner read, access-point scan and KITT's config flashed (with the owner's yes and a backup) on both boards before any rail is connected.
- (b) Flash later, after first track power.

Ron advises (a). Under (b) the first power-on may run with an open throttle server.

**PQ-107 (SAFETY). May any screen-sharing server (wayvnc, Raspberry Pi Connect) be installed on the KITT Pi at all?** (P5-112)
Under D-496 a running server counts as remote, so a session at the Pi's own screen is view only while one runs, and D-497 makes every remote session view only. Detection is by known process names, so a new or renamed server is not caught (permission-modes.md:358-360).
- (a) No: none installed; remote viewing only over SSH (view only under D-497).
- (b) Installed but not running by default, started only for remote viewing.

Ron advises (a). It removes the detection gap and keeps the Pi's own screen usable.

**PQ-108 (SAFETY). On the Mega node, are the IR emitters driven per beam or by one shared drive (owner question N3)?** (P5-113)
PR #193 states that a shared drive lets a blocked receiver read a neighbouring emitter as CLEAR. Per-beam drive needs three spare pins; the Mega has about 19.
- (a) Per-beam drive: three enables gating the D10 carrier, one emitter per slot.
- (b) One shared drive as drawn.

Ron advises (a). (b) cannot detect crosstalk (D-001).

**PQ-109 (MAJOR). Once the turnout nodes are fitted, does a by-hand throw from the Throttle (`<T id x>` through the CSB1 port) stay allowed under D-228?** (P5-116)
The node applies its IR and route-in-use checks to every DCC throw, whoever sent it. Developer switch X14 lets a hand throw, raw `<T id 0/1>` included, skip the Pi-side IR check (permission-modes.md:310, :326). Once IR moves to the turnout Megas (D-408), the Throttle's IR check has no data source until a can0 reader exists (P5-115), so under D-001 it refuses. D-497 makes remote sessions view only. `</ LATCH>` stays blocked in the Throttle (P5-104).
- (a) Yes: it is a person's command at the Pi's own screen, and the node's checks apply.
- (b) No: turnouts move only from EX-RAIL routes.

Ron advises (a), with the Pi-side IR check reading the node's CAN report once it exists.

**PQ-110 (MAJOR). Where do the test-track readers connect on each turnout Mega?** (P5-118, P5-119)
The readers share D50 to D52 with the MCP2515, so a reader or lead fault silences the node on CAN. Serial1 to Serial3 are free while the readers stay on SPI.
- (a) PN532 HSU on Serial1 to Serial3, three per Mega, with DCC kept on D3. No firmware exists; uses all three UARTs.
- (b) A separate bus on a USART in master SPI mode. Needs the USART's XCK clock pin; on the Arduino Mega 2560 reference board XCK0 to XCK3 (PE2, PD5, PH2, PJ2) are not brought out to a header (Ron's reading, UNVERIFIED for the KS0002), which may rule (b) out.
- (c) Software (bit-banged) SPI for the readers on spare pins, which keeps the MCP2515 alone on hardware SPI with no new parts; it costs loop time and must follow the P5-119 state-machine rules.
- (d) A separate reader controller per box on the CAN chain, the RFID note's original recommendation (review/rfid-13mhz-2026-12-20.md:10, :90); adds a board and an isolated CAN interface per box, cost not estimated here.
- (e) The shared SPI, with a tri-state buffer on each reader lead enabled only by that reader's CS.

Ron advises (c) for the test track if a bench check shows the loop budget holds, otherwise (a). Both keep the readers off the MCP2515's bus with no new parts. (b) depends on an XCK pin; (d) matches the full-layout plan (PQ-112) but adds four boards; (e) keeps the shared failure path.

**PQ-111 (MAJOR). Where does the booster's RailSync come from?** (P5-127, P5-145)
D-412 requires a dedicated command station output; D-440 uses both outputs for B2 and PROG. From B2's output, a short in B2 or on the RailSync pair drops all three districts, and B2 retries cycle the booster. With an 8874 shield fitted, the CSB1 has no free GPIO (hardware/parts/ex-csb1.toml:24; turnout-interlock:80), so the CSB1-side district detectors could then be read only over I2C, which P5-108 finds unsafe as a raw poll. The brief says the shield is owned and the inventory says planned (turnout-interlock:81).
- (a) An 8874 shield stacked on the command station, with track C as the dedicated feed (about $57.70 CAD, or $0.00 CAD if the shield is owned; MOTOR_SHIELD_TYPE changes). Adds a part to D-440's arrangement.
- (b) B2's output, recorded as a departure from D-412, with the P5-110 handlers and B2's auto-retry disabled (D-441).
- (c) Q-128 option B: command station A as the dedicated feed, B as PROG, two running districts A1 and A2 on the booster. Removes B2, which replaces the owner's own D-440 arrangement (Ron had advised one district).

Ron advises (a) if the shield passes its power bench check and the district detectors get a read path other than a raw I2C poll (P5-108), otherwise (c). (b) only once a bench check proves that auto-retry on B2 is disabled.

**PQ-112 (MAJOR). On the full layout, where do the RFID readers connect?** (P5-130)
On the oval every block end is at a turnout; on the full layout many blocks have no turnout. D-409 condition 5 requires a short lead from each reader to its controller, and a Nano node cannot take readers.
- (a) Separate reader controllers on CAN, one per block group, with the turnout nodes' isolated CAN interface.
- (b) Readers on the nearest turnout node, with SPI line drivers.

Ron advises (a). (b) puts long SPI leads beside the track feeders.

**PQ-113 (MAJOR). Does the KITT Pi join the office network by Ethernet or by Wi-Fi, and is SSH key-only acceptable?** (P5-132)
The Pi needs a network for git, NTP and the Claude sessions run on it. SSH password login and the firewall are not specified, and the Mosquitto snippet offers an open listener with anonymous access.
- (a) Ethernet, SSH by key only, a firewall allowing SSH only, the Pi's Wi-Fi off.
- (b) Wi-Fi for the office network only, with the same SSH and firewall settings.
- (c) As delivered.

Ron advises (a) if an Ethernet port is available, otherwise (b).

**PQ-114 (MAJOR). Q-044, after Phase 5: which links do the huts, machines and order stations use?** (P5-134) This card gives facts for the owner's decision after Phase 5; it is not a decision.
Under D-408 as the working assumption, every sensing and turnout node is a CAN node with the Pi listen-only (D-400). Machines and BOS stations need answers or commands from the Pi (D-425; BOS-1 protocol), so on the turnout CAN bus they would need a transmitting gateway, which D-400 excludes. RS-485 polled by the Pi conflicts with D-228 only where its frames include commands such as PR #122's THROW. D-503 asks this step to set out the BOS station bus, and D-501 requires room for more stations, trains and lifts.
- (a) CAN for all sensing and turnout nodes; Pi-commanded machines and BOS stations on their own isolated links (USB within reach, through an isolator; beyond it, a separate RS-485 station bus or point-to-point RS-485), never the turnout CAN segment.
- (b) One RS-485 polled bus for huts, machines and stations, beside the CAN turnout bus.
- (c) Everything on CAN, with a transmitting gateway (needs a change to D-400).

Ron advises (a), confirmed after the test-track CAN bench checks and once the full-layout track plan and the station and service block locations are known.

**PQ-115 (SAFETY). How does block occupancy reach EX-RAIL, and where do the test-oval BD20 outputs land?** (P5-107)
No designed path takes occupancy to EX-RAIL; today it reaches EX-RAIL only through the Pi. The merged O&M lands the BD20s on hut 0; D-456 puts each BD20 in a turnout box. With a shield fitted the CSB1 has no free GPIO.
- (a) BD20s on the turnout Megas, reported on CAN; the Pi sets an expiring "block clear" latch per block on the CSB1 under the P5-104 rules. Pi offline: every block counts occupied and nothing runs.
- (b) BD20s on the turnout Megas; each output EX-RAIL needs is also wired to a CSB1 sensor input through an optocoupler. Pi offline: EX-RAIL keeps occupancy, but the CSB1 needs an input path (an expander, with the P5-108 problems).
- (c) BD20s on hut 0 as in the merged O&M, with no EX-RAIL path. Pi offline: EX-RAIL has no occupancy.

Ron advises (a) for the test track. It fails to "occupied" with the Pi offline and needs no new CSB1 inputs; (c) leaves EX-RAIL blind.

**PQ-116 (SAFETY). Does "district live" mean decoded valid DCC packets, amending D-412's edge rule?** (P5-108)
D-412 treats no DCC edges for a short window as a dead district (rule 2 of the DCC feed note). Edges also come from DC-mode PWM, CSB1 retry pulses and a noisy tap, so an edge count can read a dead district live.
- (a) Yes: live only on valid packets decoded at a minimum rate within a set window, at the nodes and at the CSB1-side detectors.
- (b) Keep edges, with a retriggerable monostable after the 6N137.

Ron advises (a). Only packet decoding rejects PWM and retry pulses (D-395's "fresh DCC-presence proof").

**PQ-117 (SAFETY). What does the CSB1 do on a district-dead event?** (P5-108, P5-109, P5-110)
The interlock note's handler stops trains in and towards that district (turnout-interlock:494), but EX-RAIL has no map of which loco is in which district. A district with power and no DCC stops its locos only when power is removed (P5-109).
- (a) Stop trains in and towards that district only, as the interlock note has it.
- (b) E-stop every loco, and power off the dead district's output.
- (c) Power off every output.

Ron advises (b) until EX-RAIL can tell which loco is in which district, then review (a). It stops the locos that DCC can still reach and removes power from those it cannot.

**PQ-118 (SAFETY). Are the lap's ON and GO answers typed only on a wired keyboard, with the Pi's Bluetooth off?** (P5-111, P5-131)
The lost Pi used a Logitech Unifying wireless keyboard and mouse, and the motion answers were typed on it. D-344 does not say whether the rule covers that input.
- (a) Yes: a wired keyboard and mouse, the Pi's Bluetooth off.
- (b) A wireless keyboard allowed.

Ron advises (a). A wireless keyboard is a radio path to the motion prompts.

**PQ-119 (MAJOR). Do the street lamps' sun-time commands reach the turnout nodes as DCC accessory packets from EX-RAIL, or from the Pi over CAN?** (P5-116)
D-396 left the path open, with Ron's advice then CAN. Under D-400 (2) the gateway only listens, so the Pi over CAN needs a transmitting gateway. The interlock note asks the same question (turnout-interlock:740).
- (a) DCC accessory packets from EX-RAIL, the same path as aspects (D-320).
- (b) From the Pi over CAN, as a change to D-400.

Ron advises (a). It keeps the Pi off the node bus.

**PQ-120 (MAJOR). Must a signal head that leads into another district show red unless its node has proof that district is live?** (P5-126)
A node lowers its heads only when its own district is dead, so a head guarding the entrance to a dead district can show proceed. This changes the approved NODE-TC design (D-395, D-412).
- (a) Yes, with a second DCC-presence input on the district ahead for each such node.
- (b) Yes, by placing district gaps so that no head leads across a district boundary.
- (c) No change; EX-RAIL checks the district ahead.

Ron advises (b) for the test oval if the gaps allow it, otherwise (a). (c) depends on the CSB1-side detectors, which are not designed.

**PQ-121 (MAJOR). Does the keep-alive-switched lamp rail, with the TBD62083 inputs pulled down, meet D-397 addition 2 on the Mega node?** (P5-122)
D-397 addition 2 names "the lamp rail switched by the keep-alive" as one accepted wiring and adds a PCA9685 OE cut; the Mega node has no PCA9685 (D-408). The pull-downs are from the diagram; the datasheet check comes first.
- (a) Yes, once the datasheet confirms the pull-downs.
- (b) No: source (high-side) drivers so that a short to 0 V reads dark.

Ron advises (a). (b) is a part change for a display-only fault (D-320).

**PQ-122 (MINOR). D-410: order the full RFID set now, or the bench lot first?** (P5-153)
The communications findings change how the readers connect, not the reader part. The bench lot tests read range and two readers at speed, not the shared-bus faults.
- (a) The $45.40 CAD bench lot first; the full $306.50 CAD order after its cases pass and PQ-110 is answered.
- (b) The full $306.50 CAD order now, as tentatively approved; the bench cases run on the first readers received.

Ron advises (a), as before. Reader count and positions depend on PQ-110 and the read-at-speed result (P5-148).

**PQ-123 (MINOR). May the districts be renamed so they cannot be read as block names B1 and B2?** (P5-144)
D-440 calls the programming track B1 and the command station's district B2; blocks B1 and B2 are the west and east curves.
- (a) Yes: new district names in the docs, the wiring drawing and the D-440 record.
- (b) Keep the names.

Ron advises (a). A wrong reading could put a node's tap on the PROG output.

### Unverified items

USB, serial and the Pi:
- Whether a CH340 replugged while its old fd is held re-enumerates as ttyUSB1 on the replacement Pi; whether the CH340 has a unique serial number (widely published that it has none, not read).
- Whether the ADuM3160 passes a downstream USB unplug to the Pi as a disconnect, or presents silence.
- Whether the ESP32-S3-Zero's native USB under the BOS-1 MicroPython build enumerates as /dev/ttyACM* (USB id 303a:xxxx).
- The chip and serial-number support of the J5 and BOS-1 USB-to-serial adapters (not chosen).
- Whether the `<=>` reply or an EX-RAIL PRINT can tell the command-station CSB1 from the booster on the replacement firmware; what a booster does with a serial `<1>` or `<t ...>` sent to it on the wrong port; whether DCC-EX ignores text outside `< >`.
- HUPCL default on the replacement Pi OS image; whether ModemManager or brltty are installed and probe the CH340 or 16U2; whether a program that changes DTR and RTS one at a time resets the CSB1. The one-open-no-reset result (main docs/lap-test.md:221) applies to the lost CSB1 without an isolator only.
- ISO7742DWR outputs high when the far side is unpowered: from D-287 (decisions.md:347), not read from the TI datasheet.
- The Pi's network link, SSH configuration, whether wayvnc or Raspberry Pi Connect is installed, the zone, the NTP source and the RTC battery.
- The Raspberry Pi Connect process names as /proc/<pid>/comm shows them, and whether wayvnc or Connect runs all the time on the Pi (review/specs-s44-s45-s57-2026-12-22.md:241, :264); D-496 detection depends on these names (P5-112, PQ-107).
- The S57 PR #236 diff (head and title only read).
- Pi 5 Wi-Fi and Bluetooth, and its USB-A port count (four): published specification, not read (P5-152).
- What powers the J5 hub, and the names the adapters take after a hub reset (P5-152).
- Whether the command station CSB1 resets when its supply is cycled with USB connected through the isolator (PQ-104 (a)).

Wireless:
- Wi-Fi and Bluetooth state of the firmware the replacement CSB1 arrive with, their firmware version (H3), the booster's shipped config and script, and whether DCC-EX's Bluetooth serial option is off by default.
- Whether boot.py on the BOS-1 and Rev H ESP32-S3-Zero boards starts WebREPL or a radio.
- MIFARE Classic UID cloning: published, not verified.

CAN:
- Whether the MCP2515 keeps retransmitting a pending frame while the Mega is in reset or hung, and whether it keeps its mode and pending transmits across a Mega reset (inference from the separate chip).
- Whether a lone node with a listen-only gateway retransmits without end and never goes bus-off, and what the gateway then delivers: copies, error frames or nothing (ISO 11898-1 not read; can-pi-gateway:143 marks it est.; P5-105); the 96 us longest dominant run (computed, standard not read).
- Whether the chosen MCP2515 Arduino library blocks on a dead bus; the MCP2515 one-shot mode and abort-transmission controls (datasheet not read).
- Whether the KS0002 Mega has a unique id the 2560 firmware can read.
- Whether the Linux kernel drops transmit requests on a listen-only CAN interface; whether the KITT Pi uses systemd-networkd (ListenOnly=) or NetworkManager; the SocketCAN error-frame subscription needed to see gateway overflow (documentation not read).
- SH-C30G listen-only behaviour on this board, receive buffer depth, overflow reporting, isolation rating, USB current and latency through the isolator.
- Full-layout node count and chain length (track plan not available); the 45 to 90 m chain estimates are from PR #122 and the nano note, not measured. The 30 % bus-load margin is a design estimate.
- RS-485 has no bus arbitration for unsolicited hut reports: Ron's engineering reading, no standard read.

DCC:
- Whether the roster decoders (6313 Tsunami2, 645, 3176, 688) support the NMRA packet time-out CV11, and their current values.
- What a command station or booster CSB1 output does on an ESP32 firmware hang (steady level, off, or the waveform peripheral repeating the last packet; also system-review.md:452).
- Whether ONOVERLOAD fires on a CSB1 running as a booster; whether ONRAILSYNCON exists in the firmware that will run (turnout-interlock:589); what the seller's default booster script does on ONRAILSYNCON; whether a booster script can hold its outputs off after a trip until a local reset (PQ-104 (b)); what a booster does when its RailSync source is switched to PROG, including whether service-mode packets reach decoders on A1 and A2 (P5-145).
- What each roster decoder does with analog mode off on a steady DC level, on PWM and on a retry pulse train (P5-109).
- Whether the replacement firmware supports DCC_SIGNAL or DCCX_SIGNAL, and whether EX-RAIL sends an unchanged aspect again; the DCC track time used by refreshing all signal heads on four turnouts while locos run.
- Whether the CSB1 sends stored turnout positions again at power-on.
- DCC-EX HAL behaviour when an I2C expander fails at runtime (whether an EX-RAIL sensor keeps its last value).
- The DCC-EX accessory address arithmetic with and without DCC_TURNOUTS_RCN_213, against NmraDcc's address modes.
- NmraDcc packet buffer depth, the time span of the three accessory-packet copies on a CSB1 output, and whether NmraDcc loses packets while the readers, MCP2515 and servo libraries run.
- How an 8874 shield stacked on the command station takes power, and whether one is owned (the brief says owned, the inventory says planned; turnout-interlock:81).
- The RailSync-to-output delay and the booster's phase relative to the command station (step 1 P5-51).
- Whether EX-RAIL can expire a latch on a missed refresh and clear a latch set by serial `</ LATCH>` (also step 1 P5-4).

Local buses:
- Red PN532 V3 board: whether MISO goes high impedance when SS is high, its I/O voltage, whether its MISO high reaches the ATmega2560 VIH (3.0 V, datasheet not read), whether it can connect to a 5 V Mega directly, and whether a board with its rail off is back-powered through SCK, MOSI and SS strongly enough to load the bus.
- PN532 exchange time per InListPassiveTarget with and without a tag ("a few tens of ms", estimate) and its maximum SPI clock (5 MHz appears only as a comment in PR #189 main.py:27); PN532 HSU on Serial1 to Serial3 (no firmware exists); ATmega2560 USART master SPI mode and the SS-input behaviour (datasheet not read).
- SPI reach to readers beyond about 0.5 m (D-409 condition 5); reader positions and lead lengths on the oval; whether the three readers of a box sit within field interference distance of each other.
- Keep-alive (about 100 ms) and watchdog period (about 250 ms) are estimates; no turnout firmware exists, so no loop time can be stated. The loop-time arithmetic (2 to 6 times the keep-alive with faulty readers) and reader attempts per dwell use estimates: 30 ms per exchange and the BOS-1 200 ms timeout.
- Timer allocation of the Servo library and NmraDcc on the ATmega2560; that servo pulses continue during a loop stall is inferred from the library structure.
- TBD62083APG input pull-downs and pinout (from the diagram; datasheet not read).
- Whether the KS0002 Mega brings out any USART XCK pin (PQ-110 (b)); on the Arduino Mega 2560 reference board XCK0 to XCK3 (PE2, PD5, PH2, PJ2) are not on a header (Ron's reading, schematic not read). The loop cost of software SPI for the readers (PQ-110 (c)).
- TMC2209 register reset on undervoltage, and whether Rev H's 1 kohm single-wire UART allows read-back.
- KS0002 bootloader behaviour after a watchdog reset (wdt_bench not run on any KS0002).
- Maximum scale speed of the roster locos over the readers.

Records and scope:
- Where the test-oval BD20 outputs land (hut 0 Mega, CSB1 inputs or turnout Megas; turnout-wiring.html:260; PQ-115), and which districts T1 to T4 and blocks B1 to B6 belong to under D-440 (system-review.md:466).
- The fridge's Pi link hardware: #172 says only "an ESP32 with MicroPython"; #153 (03:24 UTC 2026-12-21) puts it on a Rev H J5, and that is not yet in a PR.
- The CAN area did not read the #189 diff (over the API line limit).
- Every price in this section is a repo figure or estimate, not a quote.

## MAX7219 for the turnout node lamps (Phase 5, owner work list item K)

Basis: owner work list item K (handoff/owner-work-list-2026-12-20.md:75), written for Ron XIV on 2026-12-21 by a workflow worker. Paper evaluation only; nothing is bought, built or powered under Phase 5 (D-487, decisions.md:284).

Sources read on 2026-12-21: the coordination worktree (decisions.md, system-review.md, review/node-tc-bom-4-turnouts-2026-12-21.md, review/nano-node-lamps-i2c-can-2026-12-21.md, review/rfid-13mhz-2026-12-20.md, review/rfid-bom-test-oval-2026-12-21.md, review/test-track-order-list-2026-12-21.md, review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html); main at 3aeddf1 (docs/epicac.md, docs/block-lights.md, docs/equipment-tags-proposals.md). PRs #160 (a6d956c), #189 (681375a) and #193 (f984900) were searched for MAX7219, MAX7221, TBD62083, ULN2803, "signal lamp" and "lamp driver" and have no hits; #147 is merged (head 39247e3, merge commit 7c529fb) and has one general line on NODE-TC lamps. Manufacturer data, read 2026-12-21:
- MAX7219/MAX7221 data sheet 19-4452 Rev 6 (8/21), Maxim Integrated (now Analog Devices). analog.com did not answer (two fetches and a curl timed out at 30 s), so the PDF was read from a university mirror (ece-classes.usc.edu/ee459/library/datasheets/MAX7219-MAX7221.pdf). Whether analog.com has a later revision is unverified. Cited below as "MAX7219 DS p.N".
- Toshiba TBD62083A series data sheet dated 2026-05-13 (toshiba.semicon-storage.com docget did=29893). Cited as "TBD DS p.N".
- DigiKey.ca product pages for MAX7219CNG+, MAX7221CNG+ (search result) and TBD62083APG.

Severity levels are SAFETY, MAJOR and MINOR. D-001 applies throughout: a lamp state that is not proven dark or red counts as a possible proceed. Money is in CAD before tax and shipping. Finding ids here are provisional (K-1 to K-9, KQ-1); Ron renumbers them when the note moves into system-review.md (step 2 uses P5-101 on).

### Summary

Item K asks whether the MAX7219 LED driver should replace the TBD62083APG sink drivers that D-408 assumes for the 16 lamps per turnout node (4 three-lamp heads and 4 block lights, D-396, decisions.md:193). On the Nano node (D-395) the lamp driver it would replace is the PCA9685 (D-320, D-397), because a Nano has no 16 free pins (review/nano-node-lamps-i2c-can-2026-12-21.md:46).

The MAX7219 drives up to 64 LEDs from one chip and 3 MCU pins, with a constant-current segment driver and 16-step digital brightness (MAX7219 DS p.1, p.8). Those gains do not matter on a Mega, which has about 20 spare digital pins with the readers fitted (review/rfid-bom-test-oval-2026-12-21.md:35). Against D-397 and D-001 it is weaker than the TBD62083APG in four ways:
- It does not go dark when the controller resets. It has no reset input and keeps showing the last aspect for as long as its 5 V is present (K-1).
- One corrupted write to its display-test register lights every lamp, every green included, and shutdown does not clear it (K-2).
- On the Mega's SPI bus it takes in every reader and CAN transfer, it cannot share MISO, and it has no register read-back. A fault on a reader lead can stop lamp updates (K-3).
- One chip and a matrix serve all four heads, so one fault reaches every head (K-4).

It also costs more: $38.46 CAD a chip against 2 x $4.41 CAD (K-8).

**Recommendation: do not use the MAX7219 (or MAX7221) for the turnout node signal and block lamps on either board.** Keep the TBD62083APG on plain pins for the Mega (D-408), with the lamp rail switched by the keep-alive. Keep the source-wired PCA9685 with the keep-alive OE gate for the Nano (D-395, D-397). The MAX7219 stays an option for EPICAC on hut 0 (main docs/epicac.md:107), which is outside this item. If the owner still wants a matrix driver on the turnout nodes, the conditions are in KQ-1 (b). Not a decision; owner question KQ-1.

### Comparison

| Point | MAX7219 (MAX7221 where different) | TBD62083APG, 2 per node (D-408) | Evidence |
|---|---|---|---|
| Lamps per chip | 64 (8 digits x 8 segments, common-cathode matrix); one chip covers a node's 16 lamps | 8 channels; 2 chips per node | MAX7219 DS p.1; TBD DS p.1; review/node-tc-bom-4-turnouts-2026-12-21.md:122 |
| Lamp wiring | Each head's 3 lamps on one digit (common cathode), lamps on segments; 4 digits x 4 segments for 16 lamps. Needs common-cathode heads | Common anode on the switched lamp rail, one cathode wire per lamp (diagram row 23) | MAX7219 DS p.1; turnout-wiring.html:224 |
| Current per lamp | Peak segment current set by one RSET, up to 40 mA (30 to 45 mA at 25 C); digit sink 320 mA at 0.65 V. With 4 digits scanned at 31/32 intensity, average per lamp = 40 x 1/4 x 31/32 = 9.7 mA (computed), in 40 mA pulses | Steady 10 mA per lamp through its own resistor; output rating 500 mA/ch, 50 V | MAX7219 DS p.2, p.8; TBD DS p.1, p.3; review/node-tc-bom-4-turnouts-2026-12-21.md:35 |
| Digits allowed | Scan limit of 3 digits or fewer caps segment current at 10, 20 or 30 mA (Table 9); 4 digits avoids the cap | Not applicable | MAX7219 DS p.10 |
| Multiplexing | Yes. 8 digits scan at 500 to 1300 Hz (800 typ); N digits at 8 fOSC/N, so 4 digits = 1000 to 2600 Hz (1600 typ, computed) | None; static drive | MAX7219 DS p.2, p.9 |
| Brightness | One RSET and one 16-step intensity register (1/32 to 31/32) for all lamps on the chip; no per-colour balance | Per-lamp resistor sets each colour; no dimming (on/off pins, D-408) | MAX7219 DS p.8-9; review/node-tc-bom-4-turnouts-2026-12-21.md:122, :124 |
| MCU pins | DIN, CLK, LOAD (3); DIN and CLK can share MOSI and SCK | 16 plain pins | MAX7219 DS p.5; review/node-tc-bom-4-turnouts-2026-12-21.md:124 |
| Serial interface | 16-bit word, MSB first, shifted on CLK rising edge, latched on LOAD rising edge, 10 MHz. MAX7219 shifts on every CLK whatever LOAD is; MAX7221 only while CS is low. DOUT is never high-impedance (both) | None | MAX7219 DS p.5-6 |
| Read-back | None. DOUT echoes the shift register 16.5 clocks later, not the latched registers | Firmware can read the pin registers (MCU side only) | MAX7219 DS p.5-6 |
| Power-up | Control registers reset, display blanked, chip in shutdown; digit RAM state not stated | Inputs held low by an internal resistor to GND (value not stated): outputs off | MAX7219 DS p.7; TBD DS p.2 (equivalent circuit) |
| Controller reset with 5 V present | No reset pin; register contents kept with V+ up (digit registers "typically" down to 2 V; control registers not stated); last aspect stays lit | MCU pins float, inputs pulled low, lamps dark | MAX7219 DS p.5-6; TBD DS p.2; review/node-tc-bom-4-turnouts-2026-12-21.md:128 |
| Dark by hardware | Only by removing V+ on the data sheet's stated terms (shutdown is a register; display test overrides it). Opening the RSET path may also stop segment current, but the data sheet does not state the output in that state (unverified) | Lamp rail switched by the keep-alive (D-397 (2)); inputs pulled low | MAX7219 DS p.6, p.10; decisions.md:194; turnout-wiring.html:223-224 |
| Supply | 4.0 to 5.5 V; 8 mA quiescent; up to 330 mA with 8 segments at 40 mA; 150 uA in shutdown; 10 uF plus 0.1 uF at the chip | Inputs 2.5 V min on, 0.6 V max off; no supply pin | MAX7219 DS p.2, p.10; TBD DS p.1, p.4 |
| Dissipation, this use | 5.25 x 0.008 + (5.25 - 1.8) x (31/32 x 0.040 x 4) = 0.58 W (computed with the DS formula and the DS example VLED of 1.8 V) against 1066 mW for the narrow PDIP (rating headed TA = +85 C but derated 13.3 mW/C above +70 C, so the 85 C figure is ambiguous); junction rise 0.58 x 75 C/W = 44 C (computed). The CNG part is rated 0 to +70 C only; the -40 to +85 C part is the ENG | 16 x 10 mA, about 0.2 V or less across each output: negligible (VDS 0.2 V typ at 100 mA) | MAX7219 DS p.1 (ordering), p.2, p.11 (Table 12); TBD DS p.5 |
| Price, DigiKey.ca, read 2026-12-21 | MAX7219CNG+ $38.46 CAD at 1, $29.95 at 15; 3,629 in stock; 10-week lead time; Active. MAX7221CNG+ $35.30 CAD at 1; 175 in stock | TBD62083APG $4.41 CAD at 1, $3.07 at 20; 5,694 in stock; 20-week lead time; Active | DigiKey.ca product pages |
| Parts per node (lamp driver only) | 1 DIP-24, RSET, 10 uF, 0.1 uF, LOAD pull-up, V+ high-side switch, bleed resistor | 2 DIP-18, 16 lamp resistors, lamp-rail switch | MAX7219 DS p.10; turnout-wiring.html:155, :224 |

### Findings

**K-1 (SAFETY). The MAX7219 keeps showing the last aspect when the controller resets.** The pin list has no reset input (MAX7219 DS p.5). The digit registers "retain data as long as V+ typically exceeds 2V" (MAX7219 DS p.6), and the chip scans on its own oscillator. A Mega or Nano reset, watchdog restart, bootloader run or firmware upload therefore leaves the last aspect lit, a proceed included, for as long as the chip's 5 V is present. The chip blanks only at its own power-up (MAX7219 DS p.7) or on a firmware write (shutdown, or zero digit data), which needs working firmware. D-397 (2) requires lamps that are dark when the controller fails, with the driver gated by the keep-alive in hardware (decisions.md:194); D-329 requires the keep-alive to cut lamp outputs when the controller stops, "dark signal = stop" (decisions.md:310); D-320 requires every lamp dark at power-up, then red until a fresh aspect, and red again if aspects stop (decisions.md:319). The TBD62083APG meets this without firmware: the MCU pins float at reset (review/node-tc-bom-4-turnouts-2026-12-21.md:128, repo statement, ATmega2560 data not read today) and each input has a resistor to GND (TBD DS p.2), so the outputs are off (VIN(OFF) 0.6 V max, TBD DS p.4). With a MAX7219 the only hardware path to dark that the data sheet supports is a keep-alive switch on the chip's V+ (opening the RSET path to ISET may also stop segment current, since RSET open is the 8 mA quiescent test condition, MAX7219 DS p.2, but the output in that state is not stated; unverified). The V+ switch adds a second job to the switch that P5-10 already finds undersized (system-review.md:193). Verified from the data sheets (read 2026-12-21). Action: if a MAX7219 is used, its V+ (not only a lamp rail) goes through the keep-alive high-side switch, rated at least 330 mA plus the inrush into 10 uF, with a bleed resistor so V+ falls well below 2 V within the keep-alive period. DIN, CLK and LOAD are rated -0.3 to 6 V with respect to GND, not to V+ (MAX7219 DS p.2), so a powered MCU driving them while V+ is cut stays within the absolute maximum ratings; whether input current back-feeds V+ is not stated (unverified). Bench check: keep the controller in reset with V+ up, and confirm that the lamps stay lit (expected) and go dark when the keep-alive drops; then cut V+ with DIN, CLK and LOAD held high and confirm V+ stays below 2 V.

**K-2 (SAFETY). One corrupted write lights every lamp, and shutdown does not clear it.** "Display-test mode turns all LEDs on by overriding, but not altering, all controls and digit registers (including the shutdown register)" and the chip stays in that mode until the register is written back to normal (MAX7219 DS p.10). Display test is address 0xXF with D0 = 1 (MAX7219 DS p.10, Table 10). A random 16-bit word has address nibble F and D0 = 1 one time in 32 (computed). A word that hits one of the 4 scanned digit addresses (0xX1 to 0xX4, 4 of 16 nibbles) changes lamps directly, and so can a hit on the decode-mode register (0xX9), which maps digit data through the code B font (MAX7219 DS p.7-8). A hit on the scan-limit register (0xXB) that sets 3 digits or fewer leaves heads unscanned (dark) and overdrives the remaining digit drivers against Table 9 (MAX7219 DS p.10). With every lamp lit, each head shows red, yellow and green together. Under D-001 an aspect that includes green counts as a possible proceed. Firmware can clear it only by writing the display-test register to 0, and a hardware cut only by removing V+. The PCA9685 has an OE pin and register read-back (review/nano-node-lamps-i2c-can-2026-12-21.md:143, :147). The TBD62083APG has no registers. Verified from the data sheet (read 2026-12-21). Action: if a MAX7219 is used, every refresh rewrites all 13 used registers, display test = 0 first, and the keep-alive V+ cut of K-1 is required. Bench check: write display test = 1, then shutdown, and confirm that the lamps stay lit until display test = 0 or V+ is cut.

**K-3 (SAFETY). On the Mega's shared SPI bus the MAX7219 takes in reader and CAN traffic, cannot share MISO and cannot be read back.** Under D-408 and D-409 the Mega's SPI bus (D50 to D53) serves the MCP2515 and about 3 PN532 readers, and SCK, MOSI and MISO leave the node box on 6-core leads to each reader, with reach beyond about 0.5 m still to be bench checked; the reader distances on the oval are not settled (turnout-wiring.html:225, :234-235, :259; review/rfid-bom-test-oval-2026-12-21.md:32-35). The MAX7219 shifts DIN on every CLK rising edge "regardless of the state of LOAD" and latches the last 16 bits on any LOAD rising edge (MAX7219 DS p.6). Every reader and CAN transfer therefore passes through its shift register, and any LOAD edge from noise, or from a LOAD line left floating while the controller resets, latches whatever is there (see K-2). Its DOUT "is never high-impedance" (MAX7219 DS p.5), so it cannot go on the shared MISO. The chip has no register read-back, so firmware cannot confirm that a lamp write took effect. A short or fault on a reader's SCK or MOSI lead blocks lamp updates, and the lamps stay at the last aspect. D-409 (3) requires that a reader fault or a hung SPI read never changes lamp state (decisions.md:206), and D-320 requires red again when aspects stop; a reader fault that freezes a proceed defeats both. The MAX7221 clocks data only while CS is low (MAX7219 DS p.5), which removes the shift-through but not the other points. The bus load itself is small (inputs 1 uA, VIH 3.5 V, MAX7219 DS p.3), and SPI cannot be stalled by a slave (review/nano-node-lamps-i2c-can-2026-12-21.md:190, est.). The PN532 is LSB first and the MCP2515 MSB first (turnout-wiring.html:234); the MAX7219 is MSB first (MAX7219 DS p.6), so firmware sets the bit order per transfer. Verified from the data sheet and the repo (read 2026-12-21); the lamp effect of a reader-lead fault is an inference. Action: if a MAX7219 is used, give it its own three pins (bit-banged, not on the reader bus), a pull-up on LOAD so it stays high through reset (LOAD latches only on a rising edge, MAX7219 DS p.5), and DOUT unconnected or wired back to a spare input as a check of the serial path only.

**K-4 (MAJOR). One chip and a matrix serve all four heads, so one fault reaches every head.** In the matrix, each segment line feeds the same lamp position in every head, and each digit line feeds a whole head (MAX7219 DS p.1, p.5; topology inference). A failed segment driver, a short between two segment leads, or a chip fault can light or kill the same lamp in all four heads at once, for example all four greens. The data sheet does not describe failure states (unverified). With the TBD62083APG one channel drives one lamp, and a node's lamps are split across two chips (turnout-wiring.html:155). Inference, not verified. Action: none if KQ-1 (a) is chosen. Under (b), add a bench check with one segment lead shorted to its neighbour.

**K-5 (MAJOR). The MAX7219's state below 4.0 V and its digit RAM at power-up are not stated.** The operating range is 4.0 to 5.5 V (MAX7219 DS p.2) and the digit RAM keeps its data above about 2 V (p.6). Initial power-up resets the control registers and blanks the display (p.7); the data sheet says nothing about the digit registers at power-up, and nothing about behaviour or reset between 2 V and 4 V. Under D-001 the digit RAM counts as random at power-up, and a brown-out to between 2 V and 4 V counts as able to leave corrupt registers with no power-up reset. Verified that the data sheet is silent (read 2026-12-21); the behaviour itself is unverified. Power-up also sets scan limit to one digit, no decode and minimum intensity (MAX7219 DS p.7); with RSET sized for 40 mA and 4 digits, leaving shutdown while scan limit is still one digit exceeds the Table 9 limit of 10 mA for a 1-digit scan (MAX7219 DS p.10). Action: if a MAX7219 is used, the firmware writes display test = 0, scan limit = 4 digits (0xXB = 0x03), decode mode = 0, intensity and all eight digit registers before it writes shutdown = normal. The K-1 bleed takes V+ to near 0 V on every keep-alive drop. Bench check: power-up at several ramp rates, and a dip to 3 V and back.

**K-6 (MINOR). Multiplexing adds 40 mA lamp pulses at 1 to 2.6 kHz on lamp leads of about 1 m.** With 4 digits scanned, each lamp is pulsed at 1000 to 2600 Hz (1600 Hz typ, computed from MAX7219 DS p.2, p.9) at up to 40 mA peak. Flicker at that rate is not expected to be visible to a steady gaze; stroboscopic effects when the eye or a camera moves are possible (general knowledge, no source read; unverified). The 3 mm LEDs are not chosen (review/node-tc-bom-4-turnouts-2026-12-21.md:34), so their pulse current rating is unverified. The data sheet asks for the chip close to the display with short connections to limit EMI (MAX7219 DS p.10). The node lamp leads are about 1 m (review/node-tc-bom-4-turnouts-2026-12-21.md:132, assumption) and share the node with the DCC opto input, IR receivers and reader leads. The MAX7219 segment drivers are not slew-rate limited, and the MAX7221's are (10 to 50 mA/us, MAX7219 DS p.2). The TBD62083APG switches only on aspect changes. Unverified. Action: none if KQ-1 (a) is chosen.

**K-7 (MINOR). One brightness setting for all colours, and little headroom for white block lights.** The MAX7219 sets the same peak current for every lamp (one RSET) and one 16-step intensity for the chip (MAX7219 DS p.8-9), so red, yellow, green and white cannot be balanced except by LED choice. The segment current is specified at VOUT = V+ - 1 V and the digit driver drops up to 0.65 V (MAX7219 DS p.2). A white LED at about 3 V (not chosen, unverified) leaves about 0.85 V at 4.5 V supply (computed), under the 1 V test condition, so white block lights may run dimmer (current against output voltage, MAX7219 DS p.4 Fig. 2). Table 11 lists RSET for VLED up to 3.5 V; the supply voltage for the table is not stated (MAX7219 DS p.11). The TBD62083APG design sizes one resistor per lamp for each colour (review/node-tc-bom-4-turnouts-2026-12-21.md:35). The MAX7219 gains global dimming, which no decision asks for; D-408 accepted losing dimming (review/node-tc-bom-4-turnouts-2026-12-21.md:124). Verified for the data sheet figures; the LED figures are unverified.

**K-8 (MINOR). The MAX7219 costs about $148 CAD more for the 5 test-oval sets and about $356 CAD more for 11 turnouts.** Prices read on DigiKey.ca 2026-12-21:
- Test oval, 5 sets (4 nodes plus the spare, as the BOM): TBD62083APG 10 x $4.41 = $44.10 CAD (as on the order list, review/test-track-order-list-2026-12-21.md:17). MAX7219CNG+ 5 x $38.46 = $192.30 CAD, or MAX7221CNG+ 5 x $35.30 = $176.50 CAD. MAX7219 difference: $148.20 CAD more.
- The MAX7219 removes the 16 lamp resistors per node (constant-current segments; BOM line 16, $40.00 CAD for 5 kits, estimate, review/node-tc-bom-4-turnouts-2026-12-21.md:35) and adds RSET, two capacitors, a pull-up, a bleed resistor and a 24-pin socket (estimate about $2 CAD per node, unverified). Net $148.20 - $40.00 + 5 x $2.00 = about $118 CAD more (estimate).
- Full layout, 11 turnouts (D-396): TBD62083APG 22 x $3.07 (20-piece price) = $67.54 CAD; MAX7219CNG+ 11 x $38.46 = $423.06 CAD (below the 15-piece break). Difference $355.52 CAD (computed).
- Both need a keep-alive high-side switch, so that part is equal (P5-10).
- Lead time: MAX7219CNG+ 3,629 in stock, 10 weeks; MAX7221CNG+ 175 in stock; TBD62083APG 5,694 in stock, 20 weeks. Low-cost MAX7219 modules from marketplace sellers use chips of unknown origin and were not priced (unverified).

Verified (read 2026-12-21) for the DigiKey prices; the passives are estimates.

**K-9 (MINOR). TBD62083APG facts read today close part of the diagram's open point, and two checks remain.** TBD DS p.1-5, read 2026-12-21:
- 8 channels, 50 V and 500 mA per channel.
- Inputs on pins 1 to 8, GND on 9, COMMON on 10, outputs O8 to O1 on pins 11 to 18.
- VIN(ON) 2.5 V min, VIN(OFF) 0.6 V max, input current 0.1 mA max at 2.5 V.
- PD 1.47 W for the PG package, derated 11.8 mW/C above 25 C.
- The equivalent circuit shows a series input resistor followed by a resistor to GND, with no values given ("may be simplified").

This settles the TBD62083APG side of the open point at turnout-wiring.html:264. The ULN2803A comparison is only needed if a ULN2803A is substituted (the ULN2803A data sheet was not read). Two points stay unverified:
- The pull-down value, and whether it keeps the input below 0.6 V against a floating Mega pin's leakage. Bench check: lamps dark with the Mega kept in reset, during the bootloader and during an upload.
- Whether the Mega's bootloader drives D13 at reset (reported for the on-board LED, not read). Keep lamp inputs off D13, as the BOM already does for pull-up inputs (review/node-tc-bom-4-turnouts-2026-12-21.md:120).

Leave TBD62083APG COMMON unconnected or tie it to the lamp rail (clamp diodes, TBD DS p.2); with LED loads it has no function (inference).

### Nano node (D-395)

On the Nano the MAX7219 would replace the PCA9685, not a TBD62083APG. The Nano uses 18 of 18 pins (review/nano-node-lamps-i2c-can-2026-12-21.md:46). The PCA9685 uses I2C (A4, A5, shared with the MCP23017) and D7 for the OE request (:39, :48). A MAX7219 would take MOSI and SCK on D11 and D13 (shared with the MCP2515, :41) and use D7 as LOAD, so the swap is pin-neutral. On the Nano the readers are not on the node (review/rfid-13mhz-2026-12-20.md:10), so the shared bus is short and K-3's reader-lead point is smaller. On the Nano, SCK is D13, which drives the on-board LED and is reported to blink in the bootloader (not read; unverified), so the MAX7219 shifts in clocks during every reset; the LOAD pull-up of K-3 is required there too, since D7 floats at reset. K-1, K-2, K-4 and K-5 apply unchanged. The swap loses the PCA9685's register read-back and its OE pin, both of which the Nano fail-safe design relies on (review/nano-node-lamps-i2c-can-2026-12-21.md:143, :147; D-397 (2), decisions.md:194). The recommendation is the same for the Nano: keep the source-wired PCA9685 with the OE gated by the keep-alive.

### Decisions checked

- D-001 (decisions.md:23), D-320 (:319), D-329 (:310), D-397 (:194): basis of K-1, K-2 and K-5. The MAX7219 meets D-320's "dark at power-up" but not "dark on a controller failure" without a V+ cut.
- D-408 (:205, not final until this Phase 5 evaluation) and D-409 (:206): basis of K-3. The recommendation keeps D-408's lamp drivers.
- D-395 (:192), D-396 (:193), D-387 (:184): lamp count and one controller per turnout; unchanged by either driver.
- D-242 (:373): LED drivers on their own 5 V supply; both options are consistent with it if fed from the switched lamp rail.
- D-228 (:96), D-412 (:209): aspects still come as DCC signal packets from the CSB1's district bus; the driver choice does not change the command path.
- D-267, D-327, D-333, D-400, D-410, D-425, D-440, D-441, D-451, D-481 and the no-wireless condition of D-344: not affected; both drivers are wired, local to the node, and off the Pi.
- Q-044 (hut link): not affected by this item.
- D-489 (decisions.md:286) gives the TBD62083APG its `DRV-` tag; no change needed.

### Owner question

**KQ-1 (SAFETY). Which lamp driver do the turnout nodes use?** (K-1 to K-8)
- (a) Keep the current designs: TBD62083APG on plain pins with the lamp rail switched by the keep-alive on the Mega (D-408), and the source-wired PCA9685 with the keep-alive OE gate on the Nano (D-395, D-397).
- (b) MAX7221 (not MAX7219) on each node, with these conditions:
  - its own three pins, not shared with the readers or the MCP2515;
  - a pull-up on CS;
  - DOUT not on MISO;
  - V+ through the keep-alive high-side switch with a bleed resistor;
  - scan limit of 4 digits;
  - every refresh rewrites all used registers, display test = 0 first;
  - display test = 0, scan limit = 4 digits, decode mode = 0, intensity and all digit registers written before shutdown = normal;
  - common-cathode heads;
  - the bench checks below passed.
- (c) MAX7219 on the shared SPI bus as the item describes.

Ron advises (a). It meets D-397 in hardware without firmware, keeps lamps off the reader bus (D-409 (3)), and costs less. (b) can be made fail-safe, but its dark state then rests entirely on the keep-alive V+ cut, the same part P5-10 already finds wrong. (c) fails K-1 to K-3.

### Bench checks (add to the D-395 list, P5-35)

For (a), on a D-264 bench supply with no track power:
1. With the Mega kept in reset, during the bootloader and during an upload, every lamp is dark.
2. With the keep-alive dropped, the lamp rail is off and every lamp is dark.
3. Cold power-up: every lamp is dark at power-up, then red until a fresh aspect arrives (D-320).

For (b), in addition:
1. Controller kept in reset with V+ up: the lamps keep the last aspect (confirms K-1), then go dark when the keep-alive drops; with V+ cut and DIN, CLK and LOAD held high, V+ stays below 2 V.
2. V+ restored by the keep-alive: the lamps stay dark until written.
3. Display test = 1, then shutdown: the lamps stay lit until display test = 0 or V+ is cut (K-2).
4. Pulses injected on CS while another device is clocked: record any lamp change (K-3).
5. One segment lead shorted to its neighbour (K-4).
6. V+ dipped to 3 V and back (K-5).
7. Lamp brightness at 4.5 V for each colour (K-7).

### Unverified items

- Whether analog.com has a MAX7219 data sheet revision later than Rev 6 (8/21); the site did not answer on 2026-12-21.
- MAX7219 digit RAM contents at power-up; behaviour between 2 V and 4 V; failure states of a damaged chip; segment output with the RSET path open; back-feed of V+ through DIN, CLK or LOAD when V+ is cut.
- Whether the Nano bootloader toggles D13 (SCK) at reset.
- TBD62083APG input pull-down value; ULN2803A pinout (only needed if substituted).
- ATmega2560 pin state at reset (repo statement only); whether the Mega bootloader drives D13.
- LED part, forward voltage and pulse current rating (not chosen); signal head type, common anode or cathode (not chosen).
- Visible flicker or camera banding at 1 to 2.6 kHz; EMI from multiplexed lamp leads near the DCC opto, IR receivers and reader leads.
- Passive part prices in K-8 (estimates); marketplace MAX7219 modules and chip origin (not read).

### Check

Adversarial check, 2026-12-21, against the MAX7219/MAX7221 data sheet 19-4452 Rev 6 (text extract of the same mirror copy), the TBD62083A data sheet (2026-05-13, page 2 image), decisions.md at coordination HEAD (after D-509, commit 914fc81, which moved rows below line 286 by 3), main at 3aeddf1 and PR heads #160 a6d956c, #189 681375a, #193 f984900 (diffs re-searched: no MAX72, TBD6208, ULN2803, "signal lamp" or "lamp driver" hits). The reset, fail-dark and SPI-sharing claims hold: no reset input, data retained with V+ up, display test overrides shutdown, CLK shifts regardless of LOAD on the MAX7219, DOUT never high-impedance. Changed:
- Basis: the paper-only rule is D-487 (decisions.md:284), not D-215.
- Decision line refs updated: D-320 :319, D-329 :310, D-242 :373 (were :316, :307, :370).
- #147: head 39247e3, merge commit 7c529fb.
- Controller-reset row: the "about 2 V" retention is stated for the digit registers only ("typically"); control registers not stated.
- Dark-by-hardware row and K-1: "only by removing V+" narrowed to the data sheet's stated terms; opening the RSET path added as an unverified alternative. K-1 blanking also by a zero-data write. K-1 adds the DIN/CLK/LOAD rating (6 V to GND, not to V+) and an unverified V+ back-feed check, also added to bench check (b) 1.
- Dissipation row: the 1066 mW figure is headed 85 C but derated above 70 C (ambiguous); the MAX7219CNG+ is a 0 to +70 C part; junction rise 44 C added. "Worst-case VLED" changed to the data sheet's example 1.8 V.
- K-2: digit hits are 4 of 16 address nibbles (4 scanned digits), not 8; decode-mode and scan-limit hits added.
- K-3: "some leads beyond 0.5 m" was not in the sources; now "reach beyond about 0.5 m to be bench checked".
- K-5 and KQ-1 (b): power-up scans one digit; leaving shutdown before scan limit is set breaks the Table 9 10 mA limit, so all control registers are written first.
- K-7: Table 11 does not state a supply voltage.
- K-8: 22 x $3.07 = $67.54 CAD (was $67.64); difference $355.52 CAD (was $355.42); test-oval net about $118 CAD (was "about $110"); all 16 lamp resistors drop out, not "most".
- K-9: TBD62083A equivalent circuit is a series resistor then a resistor to GND.
- Nano: SCK on D13 toggles in the bootloader (unverified); LOAD pull-up required there too.
- Bench check (a) 3 reversed D-320: lamps are red until a fresh aspect, not red only after one.
- Not re-checked: DigiKey.ca prices and stock (read by the first worker 2026-12-21).

## Physical connections audit (Phase 5, D-527)

Moved here by Ron XVI at 07:25 UTC 2026-12-22 (00:25 Vancouver, UTC-7) from review/physical-audit-2026-12-22.md (a3055cc, workflow wf_e76c1b94-f44, 64 parts, 123 links, 60 findings of which 13 SAFETY, 41 unverified items); text unchanged below this note. The five diagrams stay in review/physical-audit/. D-527 (physical possibility first) applies to every later step of this review.

Re-base, 2026-12-22. The audit read decisions.md up to about D-530. Since then the owner recorded D-531 to D-545. Those that bear on it:

- PAQ-1 (track power stop latch) is card Q-181: deferred to the D-525 stakeholder report (D-533 list).
- PAQ-2 to PAQ-4 are card Q-183: deferred to the report, which must also evaluate a Nano against the turnout node requirements and its cost against the Mega, and one controller per turnout against one per pair, each with the D-527 check (D-539). D-408 stays the working assumption.
- PAQ-5 is card Q-182, answered (a): every machine has a passive safe state proven with power removed (D-540), read with D-535 (Glacier Station may run without the release links for bench testing only; fitted before full-layout commissioning, D-534) and D-511.
- PAQ-6 and PAQ-8 are card Q-184: deferred to the report. The KITT LINK screen and control enclosure positions also wait for the report, with two more locations each and their effects (D-543).
- PAQ-7 (Rev H J5 and J3) is card Q-180: open and urgent; the note to riley316 asking whether production has started waits for the owner's yes (review/pr160-j5-j3-urgent-note-draft-2026-12-22.md).
- Pi links: the Pi joins the office network by Wi-Fi as a client only, with no SSH and a firewall blocking every incoming connection (D-544); every KITT USB device gets a fixed name with an identity check before the first write, J5 and BOS-1 adapters are FTDI or CP2102N class, and every machine and BOS-1 link gets a written link spec (D-545). The wired keyboard (PQ-118) waits for the report (D-544).
- Track and layout: 22 in curve limit, Peco SL-E88 and SL-E89, soldered joints with expansion to evaluate; which board reads each BD20 and the frog relay rating wait for the report (D-541). Route: the loops connect and the oval may run over the desks on its straight (D-528, D-531); track over the kitchen island, lounge and pool table with restraint and a catch (D-532). No wall backing or receptacle changes in the fit-out for now (D-542). A wall door near the ceiling is acceptable once riley316 has reviewed it; headroom after joe-braun-FLOW's site measurements (D-536).
- Rev H: 10 boards approved (D-530); the audit's 'the order is placed' is not confirmed by riley316.
- Cirkitt: the PR stack plan (D-537); S58 (#242) under review (review/pr242-review-2026-12-22.md), which also found that the wire ampacity table's columns are chassis 'confined' and 'free air' ratings, not 60 and 75 degC, for 22 AWG and thinner.

Date 2026-12-22. Desk audit only: nothing was bought, built, wired or powered (D-215 as amended by D-451). Sources read: main at cea6630 (C:/Users/matt/Ron/KITT-cirkitt: hardware/parts, hardware/wiring/inventory.toml, hardware/wiring/kitt-system.toml, hardware/bom/parts.csv, docs, kitt, firmware); the coordination branch (decisions.md, questions.md, system-review.md Phase 5 steps 1 and 2 and item K, and the review files named in the source keys below); open PRs by diff only (#160 head a6d956c, #189 head 681375a, #193, #122 head 1c1482b); and maker datasheets, schematics and product pages named per row. Method: eight area reviews (Pi and USB, the two EX-CSB1 boards, the turnout Mega node, Rev H and BOS-1, power and protection, delivery machines, open options, cabling and distances), each followed by an adversarial check that re-read the sources. Where the check corrected or refuted a claim, the corrected value is used here. Three whole-system sums (pins, USB and isolation, power) and a completeness critic followed. The test is D-527: a link or power path counts only if the hardware as designed can make it, considered with the whole system. Anything marked UNVERIFIED was not read from the maker or measured; the check it needs is in "Unverified items". Most measurements need power, which waits for the D-451 conditions and a yes for each power-on.

Diagrams (D-525: labelled boxes and lines, connector and voltage on each line): review/physical-audit/power-tree.svg, data-links.svg, isolation-domains.svg, mega-node-pinmap.svg, csb1-pins.svg.

Source keys used in the tables:

- Repo: main = C:/Users/matt/Ron/KITT-cirkitt at cea6630. DEC = decisions.md, QS = questions.md, SR = system-review.md (coordination branch). TW = review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html. BOM = review/node-tc-bom-4-turnouts-2026-12-21.md. OL = review/test-track-order-list-2026-12-21.md. RFID = review/rfid-bom-test-oval-2026-12-21.md. NN = review/nano-node-lamps-i2c-can-2026-12-21.md. CG = review/can-pi-gateway-2026-12-21.md. DF = review/dcc-feed-to-nodes-2026-12-21.md. DBOD = review/delivery-basis-of-design-2026-12-22.md. FS = review/full-size-layout-study-2026-12-22.md. RC = review/route-c-check-2026-12-22.md. RH = review/pr160-revH-2026-12-20.md. IK = review/phase5-item-k-max7219-2026-12-22.md. I159 = review/issue159-usb-hub-2026-12-20.md. PR160 = PR #160 a6d956c, path hardware/beer_elevator/control_board/revH/. PR189 = PR #189 681375a. POWER = branch feature/control-enclosure e4b7fd5 hardware/3d/control-enclosure/POWER.md.
- Makers: KC = github.com/DCC-EX/EX-CSB1 commit 1551b3c (EX-CSB1.kicad_pcb, EX-CSB1.kicad_sch, power.kicad_sch). MS = github.com/DCC-EX/EX-MotorShield8874 commit a53d031. CS = DCC-EX CommandStation-EX v5.6.6-Prod (MotorDrivers.h, MotorDriver.cpp, TrackManager.cpp, Sniffer.cpp, EXRAIL2.cpp). ESP32 = Espressif ESP32-WROOM-32E/32UE datasheet v2.1. S3 = Espressif ESP32-S3 Series datasheet v2.2. ADA = adafruit.com/product/2107 and github.com/adafruit/Adafruit-USB-Isolator-PCB 'Adafruit USB Isolator.sch'. ADU = ADuM3160 datasheet Rev. A (mikrokontroler.pl copy). RPI = raspberrypi.com documentation (power, fan), product brief RP-008348-DS-10, 27 W supply and M.2 HAT+ product pages. SHC = deshide.com/product-details_SH-C30G.html. LCSC = lcsc.com product pages C381116 (barrel jack), C106235 (R115), C2480 (SS14), C469397 (AO4407C). TLP = Toshiba TLP2361 Rev 5.0 (docs.rs-online.com/2b40/A700000008414368.pdf). DRV = TI DRV8874 SLVSF66A. ISO1042 = TI SLLSF09F. ISO7742 = TI ISO7742 datasheet. R1SX = recom-power.com/pdf/Econoline/R1SX.pdf. MCP = Microchip MCP2515 DS20001801J. AVR = Microchip ATmega2560 DS40002211A. KS2 = docs.keyestudio.com KS0002. KS6 = wiki.keyestudio.com Ks0006_MEGA_Sensor_Shield_V1. TSSP = Vishay doc 82458. N7K = onsemi nds7002a-d (2N7000). G2R = Omron G2R (farnell 1648376). OKI = Murata OKI-78SR-W36 (farnell 1790439). GST = MEAN WELL GST40A-SPEC 2026-04-03. LMR = TI LMR51430. BTT = BigTreeTech TMC2209 V1.3 wiki and manual. WZ = Waveshare ESP32-S3-Zero schematic, wiki and dimension drawing. PN3 = Elechouse PN532 user guide Version 3. PN1 = Elechouse PN532 guide Rev A 2012. WE = Wurth 615008144221 datasheet. S971 = NMRA S-9.7.1.1 (2024-07-22). TN971 = NMRA TN-9.7.1.1 draft (2024-07-22). M485 = Maxim MAX485 19-0122 Rev 9 (RS copy). JST = jst-mfg.com XH series page. A2167 = adafruit.com/product/2167. TBD = Toshiba TBD62083APG product page.

### Summary

What is physically possible as drawn. The Pi reaches the command station, the CAN gateway, the hut 0 Mega and BOS-1 only through USB, each through its own isolator board, and every device behind an isolator is a full-speed USB device that the isolator can pass. The turnout CAN chain on Cat5e works on the test oval (about 5 to 7 m) and on the combined full-size route (about 60 to 65 m installed for about 20 nodes, inside the 180 m the NMRA note allows). The turnout Mega has enough pins for every function, including the proposals, with no pin assigned twice. The Rev H J5 link through its on-board isolator chip matches the maker's pinout. The BOS-1 perfboard serial link behind its isolator works. The wall lift still fits its 1500 mm rail at the 2.30 m rail height. The district bus wire passes the quarter test margin on wire alone at the configured 5 A trip.

What is not possible as drawn. The turnout servo has no power supply part, and the keep-alive switch on the order list (2N7000, 200 mA) cannot switch the servo (about 1 A) or the lamp rail. The Glacier Station unloader needs 8 sensor inputs on a board that has 5, and its I2C sensor cannot connect to that board at all. The elevator's bottom limit switch cannot also drive the D-506 loading cut-out relay. BOS-1 board v1 cannot be fitted (its controller sockets are mirrored) and cannot run behind its isolator. On the full layout, readers in blocks with no turnout are metres from any turnout Mega. Route c on the command station's spare UART is impossible once the EX-MotorShield8874 is fitted. A Pi on a 3 A supply, a bus-powered hub, and any USB cable from a Rev H controller's own USB-C port to the Pi or hub are not possible. The command-station district detectors have no 5 V supply.

What is unsafe as drawn and needs a change before power. A stop that cuts the command station's DC input does not latch: the board's logic runs on from the Pi's USB through the isolator, the motor driver resumes by itself, the firmware retries, and the booster re-powers on RailSync. The booster can draw about 10 A through a barrel jack rated 5 A. Cutting motor power at a Rev H board removes holding torque on the lifts and does not open the unloader plates (D-511). The elevator firmware moves the cart at every power-up. A Rev H J5 serial lead also fits the board's motor connector J3, which would put motor output onto the Pi side; the 10-board order (D-530) is already placed, so this is reported now. Break-beam sensors read "clear" on a broken wire.

What needs a change but is otherwise sound. A self-powered USB hub with at least 7 ports and the 27 W Pi supply; a USB lead with VBUS open between the command-station isolator and the CSB1; current limits set in both CSB1 builds; a larger 12 V node supply and fuses; per-node servo and reader regulators; a series resistor at the booster's RailSync input; a terminal block at each CSB1 track output; HSU wiring for the turnout readers; a preload on each node's isolated CAN supply; an e-stop relay design with one isolated contact per board; a station hub or a station bus for the full-size machine links.

What is still unverified. The isolation ratings of the isolator board's two chips (the records name the wrong chip), the CAN gateway's USB current, the TMC2209 behaviour when motor power is cut, the PN532 clone boards, the Pi's total 5 A sum with the reused SSD, and every current that has to be measured. Four links on the Map of links were not checked by any area: DCC to decoders, the hut 0 I2C bus, the Grove 125 kHz reader, and the camera stream.

### Parts

Rows are numbered P-1 onward. A part appears once, in the area where it is mainly used.

#### Pi, USB and isolation

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-1 Raspberry Pi 5 16 GB (pi_2, D-401) | USB-C 5 V 5 A with PD; at least 3 A to boot; low-voltage warning below 4.63 V | 4 USB-A host (2 USB 3.0, 2 USB 2.0, on two RP1 controllers); USB-A and FAN share 1.6 A with a 5 A supply, 600 mA otherwise; Gigabit Ethernet; Wi-Fi 802.11ac and Bluetooth 5.0; 2 micro-HDMI; 40-pin J8 (unused, D-267); FAN and debug UART on JST-SH | USB 2.0 on all ports; GPIO 3.3 V, not 5 V tolerant | Which socket is on which controller is UNVERIFIED. Over-current behaviour above 1.6 A is not published. Bare board about 800 mA typical | RPI brief p.2 and documentation; main hardware/parts/raspberry-pi-5.toml:17-22, :151 |
| P-2 Raspberry Pi 27 W USB-C supply (D-401) or the old CanaKit unit | 100 to 240 V AC; US Type A plug | Output only: USB-C on a fixed 1.2 m 17 AWG lead, 5.1 V 5.0 A, PD 9 V 3 A, 12 V 2.25 A, 15 V 1.8 A | n/a | The 5 A profile is what gives the USB ports 1.6 A. No certification mark named. Old CanaKit unit: model not recorded | RPI 27 W page; main hardware/wiring/inventory.toml:236-250 |
| P-3 M.2 HAT+ with reused NVMe SSD; Active Cooler (D-401) | HAT supplies 'up to 3A to connected M.2 devices'; Active Cooler on FAN (same 1.6 A limit) | PCIe 16-pin FFC; 16 mm stacking header | n/a | Whether the HAT takes power from the header 5V pins, the SSD draw and the cooler draw are UNVERIFIED | RPI M.2 HAT+ page; DEC D-401 |
| P-4 Adafruit 2107 USB isolator, 4 boards (D-327 x2, D-400 (3), D-503/D-520) | Upstream VBUS from the Pi or hub; isolated 5 V from an ADuM5000 isoPower converter, 100 mA, of which about 3 mA goes to the board LED (1 k) | Upstream USB (mini-B on the 2014 schematic, Micro-B from 2018, SMT since 2023: most likely Micro-B, UNVERIFIED); downstream USB-A; data isolator ADuM4160; SW1 sets low or full speed for both sides | USB low or full speed only, one speed set by SW1 | The records (SR:41, :157) name ADuM3160 at 2,500 V rms; the maker's schematic shows ADuM4160 plus ADuM5000, whose ratings were not read. ADuM5000 draw from the Pi up to about 290 mA at full isolated load (search summary, UNVERIFIED). PIN tied to VDD2, so a downstream unplug may not look like a disconnect | ADA (U1 ADuM4160, U2 ADuM5000, SW1, D1, R5, note 'Limited to 100mA supply'); ADU Table 10; SR:41, :157 |
| P-5 USB hub: owned Genesys 05e3:0610, or a new self-powered hub H1 (and H2 at full size) | Genesys: supply unknown, bMaxPower 100 mA | 1 upstream, 4 downstream (Genesys) | USB 2.0 high speed | Four ports cannot take the devices planned (7 or more). Back-feed of VBUS into the Pi not checked | main hardware/parts/usb-hub-genesys-0610.toml:5, :11, :12; I159:13-16; SR:167 |
| P-6 DSD TECH SH-C30G USB-to-CAN gateway (D-400) | USB only; own isolated DC-DC; current not published | USB Type B; 4-pin 5.0 mm terminal (maker page gives 'CAN_L, CAN_H, isolated GND, isolated +5V' and also 'CAN_H,CAN_L,GND'); built-in 120 ohm terminator (switching method not stated); STM32F072C8T6, candleLight gs_usb; 1 m cable supplied | USB full speed; CAN differential on the isolated side | Isolated +5V output must stay unconnected (it draws from the isolator's 100 mA). No isolation rating published | SHC; CG:30-35, :43-47, :128-131 |
| P-7 USB-to-serial adapters: 4 for Rev H J5 (6 with Rev H hatch boards), 1 for BOS-1 (model not chosen) | USB VBUS | USB full speed; TTL TX, RX, GND, VCC pin | J5: adapter VCC must equal its logic level (ISO7742 VIH 0.7 x VCC2); BOS-1: 3.3 V | Wired two opposite ways: J5 needs VCC connected, BOS-1 forbids it. Serial number support for fixed device names (PQ-101) UNVERIFIED | PR160 pcb/board.py J5 block; PR189 firmware/bos1/BOS1_PROTOCOL.md:3, :11; SR:530, :550 |
| P-8 Keyboard and mouse (PQ-118 open; old Logitech Unifying receiver 98 mA) | USB bus power | USB HID | Low or full speed | Must not go behind an isolator set to full speed | main hardware/parts/logitech-unifying-receiver.toml:5, :15; SR:537 |
| P-9 Display or KITT LINK TV | Own mains cord (type unknown, H6) | HDMI from Pi micro-HDMI | n/a | A 3-prong cord earths the Pi 0 V through the HDMI shield | SR:26-27, :165-166; main hardware/parts/raspberry-pi-5.toml:52, :62 |

#### Command station and booster (EX-CSB1)

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-10 EX-CSB1 command station (csb1_2; B2 MAIN and PROG, D-440) | J201 barrel jack XKB DC-005-5A-2.0: 5 A, 24 V max, 2.0 mm pin (mates a 5.5 x 2.1 mm plug); DCC-EX gives 10 to 25 V or 12 to 25 V; Q201 AO4407C reverse protection to VM; TPS54302 makes +5V (about 5.08 V, computed); +5V via D203 and USB VBUS via D204 (both SS14) feed the AMS1117-3.3 for the ESP32 and CH340C | J114 USB-C (CH340C 1a86:7523, 115200; DTR/RTS reset the ESP32); J101 track A, J103 track B (Phoenix MC 1,5/2-G-3,5, 3.5 mm, 16 to 28 AWG, 5000 mA firmware trip each, DRV8874 hardware trip 6 A min); J110 RailSync in (unused here); I2C on IO21/IO22 at J105 Qwiic, J106, J111, J107 pins 1-2; Uno-shaped headers J107, J108, J112, J113 (see csb1-pins.svg) | 3.3 V everywhere on the logic side; ESP32 VIH max VDD + 0.3 V, VOH min 0.8 x VDD | Ships in Wi-Fi AP mode; KITT config turns Wi-Fi off only once copied as config.h. MAX_CURRENT is commented out. J204 (VM to a shield) is DNP. Repo v_max 25 V disagrees with the jack's 24 V | KC pad nets and power.kicad_sch; LCSC C381116, C2480, C469397; CS MotorDrivers.h:109-111; main hardware/parts/ex-csb1.toml:19-31; main kitt/ex-csb1/myConfig.h:20-28 |
| P-11 EX-CSB1 booster (second board; A1 and A2, D-440) | As P-10; both outputs draw through one 5 A jack | J110 RailSync: pin 2 Booster-D via R115 1 k 0402 (62.5 mW) to TLP2361 anode, pin 1 Booster-C to cathode, D106 SS14 antiparallel; TLP2361 output to IO32 (BOOSTER_INPUT); J114 for flashing only | Opto-isolated input, 3750 Vrms; ESP32 side 3.3 V | In BOOST mode IO32 is routed in hardware to the output signal pin; RailSync lost after 100 ms switches BOOST tracks off unless a handler is defined. No KITT booster config exists | KC (J110, R115, D106, U104); TLP p.1-4; LCSC C106235; CS TrackManager.cpp:84, :229-236, Sniffer.cpp, EXRAIL2.cpp:1572-1587 |
| P-12 DCC-EX EX-MotorShield8874 (option for PQ-111 (a); ownership not recorded) | Own J201 2.1 mm barrel, 9 to 30 V (10 to 24 V advised), through its own Q201 to VM; CSB1 cannot feed VM (J204 and J203 DNP, CSB1 VIN pin connects to nothing) | Stacks on J107, J108, J112, J113; tracks C (IO26, 5, 13, 36, 18) and D (IO16, 4, 12, 39, 17) per CS EXCSB1_WITH_EX8874; outputs J101 (C), J103 (D) 3.5 mm | IOREF = 3.3 V on a CSB1 | Uses every free CSB1 header GPIO. Sense factor 1.24 (MS README) disagrees with 1.52 (CS). Covers the CSB1's J110, J111 and J201 positions | MS README and motor-shield.kicad_pcb (J201, J203, Q201, JP202, JP203); CS MotorDrivers.h:114-118; KC J108, J204 |
| P-13 CSB1 DC supplies, two (not chosen) | 120 V AC | None | n/a | 14 to 16 V advised (P5-19), floating (D-327), 24 V max at the jack, rating above the summed trips. Repo records only '12 V DC, amps ?' | SR:224 (P5-19); main hardware/wiring/kitt-system.toml:53-61; LCSC C381116 |
| P-14 CSB1-side district detectors (6N137 per district B2, A1, A2; proposed MCP23017 expander) | 6N137 VCC 4.5 to 5.5 V; no 5 V source on the CSB1 except J108 pin 5 (buck output, live only on barrel power) | 6N137 open-collector out; Qwiic I2C 3.3 V | Output may be pulled up to 3.3 V (VO max 7 V) | Not designed, not on any BOM (P5-32); polled I2C cannot count edges (P5-108) | main hardware/parts/optocoupler-6n137.toml:21, :74; KC J105, J108; SR:267, :648-650 |

#### Turnout node (Mega 2560, D-408 working assumption)

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-15 Keyestudio KS0002 Mega 2560, one per turnout (4 on the oval, 12 on D-528) | Design: regulated 5 V into a 5V pin from the node buck. Jack and VIN 7 to 12 V per Keyestudio; USB-B with 500 mA polyfuse. Reference-board T1 joins USB VBUS to +5V when VIN is absent | 54 digital, 16 analog; 4 UARTs (Serial0 to the 16U2); SPI D50 to D53; I2C D20/D21; interrupts D2, D3, D18 to D21; 20 mA per pin | 5 V; VIH 0.6 VCC (3.0 V at 5 V), VIL 0.3 VCC; pull-ups 20 to 50 kohm | KS0002 regulator, switch-over circuit and USB chip as delivered UNVERIFIED. Full pin map in mega-node-pinmap.svg | KS2; AVR p.355; main hardware/parts/arduino-mega-2560.toml:12, :19-28 |
| P-16 Keyestudio KS0006 Mega sensor shield | Blue screw terminal; jumper on ties it to the shield 5 V; jumper off: digital-side V pins take the terminal voltage, analog-side V pins stay 5 V; no limits published | G-V-S 3-pin headers for every pin; no I2C header named | Pass-through | Which headers bring out D14 to D19, D50 to D53 and the Mega power pins is shown only in an image: UNVERIFIED | KS6; TW:138, :146 |
| P-17 Microchip MCP2515-I/P with ABL-8.000MHZ-B2 crystal and 22 pF caps | VDD 2.7 to 5.5 V, 10 mA max | PDIP-18: 1 TXCAN, 2 RXCAN, 12 INT, 13 SCK, 14 SI, 15 SO, 16 CS, 17 RESET, 18 VDD, 9 VSS; SPI to 10 MHz; SO high impedance while CS is high | VIH 0.7 VDD (SCK, CS, SI); RESET VIH 0.85 VDD | RESET needs an RC (Figure 9-1, 1 to 10 k plus capacitor), on no list. 22 pF on an 18 pF crystal runs slightly fast | MCP p.1, DC table, section 9; BOM:50 |
| P-18 TI ISO1042BDWR isolated CAN transceiver | VCC1 1.71 to 5.5 V (node 5 V); VCC2 4.5 to 5.5 V, 6 V abs max; ICC2 2.8 typ, 4.1 max mA recessive, up to 73.4 mA dominant | DW-16: 3 TXD, 5 RXD, 13 CANH, 12 CANL, 11 and 16 VCC2, 9, 10, 15 GND2 | Side 1 at VCC1 | 5000 Vrms 1 min, 1060 Vrms working (basic). SOIC needs an adapter on perfboard | ISO1042 p.5, p.9 |
| P-19 RECOM R1SX-0505 isolated DC-DC, 5 V to 5 V, 200 mA | 5 V +/-10 % in; quiescent 40 mA (max column) | None | n/a | Unregulated; output specified only from 10 % load (envelope +15 % at 10 %); the ISO1042 idles at about 2 % load, so VCC2 can reach about 5.75 V. Isolation 1 kVDC 1 s, 500 VAC 1 min: this sets the CAN barrier | R1SX p.1-3; ISO1042 p.5 |
| P-20 Wurth 615008144221 RJ45, 2 per node | None | 8P8C; drawn use 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND, 4, 5, 7, 8 open | CAN differential | 1.27 mm staggered land pattern: does not fit 2.54 mm perfboard | WE; TW:209 |
| P-21 PN532 NFC module 'V3' (red generic), about 3 per box, 12 plus 1 spare on the oval | VCC 3.3 to 5 V; 120 mA max (Elechouse V4 guide); about 150 mA (repo estimate) | Switch: HSU (factory default on V3), I2C (address 0x24, fixed), SPI; SPI header SCK, MISO, MOSI, SS, VCC, GND | V3 guide: SPI 3.3 V TTL with 100 ohm in series, 'could be connected directly to 5V' Arduino; I2C and UART level-shifted 5 V TTL | Whether the clone matches the Elechouse V3 (resistors, shifter, switch) is UNVERIFIED | PN3 p.2-5; PN1; RFID:19, :22, :28 |
| P-22 Vishay TSSP4038 38 kHz receiver, 3 per node | VS 2.0 to 5.5 V, 6.0 V abs max | Pin 1 OUT (33 k internal pull-up, 5.5 V max), 2 GND, 3 VS | Output swings to VS | Not G-V-S order: the lead wire map must be stated. On a 6 V rail VS reaches its abs max | TSSP; TW:221-222 |
| P-23 Vishay TSAL6200 emitter, 3 per node, each through a 2N7000 | IF 100 mA DC max; about 20 mA planned | 2-wire | 2N7000 gate from 5 V | Per-beam gating needed (P5-113; PR #193 600 us bursts) | PR #193 docs/turnout-clearance-sensors.md; N7K |
| P-24 6N137 DCC tap (1 k 1 W, 1N4148, 0.1 uF) | VCC 4.5 to 5.5 V; LED IF about 10.6 mA at 12 V, 13.3 mA at 15 V | DIP-8: 2 anode, 3 cathode, 6 VO (open collector), 7 VE, 8 VCC, 5 GND | VO needs a 330 ohm to 4 kohm pull-up (Vishay); none drawn | 5000 to 5300 Vrms. Not on any order list or BOM | main hardware/parts/optocoupler-6n137.toml:14, :21, :77; TW:147, :227 |
| P-25 NCE BD20 current-sense detector | Terminal 4 V+ 5 to 12 V for LED and relay outputs only | 4-way screw: 1 GND, 2 LOGIC (open collector, 10 mA at 12 V, specified with 10 k to 5 V and 0.47 uF), 3 RELAY, 4 V+; sense hole, 1 to 4 turns on a 5 A booster | Active-low open collector | Hole size not published. Transformer isolation not rated | main hardware/parts/nce-bd20.toml:12-15, :38-67 |
| P-26 SG90-class servo | 5 V switched rail; stall about 1 A (estimate) | JR 3-pin: signal, V+, GND | 5 V pulse | No servo regulator on any list | TW:216, :246, :257 |
| P-27 Omron G2R-1-E DC5 frog relays, 2 per node | Coil 5 V, 106 mA, 47 ohm; must operate 3.5 V | Coil 2 pins; SPDT contacts, 16 A at 30 VDC resistive | n/a | 5,000 VAC coil to contact. BOM line 8 still lists G2R-2 DC5 (5 A): too low for a 6 to 10 A short | G2R; BOM:27; OL:15 |
| P-28 Toshiba TBD62083APG sink driver, 2 per node, 16 lamps | No logic supply pin; 50 V, 500 mA per output | DIP-18 inputs 1 to 8, 9 GND, 10 COMMON, 11 to 18 outputs (search summary, UNVERIFIED) | Input on 2.5 V min, about 0.1 mA | Open inputs held off by internal pull-down (Toshiba note via search, UNVERIFIED) | TBD; jlcpcb C114143 |
| P-29 Keep-alive timer and switches | Timer supply not stated (P5-25) | D7 pulse in; three switched rails out | 5 V | Ordered switch is 2N7000 (200 mA continuous; N-channel): cannot switch 1 A servo stall or the 5 V lamp rail on the high side | N7K; OL:16, :59; SR:193, :249, :743 |
| P-30 Murata OKI-78SR-5/1.5-W36-C logic buck, one per node | 7 to 36 V in; 1.5 A out (1.2 A derated in the BOM); no reverse-polarity protection; Murata recommends a 2 A fast-blow input fuse | None | 5 V | Output 'not intended to sink appreciable reverse current' (matters during USB flashing) | OKI notes 7 to 9; BOM:25 |
| P-31 Servo buck and reader buck per node (not chosen) | 12 V | None | 5 V | Reader supply exists in two designs (per-node buck in TW; one central 2 A regulator in RFID and OL) | TW:136, :224, :249; RFID:22; OL:54 |

#### Rev H and BOS-1 boards

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-32 Rev H control board (riley316, PR #160; 10 ordered, D-530) | J1 Phoenix MKDS 1,5/2-5.08 screw terminal, 24 V; F1 0452003 3 A slow-blow; D1 SS54 series; VIN has only 2 x 4.7 uF plus 100 nF; J2 (JST-XH 2) switches VIN to VM; C1 470 uF on VM | J5 XH-4 1 VISO, 2 GND_ISO, 3 ISO_TXO, 4 ISO_RXI (ISO7742); J6 STOP (3V3 via 330 R, 4.7 k pull-down, to GP44); J3 motor XH-4 B1 B2 A1 A2 (same part as J5); inputs IN1 to IN6 (IN5 disconnected as made); J7 fan; J8, J9 WS2812; Zero USB-C bench only | 3.3 V inputs, no clamp; WS2812 data 5 V via 74AHCT125 | All 18 controller socket positions used; no I2C, SPI, CAN or RS-485 header. Only J24 (IN4) has a sensor power pin, and its jumper JP2 is open as made | PR160 pcb/board.py:64-285, README.md:11-41, BOM_RevH_full.csv:2-26; RH:9-21 |
| P-33 Waveshare ESP32-S3-Zero (Rev H and BOS-1 controller) | 5V pin = USB-C VBUS, no diode; 3.7 to 6 V; ME6217C33 LDO 800 mA | 18-pin header (IO43 via 499 R, IO44, IO13 to IO1, 3V3, GND, VBUS); USB-C native USB | 3.3 V, not 5 V tolerant (VIH max VDD + 0.3 V) | Rows 15.24 mm apart, matching Rev H. GP43 is UART0 TX: boot text at every reset | WZ; S3 Table 5-4 |
| P-34 TI ISO7742DWR digital isolator (Rev H U4) | VCC1 3V3; VCC2 from the adapter on J5.1; 2.25 to 5.5 V each side; about 0.85 mA per channel | INA GP1 to OUTA J5.3; INC J5.4 to OUTC GP2; INB, IND tied low | VIH 0.7 x VCCI | 5000 Vrms (DW), VIOWM 1500 Vrms; output defaults high on input loss | ISO7742 Table 4-1, 5.1, 5.3, insulation table |
| P-35 BTT TMC2209 V1.3 StepStick (Rev H U2) | VM 12 to 28 V (BTT); VIO 3.3 V | STEP GP6, DIR GP5, EN GP4 (pull-up off at boot), PDN_UART from GP43 via 1 k; MS1 = MS2 = VIO (1/16) | 3.3 V | 2 A peak; cooling needed above 1.2 A. The PR #189 firmware never writes the UART, so current is set by the Vref trimmer. Register behaviour on VM loss UNVERIFIED | BTT wiki and manual p.4, p.8; PR160 pcb/board.py:147-173 |
| P-36 TI LMR51430 5 V buck (Rev H U1) | VIN 4.5 to 36 V, 38 V abs max | None | 5 V, 3 A | Shared by LEDs, Zero (via D2), fan, 74AHCT125. Firmware main.py:85 says 3.2 A: TI says 3 A | LMR 7.1, 7.3, Table 9-1; PR189 firmware/beer_elevator/main.py:62-89 |
| P-37 Rev H 24 V supplies, one per board (not chosen) | 120 V AC | None | n/a | Floating (D-327); rating from motor current, which is not chosen | PR160 README.md:30; DEC D-426, D-427 |
| P-38 NEMA 17 motors on hand (elevator, fridge barrel, unloader, wall lift, hatches) | From J3 | 4 wires | n/a | Model, rated current, coil pairing unknown | #173, #172 (issue comments) |
| P-39 Adafruit 2167 IR break-beam (3 mm), 2 pairs unloader, 2 pairs gondola towers | 3.3 to 5.5 V; emitter 10 mA at 3.3 V, 20 mA at 5 V | Receiver open collector, 100 mA sink | LOW = beam broken | A cut signal wire or a dead receiver reads HIGH, the same as clear | A2167 |
| P-40 Lever microswitches (KW11 class): 6 unloader, 2 wall lift, 2 fridge | None (dry contact) | One contact to a Rev H input | 3.3 V via 10 k | Allocation of the 6 unloader switches not stated | #173 comment 7931187866 |
| P-41 BOS-1 order station: perfboard (in use) and board v1 (designed, not ordered) | Perfboard: 5 V outlet supply, 1 A or more, to PN532, ring via D1, Zero 5V via D2. v1: Zero USB-C from the Pi (JP1 USB, about 0.5 A est.) or J6 charger with the Zero still on VBUS (JP1 EXT); F1 0.75 A PTC | Perfboard: UART1 GP7 TX, GP8 RX, 9600 8N1 to a 3.3 V adapter, adapter power pins not connected; PN532 SPI GP1, GP2, GP4, GP5; ring GP6 | 3.3 V | v1 controller sockets J1 and J2 are mirrored against Waveshare's top view: the Zero's VBUS lands on the GP43 net | PR189 hardware/bos1/README.md:8-46, pcb_v1/README.md:13-36, pcb_v1/bos1_station_v1.kicad_pcb J1, J2, firmware/bos1/BOS1_PROTOCOL.md:3-13; WZ |
| P-42 BOS-1 24-LED WS2812 ring | Station 5 V via D1 (about 4.2 V); firmware cap 300 mA | DIN from GP6 via 220 ohm (wiring sheet) or 330 ohm (main.py:8) | 3.3 V data | Works on the bench | PR189 firmware/bos1/main.py:8, :28-35; perfboard wiring sheet |

#### Delivery machines

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-43 Beer elevator (Rev H board 1) | Own 24 V on J1 | J5 to Pi; IN1 bottom limit (NC), IN2 beer on cart, IN3 top limit (NC), IN4 beer on train, IN6 reset; LED1 GP7 (202 LEDs); LED2 GP3 free (FLOW panel proposed, about 1.1 A est.); STOP GP44 | 3.3 V; WS2812 5 V | GT2 20 T belt, holds only with the driver enabled; homes downward at every power-up | PR189 firmware/beer_elevator/main.py:36-49, :57, :93-94, :128, :662-670; #173 comment 7937913418 |
| P-44 Fridge (#172): whole small compressor fridge on the can box, barrel on a NEMA 17 (Rev H board 2) | 120 V AC fridge via a relay box (not chosen); board on 24 V | HOME, LOAD, door, can waiting, 10 k NTC on IN4 or IN6 (ADC1); relay trigger from LED1 or LED2; fan on J7 | 3.3 V; trigger 5 V via 330 ohm | Fridge model, refrigerant and wall tubing unknown. What the relay box switches under the whole-fridge plan is not stated | #172; #173 comment 7936992884 item 8; #153 comment 7900534264; DEC D-377, D-437 |
| P-45 Glacier Station unloader (Rev H board 3) | Own 24 V | 6 lever switches, 2 break-beam pairs (8 inputs); earlier sheet also one I2C sensor | 3.3 V | Plates close at up to 48 N; on power loss about 3.3 N stays on a hand, opened by hand at about 3.7 N (riley316 model estimates); no spring to open | #173 comments 7898522714, 7931187866, 7937913418; QS Q-177 |
| P-46 Wall (gondola) lift: C-beam 1500 mm, T8 8 mm lead screw (Rev H board 4) | Own 24 V | Top and bottom switches; break-beams top and pickup; tower lights on J8/J9 | 3.3 V | Lead screw not self-locking; power-off hold untested | #173 body risk 5; #159 comments |
| P-47 Wellness room hatches, two on D-528 | One NEMA 17 each; board not chosen | OPEN, CLOSED, opening beam | n/a | Slab lifts 95 mm, needs 220 mm above the rail | #173 comment 7936992884 item 5; #190; DEC D-502 |
| P-48 D-506 loading cut-out relay | Coil supply not designed | Contacts in the loading siding feeder | n/a | Contacts must be rated above the district short (6 to 10 A) | DEC D-506 |
| P-49 Station e-stops ES1 to ES7 and the master (D-509, D-518) | No loop supply designed | Per Rev H: one NC contact in J2 (motor current) and one isolated contact in J6 (3.3 V, about 0.66 mA) | n/a | Nothing chosen | FS:574-583; PR160 pcb/board.py:83-88, :200-208 |

#### Power and protection

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-50 Mains: test-track outlet; circuit N17 with four K receptacles at 2400 mm (full layout) | 120 V AC | n/a | n/a | N17 breaker size not read; split advised | FS:143-152, :614-636 |
| P-51 GFCI devices (none chosen) | 120 V AC | n/a | n/a | Required for the full layout (D-451); Class A 4 to 6 mA; count open (Q-129, Q-172, Q-174) | DEC D-331, D-451; SR:152-153 |
| P-52 Switched power bar (not chosen) | 120 V AC | n/a | n/a | Grounded, own breaker proposed | POWER:21-36 |
| P-53 MEAN WELL GST40A12-P1J 12 V node supply | IEC C14 inlet, 90 to 264 V AC, inrush 35 A at 115 V; leakage 0.75 mA at 240 V | Output 12 V 3.34 A 40 W on a 1 m 16 AWG lead, P1J 2.1 x 5.5 mm centre positive | n/a | Overload 105 to 150 % hiccup; OVP latches until re-plugged; -V not tied to FG; UL and CSA 62368-1. No C13 cord on any list | GST p.1-3 |
| P-54 Hut 0 Mega 2560 with psu_mega (not chosen) and psu_acc 5 V (not chosen) | psu_mega into the barrel, 7 to 12 V; LD1117S50 passes 125 C at 12 V with 200 mA load (repo derivation) | USB-B via 2107 #3; I2C PCA9685 0x43; Grove 125 kHz reader on Serial2; BD20 inputs | 5 V | If psu_mega fails or feeds the 5V pin, the board falls onto or parallels the isolator's 100 mA | main hardware/parts/arduino-mega-2560.toml:24-28; main hardware/wiring/inventory.toml:270-303; main hardware/parts/grove-rfid-125khz.toml:23, :64-68 |

#### Open options

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-55 Arduino Nano A000005 (Nano node, D-395) | 7 to 15 V on VIN or 5 V regulated on the 5V pin | 18 usable digital pins (A6, A7 analog only); one UART shared with USB; SPI D10 to D13; I2C A4/A5 | 5 V | Node pin map uses 18 of 18 | Arduino A000005 manual; NN:30-48 |
| P-56 MCP23017-E/SP I/O expander | Node 5 V | I2C 0x20; GPA7 and GPB7 output only | 5 V | RESET on A3 with pull-down | NN:28, :47, :118-121 |
| P-57 Adafruit 815 PCA9685 board | VCC 3 to 5 V; V+ servo only | SCL, SDA (10 k pull-ups), OE (R7 10 k pull-down), 16 outputs via 220 ohm | 3 to 5 V | OE pull-up must be 4.3 k or less per board and sit at the board end | Adafruit 815 pinouts page; main hardware/parts/adafruit-pca9685-815.toml:15-20 |
| P-58 MAX7219 or MAX7221 (item K) | V+ 4.0 to 5.5 V; up to 330 mA | DIN, CLK, LOAD or CS, DOUT (never high impedance) | VIH 3.5 V | No reset pin: keeps the last aspect while V+ is above about 2 V | IK:19-21, :32-55; SR:1162-1166 |
| P-59 MAX485 RS-485 transceiver | VCC 4.75 to 5.25 V | RO, RE_N, DE, DI, A, B | VIH 2.0 V; RO VOH 3.5 V min at -4 mA | Not isolated; open-input fail-safe only | M485 p.1-2; main hardware/parts/max485.toml:9-17 |
| P-60 Isolated USB-to-RS-485 adapter at the Pi (not chosen) | Pi USB | USB; A, B, signal ground | n/a | Unique serial number required (PR #122) | PR #122 docs/full-layout-block-control.md:249-251 |
| P-61 Route c listener adapter (KITT-built, not designed) | Own floating supply needed | Isolated CAN, listen-only; UART 115200 to CSB1 IO16/IO17 | CSB1 side 3.3 V | A 5 V adapter needs translation both ways (ESP32 VOH 2.64 V min is below AVR VIH 3.0 V) | RC:17-24, :74-84; ESP32 Table 15 |

#### Cabling

| Part | Power input | Data ports | Logic level | Notes | Sources |
|---|---|---|---|---|---|
| P-62 Cat5e plant with RJ45 to S-9.7.1.1 | None (12 V on its own cable, D-397) | Pin 1 CAN_H, 2 CAN_L, 3 CAN_GND, 6 CAN_SHIELD, 4/5 ALT, 7/8 power (unused); a two-jack node must pass 1 to 8 through | CAN differential, 125 kbit/s | Segment up to 300 m less 6 m per node; at least 0.3 m between nodes; terminators 100 to 130 ohm, 220 mW or more | S971 sections 4, 5, 5.1, 7; TN971 2.2, 2.5, 3.1 |
| P-63 District track bus and feeders | CSB1 output (5000 mA firmware trip; DRV8874 6 A min, 10 A typ) | DCC on the rails | Track voltage, bipolar | Drawn: 14 AWG bus, 22 AWG feeders under 300 mm ('common HO practice') | TW:226-228, :263; main docs/cirkitt-designer.md:263-267, :537 |
| P-64 CAN terminators (120 ohm plugs) and the gateway RJ45 breakout | None | RJ45 or screw | n/a | One terminator at each end only; SH-C30G internal plus breakout gives 40 ohm | TN971 3.1; CG:131; SR:299 |

### Links

One row per link or power path. Verdicts: possible; possible with a stated change; not possible; unverified. Where an area check corrected or refuted the area's own verdict, the corrected verdict is used (marked "corrected"). Ends and connectors are drawn in data-links.svg and power-tree.svg.

| Link | Ends | Medium | Verdict | Reason (sources) | Change needed |
|---|---|---|---|---|---|
| **Pi and USB** | | | | | |
| L-1 Pi supply | 27 W supply to Pi USB-C | Fixed USB-C lead, 1.2 m, PD 5.1 V 5 A | possible with a stated change | Connector and rating match; the 5 A profile raises the USB limit from 600 mA to 1.6 A (RPI; P-2) | Treat the 27 W unit as required; the old unit only if the replacement Pi reads max_current 5000 with it after H6; Pi within 1.2 m of an outlet |
| L-2 Pi port A to command station | Pi USB-A to 2107 #1 to CSB1 J114 USB-C (CH340C) | USB-A to Micro-B (likely), isolator, USB-A to USB-C | possible with a stated change | Data path works at full speed. Isolator VBUS reaches the CSB1 3.3 V rail through D204 (diode-OR with D203), so the ESP32 runs on, or browns out from, 100 mA whenever VBUS is above the buck or DC is cut; Espressif asks for 0.5 A, Wi-Fi TX averages 239 mA (KC power.kicad_sch; ADA; ESP32 Tables 14, 16) | USB-A to USB-C lead with VBUS open (CH340C appears to be on +3V3, so it enumerates with DC on); SW1 at full speed; CSB1 never flashed or run on the isolator alone; Wi-Fi off; bench current check |
| L-3 Pi port B to CAN gateway | Pi USB-A to 2107 #2 to SH-C30G USB-B | A to Micro-B, isolator, A to B (1 m supplied) | possible with a stated change | The gateway's whole supply comes from about 95 mA of isolated output; its draw is not published and rises if listen-only is not set (SHC; ADA) | Measure draw in listen-only and normal mode; SW1 full speed; isolated +5V terminal unconnected; can0 listen-only |
| L-4 Pi port C to hut 0 Mega | Pi USB-A to 2107 #3 to Mega USB-B (16U2) | A to Micro-B, isolator, A to B | possible with a stated change | With VIN above about 6.6 V the Mega takes no VBUS; on the 5V pin it parallels VISO; if psu_mega fails it browns out (main arduino-mega-2560.toml:27-28) | psu_mega on the barrel at 7.5 to 9 V, never the 5V pin; SW1 full speed |
| L-5 Pi port D to hub H1 | Pi USB-A to self-powered hub | USB 2.0; hub on its own supply | possible with a stated change | Hub must take 6 to 9 devices (4 J5 adapters, BOS-1 isolator, keyboard and mouse, 2 hatch adapters); owned hub has 4 ports (usb-hub-genesys-0610.toml:5) | Self-powered hub with 7 or more ports (9 with hatch boards) that does not back-feed VBUS |
| L-6 Bus-powered hub on port D | Pi to bus-powered hub | USB | not possible | Isolator #4 alone can draw up to about 290 mA and the keyboard receiver 98 mA, inside the shared 1.6 A (RPI) | Self-powered hub (L-5) |
| L-7 Pi USB and FAN budget, 5 A supply | Pi 1.6 A limit to isolators #1 to #3, hub upstream, cooler | Pi 5 V rail | possible with a stated change | About 0.48 A planned, about 1.03 A worst case (ADuM5000 290 mA each is a search figure) (RPI) | 5 A supply; bench measurement |
| L-8 Same budget with a 3 A supply (600 mA) | Pi to the same loads | Pi 5 V rail | not possible | One unplanned load (CSB1 VBUS not cut, or psu_mega off) takes it to about 0.77 A; worst case 1.03 A (RPI) | 5 A supply |
| L-9 Pi 5 A input total | 27 W supply to board, USB, M.2 HAT+ and SSD | USB-C | unverified | 3 A is the HAT's capacity, not the SSD's draw; 0.8 A is typical, not maximum (RPI M.2 HAT+ page; DEC D-401) | Read the SSD rating; measure |
| L-10 Hub to Rev H J5 (elevator, fridge, unloader pusher, wall lift; hatches if Rev H) | Hub port to adapter to J5 XH-4 (VISO, GND_ISO, TXO, RXI) | USB full speed; custom XH-4 lead, TX and RX crossed, adapter VCC to J5.1 | possible with a stated change | Pinout matches TI; the adapter powers ISO7742 side 2 only (few mA). The only written J5 table is Rev G and would reverse-supply side 2; J5 and J3 are the same XH-4 part (PR160 board.py, BOM row 22; PR189 PI_PROTOCOL.md:5-21; ISO7742 5.1) | Rev H J5 table in the protocol; leads that cannot fit J3; adapter VCC equal to its logic level; adapters with serial numbers |
| L-11 Hub to BOS-1 perfboard | Hub port to 2107 #4 to 3.3 V adapter to GP7, GP8, GND | USB, then 3-wire TTL 5 m or less, 9600 8N1 | possible with a stated change | Adapter is a small full-speed load; station has its own 5 V; adapter power pin stays unconnected (PR189 BOS1_PROTOCOL.md:3, :11) | SW1 full speed; label the lead (opposite VCC rule to J5); measure adapter draw |
| L-12 BOS-1 board v1 native USB behind 2107 #4 | Isolator USB-A to Zero USB-C (VBUS = VZ) | USB | not possible | v1 draws about 0.5 A through the Zero (JP1 USB) or the Zero alone from VBUS (EXT); isolated side gives 100 mA; an own supply on the 5V pin would back-feed VISO (PR189 pcb_v1/README.md:21-30; WZ) | Perfboard serial link; or v1 with a charger in the Zero's USB-C and data through J5 behind the isolator (pcb_v1 README:25); v1.2 with its own supply (D-311) |
| L-13 Keyboard and mouse | Hub port to HID devices | USB | possible | Plain HID in the Pi domain (main logitech-unifying-receiver.toml:5, :15) | |
| L-14 Booster CSB1 USB to Pi | Pi to booster J114 | USB | not possible | No Pi port is left, and a lead without an isolator would join the A1/A2 track domain to the Pi (KC J114 shell = GND = J201 negative) | Flash from a PC through its own isolator only (SR:393, :515) |
| L-15 Rev H Zero USB-C to Pi or hub | Zero USB-C to host | USB-C lead | not possible | Zero 5V pin is VBUS with no diode, fed by the board's 24 V buck; USB ground is the 24 V return: bypasses ISO7742 (WZ; PR160 README:37-41; D-333) | Bench only, 24 V off or through an isolator |
| L-16 Turnout Mega USB-B to Pi | Mega USB-B to host | USB | not possible | With 5 V on the 5V pin and no VIN, T1 joins host VBUS to the node rail (arduino-mega-2560.toml:27; D-439) | Bench PC only; also unplug the node 5 V link (OKI note 7) |
| L-17 Pi network | Pi Ethernet RJ45 or Wi-Fi to office network | Gigabit Ethernet or 802.11ac | unverified | Interface choice open (PQ-113); no data drop recorded at the enclosure (SR:539, :968) | Owner answers PQ-113; confirm a drop or coverage |
| L-18 Pi to display | Pi micro-HDMI to display or W2 TV | Micro-HDMI to HDMI cable | possible with a stated change | Pi has micro-HDMI only; a 3-prong display cord earths the Pi (RPI; SR:26-27); length to the W2 TV not checked | Micro-HDMI cable; record cord type (H6) and TV position (Q-170) |
| L-19 Pi 40-pin header | Pi J8 to nothing | None | possible | No link uses it (D-267); whether the M.2 HAT+ uses header power is UNVERIFIED | Record that D-267 does not cover a Raspberry Pi accessory, or read the HAT+ brief |
| L-20 Full-size Pi to stations and hatches | Pi in the print area to loading (9.4 m), unloading (10.9 m), hatch 1 (8.6 m), hatch 2 (7.7 m) by track route | USB plus repeater, or TTL from adapters at the Pi | possible with a stated change | A passive full-speed segment is about 5 m (cited, not re-read); an 8 to 11 m TTL UART is outside any standard; hatches are not within 5 m of a station hub (FS:109, :385-400, :749-771) | Adapters at the boards, station hub H2 fed through an active repeater; or move the enclosure; or a station bus (D-501, D-503): owner question PAQ-6 |
| **Command station and booster** | | | | | |
| L-21 Command station supply via master e-stop | Floating supply to relay contact to J201 | DC lead, 5.5 x 2.1 mm plug | possible with a stated change | Plug matches; jack 5 A, 24 V; B2 5000 mA + PROG + logic can exceed 5 A with MAX_CURRENT unset; a DC cut alone does not latch (LCSC C381116; CS MotorDrivers.h:109-111; DRV 7.3.4.1) | MAX_CURRENT set; supply 24 V or less; latching relay with manual reset; VBUS-open lead (L-2); firmware change (PA-1) |
| L-22 Booster supply, A1 and A2 | Floating supply to relay contact to booster J201 | DC lead | possible with a stated change | Two 5000 mA outputs through one 5 A jack: about 10 A possible (LCSC C381116; CS) | Booster config.h with MAX_CURRENT 2250 mA or less, BOOSTER_INPUT 32, Wi-Fi off |
| L-23 CSB1 outputs to district buses | J101, J103 (16 to 28 AWG) to 14 AWG bus | Pluggable 3.5 mm plug | possible with a stated change | 14 AWG does not fit the terminal; B2's pole must also take the RailSync pair and the B2 tap (main ex-csb1.toml:31; TW:226) | 16 or 18 AWG pigtail to a terminal block in the enclosure |
| L-24 PROG output | Command station J103 (or J101) to programming track | Feeder pair | possible | Trips at 250 mA idle; one output only may be PROG (main ex-csb1.toml:19) | |
| L-25 RailSync from B2 to booster | Command station B2 terminal to booster J110 (R115 1 k, TLP2361, D106) | Twisted pair under 0.5 m | possible with a stated change | At 12 to 16 V the LED takes 10.5 to 14.5 mA (abs max 10 mA continuous, 2 to 6 mA recommended) and R115 (62.5 mW) dissipates 0.12 W at 12 V, 0.20 W at 15 V, 0.23 W at 16 V; a B2 short also drops A1 and A2 after 100 ms (KC; TLP; LCSC C106235; CS Sniffer.cpp) | External series resistor at J110, about 1.8 k 0.25 W at 15 V (about 4.8 mA, computed); record which wire goes to pin 1 and 2; D-412 phase check; PQ-111 |
| L-26 8874 stacked on command station (logic) | CSB1 J107, J108, J112, J113 to 8874 | Uno header stack | possible | Pins match CS EXCSB1_WITH_EX8874; IO12 held low at reset by the shield's brake pull-down (MS; CS) | Check plug clearance over J110, J111, J201 with stacking headers |
| L-27 8874 motor supply | Third supply to 8874 J201 | 2.1 mm barrel | possible with a stated change | CSB1 VIN pin connects to nothing; J204 and J203 DNP (KC; MS) | Floating supply, 26 V or less (J110 limit), dropped by the master; confirm board revision |
| L-28 8874 track C to booster J110 | Shield J101 to booster J110 | Twisted pair | possible with a stated change | MAIN DCC output into the opto input (MS; KC) | As L-25 for the resistor; track C fixed as MAIN |
| L-29 Route c on Serial2, no shield | Adapter UART to CSB1 IO16 (J107 pin 7) and IO17 (J112 pin 6) plus GND | Wires into 2.54 mm sockets, 115200 | possible with a stated change | Nets go only to sockets and ESP32 pads 27, 28 (KC; ESP32 Table 3) | Translation both ways for a 5 V adapter; CSB1 build with the Serial2 command port; retained connector |
| L-30 Route c on Serial2 with the 8874 | Adapter to CSB1 with shield | Header pins | not possible | IO16 is track D power pin, IO17 its fault pin; shield alternates land on D5 (no ESP32 net) or D1 (the Pi link) (CS MotorDrivers.h:114-118; MS JP103, JP106) | Owner picks: PAQ-2 |
| L-31 Route c over Wi-Fi | ESP32 adapter to CSB1 | Wi-Fi | not possible | KITT CSB1 config turns Wi-Fi off; wireless on a safety path (main myConfig.h:20-21; D-344) | Not advised |
| L-32 Route c adapter to the CAN chain | Adapter to Cat5e chain | Isolated CAN, listen-only | possible | Same physical layer as the nodes (RC:47) | |
| L-33 CSB1-side detector supply | Nothing to 6N137 VCC | Not designed | not possible | CSB1 offers only 3.3 V on its connectors; its +5V pin is live only on barrel power (KC; optocoupler-6n137.toml:21) | Floating 5 V supply for the detectors, BOM lines (P5-32) |
| L-34 Detector read path, no shield | 6N137 outputs to IO4, IO13, IO18, IO26 (or IO36/39 with external pull-ups) | Header wires | possible with a stated change | Ten free GPIO; IO12 (MTDI) and IO5 are straps and must not be pulled high at reset (KC; ESP32 section 4) | 3.3 V pull-ups; avoid IO12 and IO5; edge counting (P5-108) |
| L-35 Detector read path with the 8874 | 6N137 outputs to an I2C expander on Qwiic | 3.3 V I2C | possible with a stated change | Only I2C remains; a raw poll cannot count edges (SR:648-650) | Expander at the CSB1 with an edge-counting read path |
| L-36 Command station J113 pins 7 and 8 | ESP32 GPIO3/GPIO1 (CH340C) to nothing | Header sockets | possible | UART0 Pi link appears here with the opposite of Uno naming (KC J113, R120, R121) | Keep empty |
| L-37 Booster USB for flashing | PC to booster J114 | USB through its own isolator | possible with a stated change | Opening the port resets it (DTR/RTS); no KITT booster config (CS config.example.h:86, :334-344) | Write the booster config.h; unplugged in operation |
| **Turnout node** | | | | | |
| L-38 12 V supply to four nodes | GST40A12 to fused strip to node bucks | P1J plug, barrel-to-screw adapter, 18 AWG pairs | possible with a stated change | 24 W typical, 48 W worst against 40 W (hiccup band); fuses unrated; no C13 cord (GST; TW:200-203, :252-253) | 60 W or larger supply, or one 40 W per two nodes; C13 cord; 2 A fast-blow per OKI input |
| L-39 Logic 5 V into the Mega | OKI buck to Mega 5 V rail | 20 AWG pair | possible with a stated change (corrected) | The drawn entry ('shield power header', jumper removed) is not a documented KS0006 path: the terminal feeds only digital-side V pins (KS6; TW:204) | Land 5 V on a Mega 5V pin and draw it; check the stacked shield leaves the power header reachable |
| L-40 12 V into KS0002 jack or VIN | 12 V to jack or VIN | 5.5 x 2.1 plug | unverified | Keyestudio warns of overheating above 12 V; regulator not identified (KS2) | Keep the 5V-pin feed unless the regulator is shown to cope |
| L-41 Mega to MCP2515 | D2, D50 to D53 to INT, SO, SI, SCK, CS | Perfboard wire under 100 mm | possible with a stated change | Both 5 V, levels match; RESET needs a defined level (MCP section 9) | RESET RC; D53 OUTPUT first; CS pull-up |
| L-42 MCP2515 to ISO1042 | TXCAN, RXCAN to TXD, RXD | Perfboard | possible | TXCAN 4.3 V over VIH 3.5 V; RXD VOL 0.4 V under RXCAN VIL 0.75 V (MCP; ISO1042) | |
| L-43 R1SX to ISO1042 VCC2 | R1SX-0505 output to VCC2 | Perfboard | possible with a stated change | Worst case about 5.75 V at 10 % load and nothing specified below; ISO1042 idles near 2 % load; 5.5 V recommended max (R1SX tolerance envelope; ISO1042 p.5) | About 20 mA preload, clamp, LDO, or a regulated isolated supply; bench check |
| L-44 Node to CAN chain | ISO1042 CANH, CANL, GND2 to two RJ45 | Cat5e, S-9.7.1.1 | possible with a stated change | Wurth jack does not fit perfboard; pins 4, 5, 7, 8 open departs from S-9.7.1.1 section 4; main's colour table puts CAN on pins 4/5 (WE; S971; main docs/om/full-layout.md:93-95) | RJ45 breakout or screw terminals; pass 4, 5, 7, 8 through; one pinout |
| L-45 Readers on the shared SPI bus (as drawn) | D50 to D52 and CS D22 to D24 to 3 PN532 | 6-core shielded, 0.3 to 0.8 m | possible with a stated change | A reader or lead fault silences CAN (P5-118, D-409 (3)); MCP2515 SO at 5 V meets idle 3.3 V reader MISO behind 100 ohm (about 11 mA clamp each, computed; pin tolerance UNVERIFIED); MISO high 3.3 V against VIH 3.0 to 3.15 V (PN3; AVR; TW:225, :234-235) | Prefer L-46; otherwise a tri-state buffer per reader, CS pull-ups, 1 MHz or less |
| L-46 Readers on HSU (PQ-110 (a)) | Serial1 (D18/D19), Serial2 (D16/D17), Serial3 (D14/D15) to 3 PN532 | 4-core lead | possible with a stated change | Maker's HSU is level-shifted 5 V TTL; all six pins free; uses every spare UART (PN3) | Confirm KS0006 header for D14 to D19; set each board from its HSU default; non-blocking driver |
| L-47 IR emitters | D10 38 kHz drive plus D25 to D27 enables to 3 TSAL6200 | 2-core leads | possible with a stated change | Timer2 free (Servo uses Timer5; NmraDcc uses micros()); one shared drive lets a fouled beam read clear (P5-113) | Per-beam gate part |
| L-48 IR receivers | TSSP4038 to D34 to D36 | 3-core leads, Dupont at the shield | possible with a stated change (corrected) | Pin order OUT, GND, VS is not G-V-S, but the leads are soldered at the parts, so the map is chosen; on digital-side V pins the receivers lose VS with the keep-alive; servo rail is drawn at 5 V (TSSP; TW:221, :245) | VS from logic 5 V; wire map on the drawing; never a 6 V servo rail on those pins |
| L-49 DCC tap | District bus far end to 6N137 to D3 | 22 AWG twisted pair | possible with a stated change | Inside the 6N137 limits up to about 16 V; no output pull-up drawn; 1 k sits at the node so the pair is unfused; no tap parts on any list (optocoupler-6n137.toml:14, :77; TW:147, :227) | 1 to 4.7 k pull-up; resistor or fuse at the tap end; order list lines |
| L-50 BD20 outputs to the Mega | BD20 LOGIC, GND to D32, D33 | Wire in the box | possible with a stated change | Specified with 10 k to 5 V and 0.47 uF; internal pull-up is weaker; PQ-115 open (nce-bd20.toml:44-48) | Settle PQ-115; external 10 k and 0.47 uF |
| L-51 D-378 loop-back | D4, D5 via 330 ohm through each BD20 hole to 0 V | Insulated wire | unverified | Pin current fine (about 15 mA); BD20 response to a DC pulse unknown (P5-29) | Bench test |
| L-52 Servo signal | D9 to servo | JR lead on the D9 G-V-S header | possible | Signal at 5 V, Timer5 (Servo library) | |
| L-53 Servo power path | 12 V to servo regulator to keep-alive switch to servo V+ | Not chosen | not possible | No servo regulator on any list; 2N7000 (200 mA, N-channel) cannot high-side switch about 1 A (N7K; SR:193, :249) | Servo buck per node; logic-level P-MOSFET or load switch rated well above stall, off by default |
| L-54 Keep-alive to lamp rail and frog-enable coil | Keep-alive switches to 0.16 A lamp rail (high side) and 106 mA coil (low side) | Node wiring | possible with a stated change | 2N7000 fits the coil (drop about 0.56 V, coil must-operate 3.5 V); not the high-side lamp rail (N7K; G2R) | High-side switch for the lamp rail; timer supply stated; readback on D28 |
| L-55 Frog relays | Reverse contact node and D8 to two G2R-1-E; contacts to the frog | Node wiring, 18 AWG frog feed | possible with a stated change | Route relay follows the reverse reed alone (P5-30); D31 shares the gate node (P5-147); BOM lists the 5 A G2R-2 (G2R; BOM:27) | Separate D31 sense from the gate; both rail feeds drawn; BOM to G2R-1-E |
| L-56 Point contacts | Reeds to D30, D31 | 24 AWG pairs | possible with a stated change | Pull-up and 100 nF parts on no list; D31 as L-55 | Add parts; isolate D31 |
| L-57 Lamps | D37 to D49, A0 to A2 to 2 TBD62083APG to 16 LEDs on the lamp rail | 30 AWG about 1 m | possible with a stated change | Ratings fine; pinout and pull-down from a search summary only (TBD) | Read the Toshiba datasheet before layout |
| L-58 Reader 5 V | Per-node buck (TW) or one central 2 A regulator (RFID, OL) to readers | 12 V to buck | possible with a stated change | Two designs; central one has about 10 % margin for 12 readers and joins box 0 V a second way (RFID:22; OL:54) | One reader buck per node, 0.6 A or more |
| L-59 Turnout Mega pin budget | All node functions to 68 usable pins | n/a | possible | 34 drawn, 49 of 68 with every proposal and HSU, no pin assigned twice (TW:232-243) | |
| **Rev H, BOS-1 and stations** | | | | | |
| L-60 Rev H supply | 24 V supply to J1 | 2 wires into the 5.08 mm screw terminal | possible with a stated change | Inside LMR51430 (36 V) and BTT VM (28 V); VIN has no bulk capacitor, so a live plug may ring toward the 38 V abs max (LMR 7.1; PR160 board.py:70-110) | Choose a floating supply per motor; switch it on the mains side or scope VIN at hot-plug |
| L-61 Rev H stepper | GP4, GP5, GP6, GP43 to TMC2209 to J3 to NEMA 17 | PCB, then XH-4 motor lead | possible with a stated change (corrected) | Pins match BTT by name; GP43 is UART0 TX, so boot text reaches PDN_UART at every reset (EN held off); its idle-high effect on standstill current is UNVERIFIED; motor coil pairs unknown (BTT; WZ; PR189 main.py:45) | Set Vref at 1.2 A or less per module; check coil pairs; read TMC2209 PDN_UART behaviour |
| L-62 Station e-stop to J2 | NC contact to J2 VIN-VM | XH-2, 3 A per contact | possible with a stated change | Removes motor power directly (D-509) but also holding torque; firmware cannot see it; reclose charges C1 470 uF (PR160 board.py:83-88; JST) | Two-contact heads (J2 and J6 together); DC and inrush ratings; proven passive hold (PA-4) |
| L-63 Station e-stop to J6 | Second NC contact to J6 (3V3 via 330 ohm) | XH-2 | possible with a stated change | About 0.66 mA at 3.3 V: below many silver contacts' reliable level; J6 loops cannot be put in series (PR160 board.py:200-208; P5-40) | Gold-clad or low-level contact per board |
| L-64 Master e-stop to Rev H | Master to each board's J2 | Not designed | possible with a stated change | One isolated contact per board at motor current over metres is not practical; dropping station supplies restarts the elevator homing (PR189 main.py:662-670) | Relay per station, de-energised = stop; firmware waits for a RESET after power-up |
| L-65 Rev H inputs | IN1 to IN6 to limits, sensors, reset | XH-2 (IN4 XH-3) | possible with a stated change | 10 k pull-up, 4.7 k series, 100 nF; open wire reads 'at limit'; IN4 sensor supply JP2 open as made (PR160 board.py:175-198) | Bridge JP2 to the sensor voltage; NC limits; no 5 V push-pull sensors |
| L-66 Rev H LEDs | J8 (GP7), J9 (GP3) to WS2812 strips and the FLOW panel | XH-3 | possible with a stated change | 74AHCT125 levels correct; LED allowance plus FLOW panel exceeds the 3 A buck (PR189 main.py:62-89; LMR 7.3) | One LED cap over every output, or a separate 5 V LED supply with common ground |
| L-67 Elevator bottom limit reused for D-506 | IN1 contact to loading cut-out relay | Not designed | not possible | NC to ground reads 'at bottom' on a broken wire; D-506 needs open on a broken wire; no spare input (PR189 main.py:38, :57) | Second pole or second switch wired fail-safe to the relay |
| L-68 Unloader sensors on one Rev H | 6 lever switches and 2 beam pairs to IN1 to IN6 | XH leads | not possible | 8 inputs against 5 (6 with JP3 re-bridged) (#173 comment 7931187866; PR160 board.py:143-145) | Input-by-input allocation across the unloader and wall-lift boards, series chains where safe, or another board |
| L-69 Unloader I2C sensor | I2C sensor to Rev H | I2C | not possible | No I2C header, no free GPIO, inputs RC filtered (PR160 board.py:196-198) | Digital sensor instead |
| L-70 Break-beams to Rev H | Adafruit 2167 to IN4 (VSENS) or any input with 5 V from J7/J8/J9 pin 1 | 3-wire receiver, 2-wire emitter | possible with a stated change | Open collector works with the pull-up; a cut wire or dead receiver reads clear (A2167; D-511 (3)) | No bare break-beam for a clear signal without a firmware emitter-off test; documented power harness |
| L-71 Gondola-at-top permissive to the unloader | Wall-lift top switch to unloader board | Only via the Pi over two J5 links | possible with a stated change | No free input on the unloader board for a hardwired permissive (L-68) | Second contact of the top switch into a freed unloader input, or a mechanical stop |
| L-72 Unloader 'not home' contact (D-511 (4)) | Second plates-open contact to a CSB1 or node input | Not designed | unverified | Needs an independent contact and a free input; neither exists (DEC D-511) | Design it with the input allocation |
| L-73 Fridge inputs | HOME, LOAD, door, can waiting, NTC to a Rev H | XH leads | possible with a stated change | 5 of 5 inputs; optional inputs do not fit (#172) | Drop the optional inputs or re-bridge JP3 (fan always on) |
| L-74 Fridge relay box trigger | J8 or J9 pin 2 (74AHCT125 via 330 ohm) to relay box | 2-wire | possible with a stated change | Low at boot; box not chosen; what it switches is not stated (PR160 board.py:217-228) | Box off when its trigger is unpowered, rated for the compressor, triggered by 5 V via 330 ohm |
| L-75 Fridge thermistor | 10 k NTC to IN4 (GP10) or IN6 (GP8) | 2-wire | possible | ADC1 pins; static reading through the filter (S3 GPIO doc) | |
| L-76 Fridge fan | J7 to 5 V fan | 2-wire | possible | Low-side AO3400A with D3 (PR160 board.py:233-253) | |
| L-77 Hatch stepper | Hatch NEMA 17 to its own Rev H J3 | XH-4 | possible with a stated change | One TMC2209 per board; 'one board for both hatches' (DBOD:275) is not possible; Rev H has no CAN (Q-155 option B needs another controller) | One board per hatch; 10 boards (D-530) cover six machines |
| L-78 Hatch OPEN and CLOSED proof to the train | Hatch switches to Pi or CSB1 | Not designed | unverified | Command path open (Q-155, D-502) | |
| L-79 BOS-1 perfboard supply | Outlet 5 V to the 5 V rail | Soldered leads | possible | About 0.5 A on a supply of 1 A or more; meets D-242 and D-311 (PR189 wiring sheet) | Record the supply model and mark |
| L-80 BOS-1 to its PN532 | GP1, GP2, GP4, GP5, 5 V, GND to the SPI header | Six-wire lead, 1 MHz | possible | Works on the bench; V3 SPI 3.3 V (PN3; PR189 README:8) | |
| L-81 BOS-1 board v1 controller sockets | Zero to J1, J2 | Socketed module | not possible | Rows mirrored: the Zero's VBUS lands on the GP43 net (PR189 pcb_v1/bos1_station_v1.kicad_pcb; WZ) | Swap J1 and J2 nets or positions before ordering |
| L-82 BOS-1 on an RS-485 station bus | GP7, GP8, one spare GPIO to a transceiver | Cat5e | possible with a stated change | MAX485 needs 5 V and its RO high exceeds the ESP32-S3 VIH max; PR #122 names pairs, not pins (M485; S3 Table 5-4) | 3.3 V transceiver or RO level shift; pin-numbered pinout that cannot mate with the CAN chain |
| L-83 BOS-1 e-stop | ES2 to BOS-1 | None | possible | No actuator, no stop input; ES2 acts on the unloader and lift boards | State it in the e-stop design |
| L-84 Pi and controller on top of the fridge (riley316) | Pi on the fridge at the loading station | Placement | possible with a stated change | Study places the enclosure in the print area (Q-170 item 18); fridge top is warm, vibrating and needs restraint (FS:399-400) | Owner decides the enclosure position (PAQ-6) |
| L-85 Fridge mains | Fridge plug to a floor-level GFCI receptacle on its own circuit | Mains | unverified | Receptacle not installed; Q-129, Q-172 open | |
| L-86 Glacier Station headroom (118 mm) | Rail at about 2300 mm to soffits | Physical fit | possible | About 316 mm under beams, 750 mm in a coffer by the drawings; riley316's 2642 mm rail figure matches an earlier assumption, not the drawings (FS:47, :59, :90-91) | Site measurement |
| L-87 Hatch 1 headroom (220 mm needed) | Rail to the grid 8 beam | Physical fit | unverified | Study gives about 216 mm here and about 316 mm generally, with no reason for the gap (FS:412-414, :609-611) | Measure the haunch |
| L-88 Wall lift travel at 2.30 m | C-beam 1500 mm | Physical fit | possible | About 1250 mm travel needed against 1350 mm designed (FS:597-600) | |
| L-89 Unloader and C-beam fixing | Unloader and lift to the demising wall | Wood screws, 2020 brackets | possible with a stated change | Study takes the wall as the 1-hour suite separation and asks for floor frames (FS:52-56, :385-388) | Floor-standing frame holding the 193 to 205 mm track offset |
| **Mains, supplies and e-stops** | | | | | |
| L-90 Wall outlet to bar (test track) | Outlet to switched bar | Bar cord, 120 V AC | possible | No GFCI required before the test track's first power-on (D-451) | Choose the bar |
| L-91 N17 to GFCI to supplies (full layout) | Four K receptacles to GFCI to supplies in several rooms | 120 V AC | possible with a stated change | GFCI count, grouping, leakage register and reach not set (FS:143-152, :614-636; SR:228) | GFCI per receptacle group, 120 V leakage register, fridge on its own GFCI, N17 split per the electrician |
| L-92 Master e-stop to both CSB1 DC inputs | Master to relay contacts in both J201 leads | Not designed | possible with a stated change | With VBUS open, a DC cut reboots into AUTOSTART POWEROFF; the only draft (POWER:57-61) is one button in one lead | Relay or contactor, DC rated, latching with manual reset; VBUS-open lead (PA-1) |
| L-93 E-stop loop on D-528 | Master through ES1 to ES7 | About 56 m of cable, 112 m of conductor | possible with a stated change | 5.9 ohm on 22 AWG; ES5 and hatch devices are inside the wellness room with no cable route (FS:214, :574-582) | Penetration accepted under L19 (PAQ-8); ES2 re-placed for D-528 |
| L-94 D-506 cut-out relay contacts | Relay contacts in the loading siding feeder | Not designed | unverified | Coil domain, DC contact rating against 6 to 10 A, and coil-to-contact insulation not set (DEC D-506) | Choose the relay |
| L-95 Hut 0 supply | psu_mega to Mega X1 barrel | 5.5 x 2.1 plug | possible with a stated change | 12 V overheats the LD1117S50 (repo derivation); 5V-pin option parallels VISO (arduino-mega-2560.toml:25-28) | Floating 7.5 to 9 V supply into the barrel |
| L-96 EPICAC supply | psu_acc to EPICAC LEDs | 5 V, 0 V joined to Mega 0 V | possible | Plain LED supply (inventory.toml:290-303) | Choose it |
| L-97 Hut 0 I2C bus | Hut 0 Mega to PCA9685 bar 0x43 and EPICAC boards | I2C | unverified | No area checked pins, pull-ups, supply or OE (critic) | Check before power |
| L-98 Grove 125 kHz reader | Hut 0 Serial2 to the Grove reader | UART | unverified | VCC 4.75 to 5.25 V, current not published, connector pitch not published (grove-rfid-125khz.toml:23, :39, :64-68) | Add to the hut 0 5 V budget; measure |
| L-99 Camera stream | Camera on the beer train to the Pi | Not identified | unverified | Implies a radio on a moving train against D-344; no part examined (main deploy/systemd/system/kitt-camera.service:2) | Identify the camera and its link |
| L-100 DCC to decoders | CSB1 outputs through the rails to loco decoders | Rails | unverified | No decoder datasheet read; decoder current against the proposed MAX_CURRENT not checked; speed memory (CV122) bears on PA-1 (P5-3, P5-143) | Read decoder data; check lit-car gap bridging |
| **Open options** | | | | | |
| L-101 Nano to MCP2515 | D10 to D13, D3 to MCP2515 | On-board wire | possible with a stated change | 5 V both; D10 floats at reset (NN:7, :41) | CS pull-up |
| L-102 Nano to MCP23017 and PCA9685 | A4/A5 to 0x20 and 0x40 | I2C 100 kHz | possible with a stated change | No address clash; pull-ups stay above 1.7 k (NN:92-96) | Timeouts, bus clear, RESET on A3 |
| L-103 Keep-alive to PCA9685 OE | D7 and keep-alive to OE | On-board wire | possible with a stated change | Board has R7 10 k to GND on OE (adafruit-pca9685-815.toml:15, :19) | Pull-up 4.3 k or less per board at the board end |
| L-104 PCA9685 to lamps | LED0 to LED15 source-wired | Lamp leads | possible with a stated change | 10 mA at 5 V per output; dark at POR and with OE high (NN:68-73) | Series resistor per colour |
| L-105 Nano node supply | 12 V to OKI to node 5 V | 12 V cable | possible | 0.71 A worst case against 1.2 A (NN:75-84) | |
| L-106 Three PN532 on a Nano node | Nano to 3 readers | I2C through a multiplexer | possible with a stated change (corrected) | No pins free for SPI selects; only an I2C multiplexer on the lamp and relay bus fits, which breaks D-409 (3) (NN:30-46; RFID:22) | Not advised: keep the Mega (PAQ-4) |
| L-107 MAX7219 on a Nano | D11, D13, D7 to DIN, CLK, LOAD | On-board wire | possible with a stated change | Shares D11/D13 with the MCP2515 and shifts every CAN transfer; not dark on failure without a V+ cut (IK:51-55) | V+ through a rated keep-alive switch with bleed; LOAD pull-up; common-cathode heads |
| L-108 MAX7219 on the Mega shared SPI | D50 to D52 to MAX7219 | Shared SPI | possible with a stated change (corrected) | DOUT can be left off MISO, so it can be wired, but it shifts every reader and CAN transfer (K-3, D-409 (3)) (IK:51-55) | Not advised; MAX7221 on its own pins if wanted |
| L-109 MAX7221 on the Mega, own pins | Three dedicated pins to MAX7221 | On-board wire | possible with a stated change | About 20 spare pins (IK:104-118) | KQ-1 (b) conditions and a rated V+ switch |
| L-110 Pi to isolated USB-RS-485 adapter | Pi USB to adapter | USB, then Cat5e | unverified | No model chosen (PR #122:249-251) | Choose and read its datasheet |
| L-111 MAX485 on a Mega | Serial1 and D22 to MAX485 | On-board wire | possible with a stated change | Both 5 V; no UART left if the readers use HSU (SR:810) | Pick one use for the spare UARTs |
| L-112 MAX485 on the Nano node | Nano to MAX485 | On-board wire | not possible | Only UART is the USB one; no pin free (NN:32, :46) | |
| L-113 RS-485 station bus cable | Master to stations | Cat5e RJ45 | possible with a stated change | Pairs, not pins, are named; under T568 the RS-485 ground lands on CAN pins of the same jack type (PR #122:264-267; S971 section 4) | Pin-numbered pinout on a connector that cannot mate with the CAN chain; bias at one point |
| **Cabling and distances** | | | | | |
| L-114 Test oval CAN chain | Gateway breakout to T1, T2, T3, T4 | Cat5e patch leads | possible | About 5 to 7 m; box gaps about 1.2 m (main kitt/layouts/oval-4x8/README.md:30-31; TN971 2.2) | One terminator at each end; 60 ohm check |
| L-115 Test oval feeders through BD20 | Bus to box to rail | 22 AWG feeder | possible with a stated change | 0.3 to 0.6 m with the BD20 in the box (D-456), not the drawn 300 mm (TW:228) | State the length; keep under 1 m or use 20 AWG; quarter test |
| L-116 Test oval local leads | Node to lamps, servo, reeds, IR, frog | 30 to 18 AWG | possible | All under about 1 m (BOM:132) | |
| L-117 Full-size CAN chain | Gateway to about 20 nodes on the D-528 route | Cat5e on a raceway | possible | 52 m horizontal, 60 to 65 m installed, against 180 m for 20 nodes; close turnout pairs need 0.3 m leads (FS Appendix A; TN971 2.2) | Record MCP2515 bit timing (S971 5.1); bench test at the installed length |
| L-118 Full-size 12 V to nodes | Supplies to 12 or more nodes | 18 AWG radial or 14 AWG trunk | possible with a stated change | 144 W worst case for 12 turnout nodes; an 18 AWG trunk to four nodes leaves 9.15 V, above the OKI 7 V minimum; capacity, not wire, limits (OKI; cirkitt_wire.py) | Zone supplies with fused branches |
| L-119 Full-size district buses | Boosters at the enclosure to the oval far end (about 41 m) | 14 AWG bus | possible with a stated change (corrected) | 0.68 ohm wire-only gives 17.7 A at 12 V against twice the 5 A configured trip (10 A): passes with about 0.52 ohm left; no district plan exists (main docs/cirkitt-designer.md:537; kitt-system.toml:415) | District and booster plan; quarter-test prediction with rail resistance at the chosen voltage and MAX_CURRENT |
| L-120 Full-size DCC taps | Bus far end to node 6N137 | 22 AWG pair up to about 20 m | possible with a stated change | 23 mV drop; unfused at the bus (DEC D-412) | Resistor or fuse at the tap end |
| L-121 Full-size block feeders and BD20s | Block sub-bus through one BD20 to 3 to 7 feeders | 14 to 18 AWG sub-bus | possible with a stated change | BD20 hole size unknown; long blocks need a desensitising resistor (nce-bd20.toml:15-19) | Design the sub-bus; measure the hole |
| L-122 Full-size readers in blocks with no turnout | Turnout Mega SPI to readers metres away (P2 to J2 about 7.6 m) | 6-core SPI | not possible | SPI over metres is not the short lead D-409 condition 5 requires (FS:749-771) | Reader or block nodes on CAN (P5-130) |
| L-123 Full-size RailSync and detectors | Inside the enclosure | Short pair; Qwiic | possible with a stated change | As L-25 and L-33 to L-35 | As those rows |

### Whole-system sums

#### Pins and ports

| Board | Available | Used as drawn | With every proposal | Conflicts found | Sources |
|---|---|---|---|---|---|
| Turnout Mega (KS0002 with KS0006), each | 68 usable I/O (70 less D0/D1); 4 UARTs; interrupts D2, D3, D18 to D21 | 34 pins (31 digital, 3 analog); D2 and D3 interrupts; Timer0, Timer2 (D10), Timer5 (Servo) | 49 of 68 with BD20 inputs D32/D33, loop-back D4/D5, beam enables D25 to D27, readback D28, node id A8 to A11, readers on HSU D14 to D19 (D22 to D24 freed); a MAX7221 would add 3 and fits | No pin assigned twice. One bus shared that should not be (SPI: MCP2515 and readers, PA-17). One node used twice (D31 and the route relay gate, PA-19). KS0006 digital-side V pins shared with the servo rail (PA-18). The drawing's 'about 19 digital free' should read 21 | TW:232-243; mega-node-pinmap.svg |
| Command station CSB1 | Header GPIO with an ESP32 net: IO4, IO5, IO12, IO13, IO16, IO17, IO18, IO26, IO36, IO39 (input only), IO33 (LED); I2C IO21/IO22; UART0 (Pi) | UART0, I2C proposed for detectors; on-board track A (IO25, 0, 14, 34, 19) and track B (IO27, 15, 2, 35, 23) | Without a shield: route c on IO16/IO17 plus three detectors on IO4, IO13, IO18 or IO26 fit (not IO12 or IO5, strap pins). With the 8874: all ten taken, nothing left but I2C | 8874 and route c exclude each other (PA-25). J113 pins 7 and 8 are the Pi UART | KC pad nets; CS MotorDrivers.h:109-118; csb1-pins.svg |
| Booster CSB1 | As above | IO32 RailSync; tracks A1, A2; USB for flashing | No header use | None | KC; CS |
| Rev H, each | 18 controller socket positions; 5 inputs as made (6 if JP3 re-bridged, losing fan control); one stepper output; 2 LED outputs; 1 fan output | All 18 positions | Elevator 5 of 5 inputs; fridge 5 of 5 (2 optional do not fit); unloader 8 needed of 5 (not possible); wall lift 4 of 5; hatch 3 of 5 | GP43 is also the UART0 boot output into the TMC2209; GP9 is fan or IN5, not both; only IN4 has a sensor power pin | PR160 pcb/board.py:123-145; PR189 firmware/beer_elevator/main.py:36-49 |
| BOS-1 perfboard | ESP32-S3-Zero header | GP1, GP2, GP4, GP5 (PN532 SPI), GP6 (ring), GP7, GP8 (UART1) | RS-485 option adds one pin for DE/RE | Free: GP3, GP9 to GP13, GP43 (boot output), GP44 | PR189 hardware/bos1/README.md:18-22 |
| Nano node (option) | 18 usable digital | 18 of 18 with 3 IR pairs | No pin for reader selects, a second UART or RS-485 DE | Readers do not fit within D-409 (3) (PA-45) | NN:30-48 |
| Pi 5 | 4 USB-A; header J8 | 3 isolators direct, 1 hub | Hub needs 7 or more ports (9 with Rev H hatch boards) | No port for the booster (flash from a PC) | RPI brief p.2 |

#### USB and isolation

Port plan (proposal, not decided). Port A (RP1 controller 1): 2107 #1, VBUS-open A-to-C lead, command station. Port B (controller 2): 2107 #2, A-to-B, SH-C30G. Port C: 2107 #3, A-to-B, hut 0 Mega. Port D: self-powered hub H1, with 4 J5 adapters (6 with Rev H hatch boards), 2107 #4 to the BOS-1 adapter, keyboard and mouse. At full size H1 feeds a station hub H2 through an active repeater; keyboard and mouse stay on H1. Devices that must reach the Pi: 9 or 10 now, 11 or 12 with two hatch boards, against 4 ports. Every isolator SW1 at full speed. Leads not on any list: four USB-A to Micro-B, one USB-A to USB-C with VBUS open, three USB-A to USB-B, one adapter lead per J5 (XH-4 to adapter pins, TX and RX crossed).

Current from the Pi's shared 1.6 A (ADuM5000 figures from a search summary, UNVERIFIED): port A about 15 mA with VBUS open (up to 290 mA if not); port B up to 290 mA (gateway draw unknown); port C about 15 mA with the Mega on VIN (290 mA if psu_mega is off); hub upstream about 0 to 100 mA; Active Cooler not read (the case fan is about 60 mA). Planned total about 0.48 A; worst case about 1.03 A. With a 5 A supply the limit is 1.6 A; with a 3 A supply it is 600 mA, which one fault exceeds.

Isolated side of each 2107 (100 mA, less about 3 mA for its LED and the ADuM4160 side 2): #1 command station 0 with VBUS open (otherwise the ESP32, which needs 0.5 A); #2 SH-C30G, its whole supply, unknown; #3 hut 0 Mega, about 0 with VIN on; #4 BOS-1 adapter, small.

Ground domains and barriers (isolation-domains.svg):

| Domain | What is joined in it | Barrier to the Pi domain [P] | Rating read |
|---|---|---|---|
| [P] Pi | Pi 0 V, USB shells, 27 W supply output, hub 0 V and hub supply outputs, keyboard, upstream side of every 2107, every J5 adapter 0 V and VCC (= Rev H GND_ISO and VISO) | n/a; earthed only through a 3-prong display cord, if fitted | n/a |
| [T1] Command-station track | 2107 #1 isolated side, CSB1 GND, J114 shell, J201 negative, B2 and PROG rails | 2107 #1 | ADuM4160 and ADuM5000 ratings not read |
| [T2] Booster track | Booster GND, its supply negative, A1 and A2 rails | Joined to [T1] by wheels across district gaps; TLP2361 (3750 Vrms) only isolates the RailSync input | Via [T1] |
| [N] Turnout nodes | All node 0 V joined by the shared GST40A12 0 V | To [C] by ISO1042 in parallel with R1SX; to the track by 6N137, BD20 transformers and frog relays | ISO1042 5000 Vrms; R1SX 1 kVDC 1 s, 500 VAC; 6N137 5000 Vrms; BD20 not rated; G2R 5,000 VAC coil to contact, perfboard creepage not read |
| [C] CAN island | ISO1042 side 2, R1SX outputs, Cat5e pins 1, 2, 3, 6, SH-C30G CAN-side GND | SH-C30G internal isolation, then 2107 #2 | SH-C30G not rated; 2107 not read |
| [G] Gateway USB side | SH-C30G USB 0 V, 2107 #2 isolated side | 2107 #2 | Not read |
| [H] Hut 0 | Mega 0 V, psu_mega and psu_acc 0 V, EPICAC, PCA9685, hut-0-read BD20 GND | 2107 #3 | Not read |
| [B] BOS-1 | Outlet supply negative, Zero, PN532, ring, adapter 0 V | 2107 #4 | Not read |
| [R1 to R4] Rev H, one per board | 24 V supply negative, board GND, TMC2209 GND and motor phases (J3) | ISO7742, unless bypassed by a Zero USB-C lead or a J5 lead fitted to J3 | ISO7742 5000 Vrms, VIOWM 1500 Vrms |
| [S] E-stop loop | Not designed | Must stay isolated from every board (one isolated contact per J6) | n/a |

Every barrier between a layout domain and the Pi, except the four ISO7742 chips, is either a 2107 board whose chip ratings were not read or a part with no published rating. The track reaches the Pi through 2107 #1 alone, from either track domain, because wheels join them.

#### Power

| Budget | Source and limit | Load | Margin | Verdict | Sources |
|---|---|---|---|---|---|
| Pi input | 27 W supply, 5.1 V 5.0 A | Board 0.8 A typical; USB and FAN up to 1.6 A; SSD on the M.2 HAT+ (draw not read) | Not summed | unverified | RPI; DEC D-401 |
| Pi USB and FAN | 1.6 A shared (5 A supply) | Isolators, hub, cooler: about 0.48 A planned, about 1.03 A worst | About 0.57 A worst case | possible with a stated change | RPI |
| Each 2107 isolated side | 100 mA (about 95 mA usable) | See USB and isolation | Unknown for the gateway | possible with a stated change | ADA |
| Command station J201 | 5 A, 24 V jack | B2 5000 mA trip, PROG 250 mA, logic | Negative at B2's full trip | possible with a stated change (MAX_CURRENT) | LCSC C381116; CS |
| Booster J201 | 5 A, 24 V jack | A1 5000 mA + A2 5000 mA + logic | About -5 A | possible with a stated change (MAX_CURRENT 2250 mA or less) | LCSC C381116; CS |
| GST40A12 (oval) | 12 V 3.34 A, 40 W | 4 nodes: 24 W typical, 48 W worst (about 2.18 A at 5 V per node worst, estimates) | -8 W worst | possible with a stated change | GST; TW:244-253 |
| Node logic buck | OKI-78SR 1.2 A derated | Mega and MCP2515 0.2 A, lamps 0.16 A, coils 0.21 A, IR 0.06 A, R1SX up to 40 mA quiescent plus up to about 0.09 A dominant | About 0.44 A | possible | OKI; TW:245-250 |
| Node servo rail | None chosen | About 1 A stall (estimate) | n/a | not possible | TW:246 |
| Node reader rail | Per-node buck or one 2 A central (two designs) | 3 x 120 to 150 mA per box; 12 readers about 1.8 A | About 10 % central | possible with a stated change | RFID:22; OL:54 |
| R1SX to ISO1042 VCC2 | R1SX unregulated 200 mA | 2.8 to 4.1 mA idle, 73.4 mA dominant | Output up to about 5.75 V against 5.5 V | possible with a stated change | R1SX; ISO1042 |
| Rev H 24 V input | F1 3 A | Buck about 0.7 A input (est.) plus motor (not chosen) | About 2.3 A for the motor | possible with a stated change | PR160 BOM:20; LMR |
| Rev H 5 V | LMR51430 3 A | LED chain up to 2.5 A allowed, FLOW panel about 1.1 A (est.), Zero, fan, buffer | About -0.9 A at the allowance | possible with a stated change | PR189 main.py:62-89; LMR |
| BOS-1 perfboard | Outlet supply 1 A or more | About 0.5 A (est.) | About 0.5 A | possible | PR189 pcb_v1/README.md:30 |
| Hut 0 | psu_mega 7.5 to 9 V (not chosen) | Mega, shield, Grove reader (current not published), BD20 V+ | Not summed | unverified | arduino-mega-2560.toml:25-28; grove-rfid-125khz.toml:64-68 |
| RailSync input | R115 62.5 mW, TLP2361 10 mA abs max | 0.12 to 0.23 W, 10.5 to 14.5 mA at 12 to 16 V | Over rating | possible with a stated change | KC; TLP; LCSC C106235 |
| CSB1-side detectors | No 5 V source | Three 6N137 | n/a | not possible | KC; optocoupler-6n137.toml:21 |
| 8874 | Own supply (not in any BOM) | Tracks C and D | n/a | possible with a stated change | MS |
| GFCI | None chosen | Leakage at 120 V not registered (GST40A alone about 0.38 mA by scaling) | About 4 mA per device | possible with a stated change | GST; SR:228 |
| Full-size node 12 V | Not planned | 12 turnout nodes: 72 W typical, 144 W worst | n/a | possible with a stated change | TW:252 |
| Full-size district bus | Booster at the enclosure, 5 A trip | 41 m of 14 AWG: 17.7 A short current at 12 V, 10 A needed | About 0.52 ohm left for rail and feeders | possible with a stated change | cirkitt-designer.md:537 |
| E-stop loop | Not designed | About 112 m of conductor: 5.9 ohm on 22 AWG | Trivial | possible with a stated change | FS:574-582 |

### Findings

Severity: SAFETY (can hurt a person or start motion unasked), MAJOR (the link or path cannot be made, or a decision cannot be met, without a change), MINOR (record or detail).

**PA-1 (SAFETY) A stop that cuts a CSB1's DC input does not latch; track power can return on release.** Four paths restore power. The command-station ESP32 and CH340C run from isolator VBUS through D204 into the AMS1117 (diode-OR with D203), so after a DC cut they either stay up with stored speeds or brown out and reset on 100 mA (Wi-Fi TX averages 239 mA). The DRV8874 disables below VM 4.2 to 4.5 V and resumes by itself when VM returns, and with IMODE grounded it retries every 2 ms on over-current. CS 5.6.6 treats a fault as ALERT then OVERLOAD and calls setPower(ALERT) 40 ms later, before an EX-RAIL ONOVERLOAD handler can run. The booster re-powers A1 and A2 on RailSync. The only drafted stop is one mushroom in one CSB1 lead. Sources: KC power.kicad_sch (D203, D204, U202); ESP32 Tables 14, 16; DRV 7.3.4.1 and Table 6; CS MotorDriver.cpp:566-581, :651-665, EXRAIL2.cpp:142-147; POWER:57-61; SR:44. Affects: D-441, D-509, D-518, P5-2, P5-3, Q-164 (PQ-104). Action: owner question PAQ-1; USB-A to USB-C lead with VBUS open so every DC cut is a full reboot into AUTOSTART POWEROFF (main kitt/ex-csb1/myAutomation.ino:206-208); a latching relay or contactor with DC-rated contacts in both CSB1 leads and a separate manual reset; a CommandStation build with no automatic retry after overload; bench test of release with USB connected, after the D-451 conditions.

**PA-2 (SAFETY) The booster can draw about 10 A through a jack rated 5 A.** J201 is XKB DC-005-5A-2.0 (5 A, 24 V). CS 5.6.6 EXCSB1 trips each output at 5000 mA; KITT's MAX_CURRENT is commented out and there is no booster config. MAX_CURRENT is one value applied per output, so 2250 mA or less keeps A1 plus A2 plus logic under 5 A. The command station needs a value that keeps B2 plus PROG plus logic under 5 A. ex-csb1.toml gives v_max 25 V against the jack's 24 V. Sources: LCSC C381116; CS MotorDrivers.h:109-111, MotorDriver.cpp:197-201; main kitt/ex-csb1/myConfig.h:27-28; main hardware/parts/ex-csb1.toml:22, :30. Affects: D-440, P5-19, P5-111. Action: write the booster config.h (BOOSTER_INPUT 32, Wi-Fi off, MAX_CURRENT); set the command station's MAX_CURRENT; size both supplies above the sum and at 24 V or less.

**PA-3 (SAFETY) The keep-alive cannot cut the servo or the lamp rail, and the servo has no supply.** The ordered 2N7000 is 200 mA continuous and N-channel: it cannot switch about 1 A of stall current or a 5 V rail on the high side from a 5 V gate. No servo regulator or timer part is chosen. A hung Mega leaves the servo powered. Sources: N7K; OL:16, :59; BOM:28, :33; SR:193 (P5-10), :249 (P5-25), :743 (P5-121). Affects: D-397 (2), D-329 layer 4, Q-165 (PQ-121), every turnout node. Action: servo buck per node; logic-level P-MOSFET or integrated load switch rated well above stall, off with no pulse; timer supply stated; 12 V to regulator to switch to load; readback on D28.

**PA-4 (SAFETY) Cutting motor power at a Rev H removes holding torque and does not reach the D-511 safe state.** J2 opens VM, which D-509 asks for. The wall lift's T8 8 mm lead screw is not self-locking and its power-off hold is untested; the elevator holds only with the driver enabled on a GT2 belt; the fridge barrel's back-stroke torque (0.92 N.m) is above its holding torque (0.59 N.m). The unloader plates do not open on power loss: about 3.3 N stays on a hand, opened by hand at about 3.7 N (riley316 model estimates). Sources: PR160 board.py:83-88, README.md:20; PR189 main.py:92-94, :128; #173 body risk 5 and comment 7937913418; #172 comment 2026-12-20; SR:279 (P5-38); DEC D-482, D-511. Affects: ES1, ES2, Q-177, D-509, D-511. Action: owner question PAQ-5; test each vertical axis with a full can and VM removed before any motor run.

**PA-5 (SAFETY) The elevator moves by itself at every power-up.** The PR #189 firmware homes downward when the cart is not at the bottom and STOP is not held. Releasing the master e-stop, or any supply return, starts motion with no reset by a person. Sources: PR189 firmware/beer_elevator/main.py:662-670, PI_PROTOCOL.md:28; DEC D-509. Affects: every Rev H machine using this firmware. Action: no motion after power-up until an explicit RESET, in the Rev H firmware before any motor run.

**PA-6 (SAFETY, report now under D-530) A Rev H J5 serial lead fits the motor connector J3.** J3 (B1 B2 A1 A2) and J5 (VISO, GND_ISO, TXO, RXI) are the same JST B4B-XH-A part (BOM row 22 'J3,J5'). A J5 lead in J3 puts the TMC2209 phase outputs (up to 24 V) onto the adapter, whose GND and VCC are the hub and Pi 0 V and 5 V, with no barrier. The order is placed (D-530). Sources: PR160 pcb/BOM_RevH_full.csv row 22, pcb/board.py:169-173, :281-285. Affects: every Rev H link, the Pi and hubs, D-333, D-530, Q-176. Action: owner question PAQ-7.

**PA-7 (SAFETY) A USB-C lead from a Rev H controller to the Pi or a hub bypasses the ISO7742.** The Zero's 5V pin is its USB-C VBUS with no diode, fed by the board's 24 V buck through D2 and JP1; the USB ground is the 24 V return. Plugging the Zero into a hub port back-feeds about 4.6 V into the host and joins grounds. At full size the station hub H2 sits beside the boards. Sources: WZ (P15 pin 18 on VBUS); PR160 README.md:37-41; DEC D-333. Action: label the ports; no spare hub port within reach of a Rev H; bench programming only with 24 V off or through an isolator.

**PA-8 (SAFETY) The elevator bottom limit cannot also drive the D-506 cut-out relay.** IN1 is NC to ground and reads 'at bottom' on a broken wire; D-506 needs the relay open on a broken wire or failed relay. All five elevator inputs are used. Sources: PR189 main.py:38, :57, :131; DEC D-506. Action: a second pole or second switch wired straight to the relay, energising it only with the cart proven at the bottom; relay with DC contacts rated above the district short (6 to 10 A).

**PA-9 (SAFETY) Break-beam sensors read 'clear' on a broken wire or a dead receiver.** The Adafruit 2167 receiver is open collector, LOW when broken; with the Rev H pull-up a cut wire reads HIGH, the same as intact. D-511 (3) needs the clear proof to read not clear on a broken wire. Sources: A2167; PR160 board.py:196; DEC D-511. Affects: unloader can and hand sensing, gondola top and pickup beams, any hatch beam of the same type. Action: no bare break-beam for a clear signal; a firmware test that switches the emitter off and expects 'broken', or a sensor whose healthy clear state is an active level.

**PA-10 (SAFETY) The unloader-to-gondola handoff has no hardwired permissive.** The unloader needs 8 inputs on a 5-input board and the wall-lift board has one spare, so 'gondola at top and empty' reaches the unloader only through the Pi over two J5 links. With the Pi silent or a port swapped (P5-101), a can could roll over the wall-side plate with no gondola under it. Sources: #173 comment 7931187866; PR160 board.py:143-145; SR:83-85 (step 2). Action: a second contact of the top switch into an unloader input once inputs are reallocated (PA-28), or a mechanical stop that blocks roll-off unless the gondola is present.

**PA-11 (SAFETY) Radios on safety controllers are off only by firmware.** Both CSB1 ship in Wi-Fi AP mode; KITT's config turns Wi-Fi off only once copied as config.h; no booster config exists. Every Rev H and BOS-1 ESP32-S3 has an on-module radio that only firmware keeps off (D-344). Sources: DCC-EX EX-CSB1 guide; CS config.example.h:86, :328; main kitt/ex-csb1/myConfig.h:20-22; WZ. Affects: Q-162 (PQ-105, PQ-106), P5-111, D-344. Action: write both CSB1 configs; a check of the radio state on each shipped board before first power (H3).

**PA-12 (SAFETY) The whole-fridge plan cuts air ports in a cabinet whose tubing and refrigerant are unknown.** riley316 now plans a whole small compressor fridge with two air ports and a fan. Cabinet walls can contain condenser or refrigerant tubing, and the refrigerant may be R600a; model and rating plate are not stated. Sources: #173 comment 7936992884 item 8; #172 comment 2026-12-21; DEC D-377, D-437. Action: state the model and refrigerant in #172; check port positions against the tubing; keep sparking parts out of the cold space if R600a.

**PA-13 (SAFETY, applies only if KQ-1 picks a matrix driver) A MAX7219 or MAX7221 is not dark when its controller fails.** It has no reset pin and keeps the last aspect while V+ is above about 2 V; a display-test write lights every lamp. D-397 (2) and D-320 are met only by switching its V+ from the keep-alive with a rated high-side switch and a bleed, which is not designed. Sources: IK:51-55; SR:1162-1166. Affects: Q-165 (KQ-1). Action: Ron's advice stands: keep the TBD62083APG.

**PA-14 (MAJOR) The isolator board is not the chip the records name, and no barrier rating is read.** Adafruit's schematic and DigiKey show ADuM4160 (data) plus ADuM5000 (isoPower), not the ADuM3160 at 2,500 V rms in SR:41 and :157. The SMT revision of 2023 has not been inspected. Each board has SW1 (speed, must be full speed for every KITT device), an LED on the 100 mA side, most likely a Micro-B upstream socket, and PIN tied to VDD2 so a downstream unplug may not look like a disconnect. Sources: ADA ('Adafruit USB Isolator.sch' U1, U2, SW1, D1, R5, PIN); ADU Table 10; digikey 2107/6238004. Affects: D-327, D-400 (3), D-503, D-520, Q-160, P5-24. Action: read the ADuM4160 and ADuM5000 datasheets; inspect a received board; set SW1; list the leads; correct SR:41 and :157; silence detection for every isolated link (D-001).

**PA-15 (MAJOR) Nine to twelve USB devices for four Pi ports; the 5 A supply is required.** Plan: three isolators direct (command station and gateway on different controllers), one self-powered hub of 7 or more ports for the rest. The owned hub has 4 ports and an unknown supply. A bus-powered hub or a 3 A supply does not work (L-6, L-8). Putting isolators behind a hub joins no isolated grounds (their upstream sides are all in [P]); the concern is common-cause loss (P5-152). Sources: RPI; usb-hub-genesys-0610.toml:5, :12; I159:13-16; SR:871. Affects: P5-101, P5-152, D-401, Q-161. Action: buy a self-powered hub that does not back-feed VBUS; 27 W supply; booster flashed from a PC.

**PA-16 (MAJOR) At full size the machine and BOS-1 links are longer than one USB segment.** By track route from a print-area enclosure: loading 9.4 m, unloading 10.9 m, hatch 1 8.6 m, hatch 2 7.7 m. Adapters must sit at the boards with short J5 leads, with a station hub H2 fed through an active repeater (about four hub tiers), or the enclosure moves, or the stations go on a station bus. H2 extends the Pi domain into the stations beside 24 V and DCC wiring. Sources: FS:109, :385-400, :749-771; ADU (isolator counts as a hub); main docs/full-size-layout.md:251-253. Affects: Q-168, Q-170 item 18, D-501, D-503, Q-167 (PQ-114). Action: owner question PAQ-6.

**PA-17 (MAJOR) The turnout readers share the CAN controller's SPI bus.** A reader or lead fault on MISO, SCK or MOSI silences CAN (P5-118, against D-409 (3)). The MCP2515 drives SO to 5 V into idle reader MISO lines at 3.3 V behind 100 ohm (about 11 mA clamp each, computed; PN532 pin tolerance UNVERIFIED). Reader MISO high of about 3.3 V meets the AVR VIH of 3.0 to 3.15 V by 0.15 to 0.3 V on roadbed leads. A new V3 ships in HSU mode; the clone boards are unchecked. Sources: TW:225, :234-235; PN3 p.3, p.5; AVR p.355; MCP DC table. Affects: D-409, D-410, Q-165 (PQ-110), P5-118, P5-120. Action: owner question PAQ-3.

**PA-18 (MAJOR) The KS0006 shield's power wiring is drawn wrong.** With the jumper removed the shield terminal feeds only the digital-side V pins, so the drawn logic entry ('shield power header') has no documented path to the Mega 5 V rail, and the switched servo rail becomes the V pin on every digital header (receivers, contacts, chip selects). The TSSP4038 pin order is OUT, GND, VS, so its lead map must be stated; on a 6 V servo rail VS would reach its 6.0 V maximum. Sources: KS6; TSSP; TW:204, :216-222, :245. Affects: P5-49, every node. Action: logic 5 V on a Mega 5V pin, drawn; servo rail alone on the shield terminal; receivers and pull-ups on logic 5 V; inspect a KS0006 for the headers that bring out D14 to D19, D50 to D53 and the Mega power pins.

**PA-19 (MAJOR) D31 shares its node with the route relay gate.** A firmware OUTPUT LOW on D31 energises the route relay, and the route relay follows the reverse reed alone. Sources: TW:58-63, :237; SR:263 (P5-30), :842 (P5-147). Action: separate the sense input from the gate node (diode and resistor or a buffer); set and reset the route relay from both contacts.

**PA-20 (MAJOR) The node's isolated CAN supply can over-volt the ISO1042.** R1SX-0505 is unregulated and specified only from 10 % load; its envelope reaches +15 % (5.75 V) there and nothing is given below. The ISO1042 idles at 2.8 to 4.1 mA (about 2 % load) against a 5.5 V recommended maximum and 6 V absolute maximum. The R1SX (1 kVDC 1 s) also sets the node-to-island barrier. Sources: R1SX tolerance envelope and protections; ISO1042 p.5, p.9. Affects: D-397 (3), P5-24, P5-48, the route c adapter. Action: about 20 mA preload, a clamp or an LDO, or a regulated isolated supply; bench check; record the R1SX rating in the barrier table or use R1SX-0505/H (3 kVDC).

**PA-21 (MAJOR) The order list cannot build a turnout node.** Missing: 6N137, its 1 k 1 W resistor, 1N4148, 0.1 uF and an output pull-up (330 ohm to 4 k); the route-coil P-MOSFET; contact pull-ups and capacitors; the MCP2515 RESET RC; servo and reader regulators; fuses; a rated keep-alive switch and timer; a per-beam gate part; reader buffers if SPI stays; an RJ45 breakout or terminals; the GST40A C13 cord. Sources: OL:9-64; BOM:20-50; TW:147, :262; MCP section 9. Action: add the lines after the PAQ answers.

**PA-22 (MAJOR) The 12 V node supply is undersized and its fusing is undefined.** GST40A12: 40 W against 48 W worst for four nodes, inside the 105 to 150 % hiccup band, so all four nodes cycle together. OVP latches until re-plugged. Strip fuses have no rating; the OKI has no reverse-polarity protection and Murata asks for a 2 A fast-blow input fuse. Full size: 144 W worst for 12 nodes. Sources: GST; OKI; TW:200-203, :252-253; SR:220 (P5-17), :222 (P5-18). Action: 60 W or more (or one 40 W per two nodes) on the oval; zone supplies at full size; a 2 A fast-blow per node input; C13 cord; correct TW row 1 ('moulded plug').

**PA-23 (MAJOR) The CSB1 track terminals take 16 to 28 AWG and B2's terminal must take three loads.** The drawn 14 AWG bus does not fit. With no dedicated MAIN output, B2's pole also feeds the RailSync pair and the B2 detector tap, and a B2 short drops A1 and A2 after 100 ms. Sources: main hardware/parts/ex-csb1.toml:31, :50-58; TW:226; CS Sniffer.cpp; SR:766 (P5-127). Action: 16 or 18 AWG pigtail from the pluggable plug to a terminal block; PAQ-2.

**PA-24 (MAJOR) The booster's RailSync input is overdriven at the planned track voltage.** R115 (1 k, 0402, 62.5 mW) conducts both half-cycles: 0.12 W at 12 V, 0.20 W at 15 V, 0.23 W at 16 V. LED current 10.5 to 14.5 mA against 10 mA absolute maximum continuous and 2 to 6 mA recommended. Phase depends on which wire lands on pin 1 or 2 and is not recorded. Sources: KC (R115, D106, U104, J110); TLP; LCSC C106235. Affects: D-412, D-440, P5-143. Action: external series resistor at J110 (about 1.8 k, 0.25 W at 15 V gives about 4.8 mA, computed); bench check R115 temperature; record the wiring; D-412 rule 6 phase check.

**PA-25 (MAJOR) The 8874 shield, route c on Serial2 and direct district detectors cannot all be fitted.** The shield takes every free header GPIO (IO16 is track D power, IO17 its fault). Its alternate jumpers land on D5 (no ESP32 net) or D1 (the Pi link). It needs its own floating supply at 26 V or less (CSB1 cannot feed its VM). A route c adapter needs its own floating supply and level translation both ways if it is 5 V (ESP32 VOH 2.64 V min against AVR VIH 3.0 V), plus a CSB1 build with the Serial2 command port. Sources: CS MotorDrivers.h:114-118; MS (J201, J203, JP103, JP106); KC (J108 pad 8, J204); ESP32 Table 15; RC:79-84. Affects: Q-163 (PQ-103), Q-164 (PQ-111), P5-127. Action: owner question PAQ-2.

**PA-26 (MAJOR) The command-station district detectors have no supply and no designed read path.** 6N137 needs 4.5 to 5.5 V; the CSB1 offers 3.3 V on its connectors and +5V only on barrel power. Without the shield, IO4, IO13, IO18 or IO26 can read them (not IO12 or IO5, strap pins); with the shield only a 3.3 V I2C expander remains, and a raw poll cannot count edges. Sources: optocoupler-6n137.toml:21, :74; KC; ESP32 section 4; SR:267 (P5-32), :648-650 (P5-108). Affects: D-440. Action: floating 5 V supply, 3.3 V pull-ups, BOM lines, an edge-counting read path.

**PA-27 (MAJOR) In BOOST mode a hung booster CPU keeps amplifying RailSync.** IO32 is routed through the GPIO matrix to the output signal pin; the CPU only switches power. If the booster CPU hangs, whatever arrives on RailSync, including a steady level from a hung command station, reaches A1 and A2. Sources: CS TrackManager.cpp:229-236, Sniffer.cpp:121-140, EXRAIL2.cpp:1572-1587. Affects: P5-5, P5-109, P5-110. Action: an independent hardware cut of the booster output (the master relay of PA-1) and a check that the booster watchdog drops power.

**PA-28 (MAJOR) The unloader cannot be connected to one Rev H.** 6 lever switches and 2 beam pairs need 8 inputs; the board has 5 (6 with JP3 re-bridged). The earlier I2C sensor cannot connect at all (no header, no free GPIO, filtered inputs). D-511 (4) also asks for a 'not home' second contact into a CSB1 or node input, and none is designed. Sources: #173 comments 7898522714, 7931187866; PR160 board.py:143-145, :175-198; DEC D-511. Affects: #173, D-530 board count. Action: an input-by-input allocation over the unloader and wall-lift boards, or a further board; digital sensors only.

**PA-29 (MAJOR) The only written J5 pinout is Rev G and would damage a Rev H isolator.** PR #189's PI_PROTOCOL.md and main.py give J5 as GND, TX, RX, STOP to Pi header GPIO17 (against D-267). On Rev H that lead puts the far-end GND on VISO and an idle-high TX on GND_ISO: about -3.3 V on VCC2 against a -0.5 V limit. The same adapter class is wired with VCC connected on J5 and not connected on BOS-1. Sources: PR189 firmware/beer_elevator/PI_PROTOCOL.md:5-21, main.py:44; ISO7742 5.1; PR189 firmware/bos1/BOS1_PROTOCOL.md:11. Affects: Q-161 (PQ-102), P5-102. Action: a Rev H J5 table (VISO to adapter VCC, GND_ISO to GND, TXO to adapter RX, RXI from adapter TX) replacing the Rev G table before any lead is made; labelled leads.

**PA-30 (MAJOR) Rev H e-stop wiring needs two isolated contacts per board and a relay per station.** Each board needs an NC contact in J2 (motor current, 24 V, inrush into the discharged C1) and an isolated contact in J6 (each J6 is fed from its own board's 3V3, so J6 inputs cannot share a loop). J6 runs at about 0.66 mA at 3.3 V, below many silver contact blocks' reliable level. The firmware cannot see J2 open. ES2 alone needs four contacts. README:20 ('J2 is not the stop circuit') contradicts D-509. Sources: PR160 board.py:71-93, :200-208, README.md:20; JST; SR:283 (P5-40); FS:574-583. Affects: D-509, D-518. Action: one relay per station (de-energised = stop) with isolated contacts into each J2 and J6; gold-clad or low-level contacts for J6; update the README.

**PA-31 (MAJOR) Rev H VIN has no bulk capacitor ahead of J2.** C1 (470 uF) sits on VM behind J2; VIN has 2 x 4.7 uF plus 100 nF. A live-plugged supply, or J2 run out to a distant e-stop, can ring toward the LMR51430's 38 V absolute maximum; not measured. Sources: PR160 board.py:70-110, BOM_RevH_full.csv:2-3, :20; LMR 7.1. Action: switch the 24 V supply on its mains side; scope VIN at hot-plug; bulk capacitance or a TVS at VIN in a later revision if needed.

**PA-32 (MAJOR) The Rev H 5 V buck cannot supply the elevator LED plan.** The LMR51430 is 3 A (main.py:85 says 3.2 A). The firmware caps only the GP7 chain (up to about 2500 mA); the FLOW panel (about 1.1 A, est.) has no output assigned. Sources: PR189 main.py:62-89, :147; #173 comment 7937913418 item D; LMR 7.3. Action: one cap over every LED output, or a separate 5 V LED supply with a common ground; correct main.py:85.

**PA-33 (MAJOR) BOS-1 board v1 cannot be fitted and cannot run behind its isolator.** Its controller socket rows are mirrored against Waveshare's top view, so the Zero's VBUS lands on the GP43 net. It also takes about 0.5 A through the Zero's USB-C, against 100 mA on the isolated side. The perfboard in use is correct. Sources: PR189 pcb_v1/bos1_station_v1.kicad_pcb (J1, J2), pcb_v1/README.md:21-30; WZ; ADA; DEC D-311. Action: swap J1 and J2 before ordering; give v1.2 its own supply for the whole board, or a charger in the Zero's USB-C with data through J5 behind the isolator.

**PA-34 (MAJOR) Each hatch needs its own controller board, and Rev H cannot take the CAN command option.** Rev H has one TMC2209 socket and no CAN or free GPIO. The delivery basis option 'one board for both hatches' cannot drive two independent motors. D-530's 10 boards cover six machines. Sources: PR160 board.py:147-173; DBOD:275, :412; DEC D-502, D-530. Affects: Q-155. Action: one Rev H per hatch if the Pi path is chosen; another controller if the CAN path is chosen.

**PA-35 (MAJOR) The station heights do not agree.** riley316 gives rail top about 2642 mm and ceiling 2740 mm (98 mm free against 118 mm needed); that matches the 2.64 m figure assumed on #159, not the drawings. The study gives about 316 mm from a 2300 mm rail to the 2616 mm soffits, but about 216 mm at hatch 1 under the grid 8 beam, against 220 mm needed for the door. Sources: #173 comment 7936992884 items 4, 5; #159 comments; FS:47, :59, :90-91, :412-414, :609-611; DEC D-523. Action: site measurement (study items 2, 12, 19).

**PA-36 (MAJOR) The unloader and wall lift are fixed to a wall the study treats as the suite separation.** The #173 BOM uses wood screws and 2020 brackets into the wall; the study asks for floor-standing frames with no fixing through it. Sources: #173 comment 7931187866; FS:52-56, :298-303, :385-388. Affects: Q-173. Action: floor frame holding the 193 to 205 mm track offset, restrained per the structural engineer.

**PA-37 (MAJOR) The whole-fridge plan changes the fridge control basis.** D-437's conditions and the #153 plan assume the board switches the compressor. A fridge used as sold runs on its own thermostat; what the relay box switches and what the box temperature probe controls are not stated. Sources: #153 comment 7900534264; #173 comment 7936992884 item 8; DEC D-437. Action: riley316 states the control scheme on #172.

**PA-38 (MAJOR) No cable route into the wellness room exists.** ES5 (D-518), both hatch motors and their sensors need cables into a room whose walls take no new openings other than the two hatches (L19). Cables cannot run through a moving leaf. Sources: FS:55-60, :214, :574-582, :767; DEC D-518. Action: owner question PAQ-8.

**PA-39 (MAJOR) At full size, readers in blocks with no turnout are metres from any turnout Mega.** For example P2 to J2 is about 7.6 m of track with no turnout; the arrival loop is about 40 ft. Sources: FS:749-771; SR:772 (P5-130); DEC D-409. Affects: Q-167 (PQ-112). Action: reader or block nodes on CAN; the 65 m chain allows about 39 nodes.

**PA-40 (MAJOR) The full-size 12 V distribution and district plan do not exist.** 12 turnout nodes take 72 W typical and 144 W worst before block and reader nodes. A 41 m district on 14 AWG passes the quarter-test margin on wire alone at the 5 A configured trip, with about 0.52 ohm left; the figure must be redone at the chosen voltage and MAX_CURRENT. Sources: TW:252; main docs/cirkitt-designer.md:247-249, :537; main hardware/wiring/kitt-system.toml:415. Affects: D-528, Q-171, Q-175. Action: zone 12 V supplies; a district and booster plan with Cirkitt's quarter-test prediction including rail resistance.

**PA-41 (MAJOR) GFCI coverage is not designed.** No device is chosen; D-451 requires GFCI on the full layout; supplies sit on one circuit (N17, breaker not read) in several rooms at 2400 mm; no leakage register at 120 V (P5-21); plug-ins at 2400 mm need a ladder for the monthly test. Sources: FS:143-152, :614-636; SR:152-153, :228; GST. Affects: Q-129, Q-172, Q-174 (L7). Action: a GFCI per receptacle group, a 120 V leakage register, the fridge on its own floor-level GFCI circuit, N17 split per the electrician.

**PA-42 (MAJOR) The track reaches the Pi through one unrated barrier, and the CAN path through three unrated or weak ones.** Wheels join the two track domains, so a primary-to-output fault in either CSB1 supply reaches the Pi through 2107 #1 alone. The node path is 6N137 or BD20 or frog relay contacts, then ISO1042 in parallel with R1SX (1 kVDC), then the SH-C30G (no rating), then 2107 #2. None is in the P5-24 barrier table with a rating. Sources: KC (J201 pin 2, J114 shell on GND); TLP; R1SX; SHC; G2R. Affects: D-327, D-440, P5-24, P5-27. Action: read the 2107 chip ratings; choose certified floating CSB1 supplies; record every barrier with its rating.

**PA-43 (MAJOR) Hut 0's supply choice decides its isolator load, and its BD20s and Grove reader are not budgeted.** psu_mega into the barrel at 7.5 to 9 V keeps the isolator near no load; the 5V-pin option parallels VISO; a psu_mega failure drops the hut 0 loads onto 100 mA. At 12 V the LD1117S50 overheats (repo derivation). BD20 transformers are unrated. The Grove reader's current is not published. Sources: arduino-mega-2560.toml:25-28; inventory.toml:270-303; grove-rfid-125khz.toml:23, :64-68; nce-bd20.toml:12-15. Affects: D-408, PQ-115. Action: psu_mega 7.5 to 9 V on the barrel; measure the Grove reader; P5-24 entry for BD20.

**PA-44 (MAJOR) The CAN gateway's maker data is incomplete.** No USB current or isolation rating; terminal order given two ways; terminator switching not described; a 1 m USB cable supplied, which fixes it within about 1 m of its isolator. Sources: SHC; CG:31, :45-46, :128-131. Action: measure draw in both modes; read the silkscreen; one terminator at that end of the chain.

**PA-45 (MAJOR) A Nano node cannot take the D-409 readers.** The Nano pin map uses 18 of 18 pins; its one UART is the USB one; three readers fit only through an I2C multiplexer on the lamp and relay bus, which breaks D-409 (3). Sources: NN:14-16, :30-46; RFID:22, :28; DEC D-395, D-408, D-409. Action: owner question PAQ-4.

**PA-46 (MAJOR) The RS-485 station bus option collides with the CAN jacks and BOS-1's logic level.** PR #122 names Cat5e pairs, not pins; under T568 the RS-485 ground lands on CAN_H/CAN_L or CAN_GND of the same jack type, which would stop the CAN chain and could join a non-isolated ground to the island. MAX485 needs 5 V and its RO high exceeds the ESP32-S3 VIH maximum. Sources: PR #122:249-251, :264-267; S971 section 4; M485; S3 Table 5-4. Affects: Q-167 (PQ-114), D-501 (3), D-503, P5-129. Action: pin-numbered pinout on a connector that cannot mate with the CAN chain; 3.3 V transceiver; isolated adapter at the Pi.

**PA-47 (MAJOR, Nano option only) The PCA9685 OE gate needs a strong pull-up at the board end.** The Adafruit 815 has R7 10 k from OE to ground. For OE high the pull-up must be 4.3 k or less per board, at the board end, so a broken OE wire reads high (dark). Sources: main hardware/parts/adafruit-pca9685-815.toml:15, :19-20; Adafruit 815 pinouts page. Affects: D-397 (2), D-395.

**PA-48 (MAJOR) Four links on the Map of links were not audited by any area.** DCC to decoders (decoder current against the proposed MAX_CURRENT, gap bridging, speed memory CV122); the hut 0 I2C bus to the PCA9685 bar and EPICAC (pins, pull-ups, OE); the Grove 125 kHz reader (connector, level, current); the camera stream (a camera on a moving train implies a radio, against D-344). Sources: SR:510-540; grove-rfid-125khz.toml; main deploy/systemd/system/kitt-camera.service:2. Action: a follow-up audit of these four links before their hardware is bought.

**PA-49 (MINOR) Unplugging a device behind an isolator may not look like a disconnect.** PIN is tied to VDD2 on the 2107, so the upstream pull-up stays while the isolator is powered. With the VBUS-open lead, a CSB1 DC cut behaves the same. Sources: ADA; ADU Table 10; SR:514, :523. Action: silence detection on every isolated link (D-001).

**PA-50 (MINOR) GP43 on Rev H is both the TMC2209 UART and the boot output.** Boot text reaches PDN_UART at every reset (EN held off). In standalone mode GP43 idles high into PDN_UART, and whether that lowers standstill current is UNVERIFIED (bears on PA-4). Phase current is set by each module's Vref trimmer because the firmware never writes the UART. Sources: PR160 board.py:163-165; PR189 main.py:45; WZ (R6 499 R); BTT. Action: read the TMC2209 PDN_UART section; set Vref at 1.2 A or less per module.

**PA-51 (MINOR) Rev H has one sensor power pin, open as made.** Only J24 (IN4) has VSENS, set by JP2, which is an open solder jumper. A second beam pair takes 5 V from J7, J8 or J9 pin 1. Sources: PR160 board.py:176-193. Action: build note for JP2 and the beam harness.

**PA-52 (MINOR) The CAN cable plant is described three ways.** TW row 9 leaves pins 4, 5, 7, 8 open (S-9.7.1.1 section 4 asks for pass-through); main docs/om/full-layout.md:93-95 puts CAN on pins 4/5 (P5-129); the gateway end can get two terminators (40 ohm); MCP2515 bit timing is not recorded against S-9.7.1.1 5.1; a listen-only gateway does not acknowledge, so bring-up with one active node fails. Sources: S971; TN971; TW:209, :211; CG:131; SR:299, :770. Action: one pinout with pass-through; one terminator per end and the 60 ohm check; bit timing recorded; bring-up with two active nodes.

**PA-53 (MINOR) The M.2 HAT+ and the Pi's total 5 A are not settled.** D-401 adds the official M.2 HAT+ on a stacking header; D-267 is written for board links. Whether the HAT takes header 5V and what the reused SSD draws are not read. Sources: RPI M.2 HAT+ page; DEC D-267, D-401. Action: record Ron's reading of D-267; read the SSD rating.

**PA-54 (MINOR) Frog relay rating differs between the BOM and the order list.** BOM line 8 lists G2R-2 DC5 (5 A); TW row 19 says rated for a 5 A short; the DRV8874 trip is 6 A minimum, 10 A typical. The order list's G2R-1-E DC5 (16 A at 30 VDC resistive) fits. Sources: BOM:27; OL:15; G2R; TW:219. Action: bring the BOM and TW row 19 into line.

**PA-55 (MINOR) The reader 5 V supply exists in two designs.** A per-node buck (TW) or one central 2 A regulator off the 12 V supply (RFID, OL), which has about 10 % margin and runs a 5 V bus between boxes. Sources: TW:136, :224; RFID:22; OL:54. Action: one reader buck per node, 0.6 A or more.

**PA-56 (MINOR) The Pi is earthed only through the display cord, if at all.** The 27 W supply has a two-pin plug; a 3-prong display earths the Pi through HDMI. A GFCI sees mains leakage, not a low-voltage fault from a 24 V or track supply. Sources: RPI 27 W page; SR:26-27, :165-166. Action: record the display cord (H6) and the Ethernet connection.

**PA-57 (MINOR) Flashing a turnout Mega by USB back-feeds the node 5 V rail.** D-439 unplugs 12 V, DCC tap, frog feed and CAN, but the logic buck output stays on the 5V pin, so USB VBUS feeds the OKI output, which is not meant to sink reverse current. Sources: DEC D-439; OKI note 7; arduino-mega-2560.toml:27-28. Action: add 'unplug the node 5 V link' to the procedure.

**PA-58 (MINOR) The 8874 current-sense factor disagrees between DCC-EX sources.** MS README gives 1.24 for a 3.3 V IOREF; CS uses 1.52 for tracks C and D. Sources: MS README; CS MotorDrivers.h:117-118. Action: bench check with a known load before relying on C or D.

**PA-59 (MINOR) CSB1 header records need correcting.** ex-csb1.toml:24 says the header map is not listed (now mapped in csb1-pins.svg); J113 pins 7 and 8 are the Pi UART (opposite of Uno naming); J108 pin 5 +5V is dead on USB-only power; J108 pin 8 VIN connects to nothing; v_max 25 V should be 24 V. Sources: KC; main hardware/parts/ex-csb1.toml:22-30. Action: update the part file.

**PA-60 (MINOR) The repo's hardware model does not show the decided system.** kitt-system.toml shows one CSB1, the hut 0 Mega powered from the Pi's USB, direct Pi links with no isolators, hub, gateway or J5 adapters, and a placeholder e-stop in a 12 V line. inventory.toml keeps the dropped track lift (D-524). parts.csv has two lines. Main's elevator, fridge and lift controller drafts use pins that do not exist on the ESP32-S3. Sources: main hardware/wiring/kitt-system.toml:53-61, :138, :368-392, :476-486; main hardware/wiring/inventory.toml:219-231, :676-723; main hardware/bom/parts.csv; main firmware/elevator_controller/elevator_controller.ino:13-21. Action: update Cirkitt's model to D-327, D-333, D-400, D-440, D-503 and D-520 before Cirkitt checks are relied on.

### Unverified items

Each item was not read from the maker or not measured. Checks marked "bench" need power, which waits for the D-451 conditions and a yes for each power-on.

| Item | Check needed |
|---|---|
| U-1 ADuM4160 and ADuM5000 isolation ratings; ADuM5000 input current at load (about 290 mA at 100 mA out is from a search summary); ADuM5000 tolerance of being back-driven | Read both Analog Devices datasheets (analog.com did not answer during the audit) |
| U-2 Parts on the 2023 SMT revision of the Adafruit 2107 (same chips, SW1 present, upstream connector type) | Inspect a received board |
| U-3 Whether a device unplugged behind an isolator shows as a disconnect | Bench |
| U-4 SH-C30G USB current (listen-only and normal), terminal pin order, terminator switch, isolation rating, listen-only support in its firmware | Measure with a USB meter; read the silkscreen; `ip -details link show can0` on receipt |
| U-5 CSB1 CH340C supply pin (derived from symbol placement only) | Trace pin 16 in EX-CSB1.kicad_sch |
| U-6 CSB1 behaviour on isolator power after a DC cut, with Wi-Fi on and off | Bench |
| U-7 Shipped CSB1 revision (RevB files read; repo also has RevC-Proto), J204 fitted or not, barrel jack sleeve fit (6.2 mm outer contact listed) | Inspect both boards |
| U-8 Replacement CSB1 firmware version and Wi-Fi state (H3) | Read the banner and config on receipt |
| U-9 R115 package and rating on the shipped booster | Inspect; bench temperature at track voltage |
| U-10 TMC2209 register reset on VM loss; effect of PDN_UART held high in standalone mode | Read the TMC2209 datasheet rev 1.09 (power supply, GSTAT, PDN_UART) |
| U-11 Rev H Gerbers against board.kicad_pcb; F1 land pattern (452 part on a 451/453 footprint) | Compare in PCBWay's viewer; assembler confirms (PR160 README:65-67) |
| U-12 Rev H VIN overshoot at hot-plug; Rev H 5 V draw of Zero and fan | Bench (scope; meter) |
| U-13 Power-off hold of the elevator, wall lift and fridge barrel with a full can | Test with 24 V removed under rated load |
| U-14 Unloader residual force with power cut (riley316 model: 3.3 N, opened at 3.7 N) | Measure |
| U-15 Pi: socket to RP1 controller mapping; behaviour above 1.6 A; Active Cooler and SSD draw; whether the M.2 HAT+ takes header 5V | `lsusb -t` with a known device per socket; USB load meter; M.2 HAT+ product brief; SSD label |
| U-16 Certification marks of the 27 W supply and the old CanaKit unit; old unit model | Read labels or Raspberry Pi conformity documents |
| U-17 Hub model, supply and VBUS back-feed | Meter on upstream VBUS with the Pi unplugged and the hub supply on |
| U-18 USB 2.0 passive segment limit (about 5 m) and the 5-hub tier limit | Read the USB 2.0 specification (the ECN fetch returned 403) |
| U-19 USB-to-serial adapter model, chip, serial number, VCC pin current | Choose the part; `udevadm info` on receipt |
| U-20 KS0002 regulator part, USB-VIN switch-over, USB chip as delivered, I2C pull-ups | Inspect the board or probe VBUS with 5 V on the 5V pin |
| U-21 KS0006 headers that bring out D14 to D19, D50 to D53 and the Mega power pins (pinout only as an image) | Inspect a board |
| U-22 PN532 clone boards: 100 ohm series resistors, level shifter, switch; MISO high level at VCC 5 V; current while polling; PN532 pin injection limit | Inspect and measure the first boards; read NXP PN532_C1 absolute maximum table |
| U-23 TBD62083APG pinout, input pull-down value, VIN(ON) (Toshiba PDF was refused) | Read the Toshiba datasheet from another source |
| U-24 R1SX-0505 output at 2 to 4 mA load | Bench |
| U-25 MCP2515 crystal pull with 22 pF; whether the MCP2515 library blocks on a dead bus | Abracon ABL datasheet; library source |
| U-26 Wurth 615008144221 shield and 1 A pass-through | Read the datasheet electrical section |
| U-27 ISO1042 slew rate against the NMRA 4 V/us recommendation | ISO1042 switching characteristics |
| U-28 BD20 sense hole size; response to a DC pulse on the loop-back wire; hold time | Measure a BD20; bench (P5-29) |
| U-29 Servo model and stall current; reader current | Bench |
| U-30 Track voltage (P5-19), and so the 6N137 and RailSync currents; which maker's 6N137 is bought | Owner and supply choice |
| U-31 G2R-1-E inductive DC rating; 2N7000 drop at 106 mA (5.3 ohm is specified at 75 mA) | Omron datasheet; bench |
| U-32 Fridge model, refrigerant, cabinet tubing; relay box model, trigger current and rating | riley316 states them on #172 |
| U-33 Rail height on site; hatch 1 haunch depth; coffer heights | Site measurement (study items 2, 12, 19) |
| U-34 N17 breaker size; whether any K receptacle or the test-track outlet is GFCI today | Panel schedule E3.0/E1.4; test on site |
| U-35 Every plug-in supply: model, mark, class, floating output, leakage at 120 V | Choose each part and read its datasheet |
| U-36 E-stop contact blocks: low-level rating (Schneider ZBE102 figure is from a search summary), DC rating, inrush | Choose the part and read its datasheet |
| U-37 Nano A000005: whether USB 5 V is diode-isolated from the 5V pin | Read the Nano schematic |
| U-38 ESP32-S3-Zero spare GPIO for an RS-485 DE/RE line | Waveshare pinout image |
| U-39 Map links not audited: DCC to decoders, hut 0 I2C, Grove 125 kHz reader, camera stream | Follow-up audit (PA-48) |
| U-40 HDMI length to a TV on W2 | Measure the route once the TV and enclosure positions are set |
| U-41 Claims resting on repo derivations only: Mega T1 switch-over at about 6.6 V and LD1117S50 dissipation; BD20 terminal data; 6N137 limits; PN532 0x24 and 150 mA; Cat5e 0.5 A per conductor | Read the Arduino Rev3 schematic, ST LD1117, NCE BD20 manual, onsemi and Vishay 6N137, NXP PN532, TIA or Belden data |

### Questions for the owner

Asked only where a recorded decision or open card is physically impossible as drawn or needs a choice. Each offers 'Wait for stakeholder report' (D-526): that answer is recorded as deferred to the D-525 report, the item goes into the report as an open question with these options (D-533), and Ron's work continues without it.

#### PAQ-1 How the track power stop latches (D-441, D-509; Q-164 PQ-104)

As drawn, cutting a CSB1's DC input does not keep track power off on release (PA-1).

- (a) Relay stop, VBUS-open USB lead, KITT firmware build. How: the master e-stop and the TRACK POWER STOP de-energise a latching relay or contactor with a DC-rated contact in each CSB1 J201 lead, reset by a separate manual button; the command station's USB lead has VBUS open, so every cut reboots the CSB1 into AUTOSTART POWEROFF; the booster stays off because the command station sends no DCC; a KITT build of CommandStation-EX does not retry after an overload. Pros: deterministic; meets D-441's release condition and its no-auto-retry rule. Cons: a custom firmware build to keep up with DCC-EX releases; the command station drops off the Pi's USB at every stop; relay and contact ratings to choose. Effect on the rest: KITT services treat every stop as link loss (D-001); bench test P5-2 after the D-451 conditions.
- (b) Relay stop and VBUS-open lead, stock firmware. How: as (a) without the firmware change. Pros: no custom firmware. Cons: an overload still re-energises the track 40 ms later and the DRV8874 retries every 2 ms; D-441's no-auto-retry rule is not met. Effect: D-441 would need amending for overloads.
- (c) Cut the rail feeds instead of the DC input. How: relay contacts in the track outputs. Pros: CSB1 stays on USB. Cons: DCC returns with stored speeds on release, against D-441. Effect: P5-3 risk remains.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### PAQ-2 RailSync source and the command station's spare pins (PQ-111, PQ-103; Q-163, Q-164)

The 8874 shield, route c on the command station's Serial2 and direct district detector inputs cannot all be fitted (PA-25).

- (a) 8874 as a dedicated RailSync output (PQ-111 (a)). How: shield stacked on the command station, its track C feeds the booster's J110; its own floating supply at 26 V or less. Pros: meets D-412's dedicated output; a B2 short no longer drops A1 and A2. Cons: a third supply; every free header pin used, so route c needs another path and the district detectors need an I2C expander with an edge-counting read; the shield covers the CSB1's J110, J111 and barrel jack positions. Effect: route c (PQ-103) has no physical path on this board.
- (b) RailSync from B2's terminal through a terminal block. How: B2's pigtail lands on a block that also feeds the bus, the RailSync pair and the B2 tap. Pros: no extra hardware; ten free header pins remain for route c (IO16, IO17) and three detectors. Cons: D-412's dedicated output is not met; a B2 fault stops all three districts after 100 ms (it stops the oval rather than running it unchecked). Effect: PA-24 resistor still needed.
- (c) Wait for stakeholder report.

Ron's advice: (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40).

#### PAQ-3 Where the turnout readers connect (PQ-110, D-409; Q-165) and full-size readers (PQ-112; Q-167)

As drawn, readers share the CAN controller's SPI bus (PA-17); at full size many readers are metres from any turnout Mega (PA-39).

- (a) HSU on Serial1 to Serial3, and reader or block nodes on CAN at full size. How: each of three readers on its own Mega UART (level-shifted 5 V TTL per Elechouse); readers in blocks with no turnout get their own CAN node of the same design. Pros: CAN no longer depends on reader leads; no level margin issue; V3 boards ship set to HSU. Cons: no spare UART left on a turnout Mega (no RS-485 there); an HSU driver to write; more CAN nodes at full size. Effect: D22 to D24 freed; P5-118 and P5-120 closed by design.
- (b) SPI with a tri-state buffer per reader. How: each reader's MISO through a buffer enabled by its chip select, CS pull-ups, SPI at 1 MHz or less. Pros: existing SPI library. Cons: more parts; readers still share the CAN controller's clock and MOSI; level margin remains. Effect: P5-118 reduced, not removed.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### PAQ-4 Turnout controller: Mega or Nano (D-408 working assumption, D-395)

A Nano node cannot take the D-409 readers within D-409 (3) (PA-45).

- (a) Confirm the Mega. Pros: pins for every function and readers on HSU (49 of 68). Cons: larger board and box. Effect: D-408 becomes final.
- (b) Nano with separate reader controllers on CAN. Pros: smaller turnout board. Cons: about three more nodes per turnout area, each with an isolated CAN interface and supply; reverses D-409 and D-410 (readers on the turnout controller). Effect: CAN node count and BOM grow.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### PAQ-5 Machine safe state when the e-stop cuts motor power (D-509 with D-511 and D-482; Q-177)

Cutting VM removes holding torque on the lifts and does not open the unloader plates (PA-4).

- (a) Passive safe states. How: a spring or weight that opens the unloader plates with no power; a brake, self-locking stage or counterweight on the elevator, wall lift and fridge barrel; each proven with 24 V removed under rated load before any motor run. Pros: D-509 and D-511 are both met. Cons: mechanical redesign on #173 and #172; time. Effect: Q-177 is answered by the mechanism.
- (b) Accept the software time limit (Q-177) and amend D-511 (2). How: plates close for at most about 2.5 s; on power cut about 3.3 N stays, opened by hand at about 3.7 N (model estimates). Pros: no redesign. Cons: D-482 says a power cut alone is not enough; figures not measured; lifts still need a hold test. Effect: D-511 amended.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### PAQ-6 Full-size machine links and the control enclosure position (Q-170 item 18, Q-168; D-501, D-503, PQ-114)

From a print-area enclosure the stations are 7.7 to 10.9 m away by route, beyond one USB segment (PA-16).

- (a) Enclosure in the print area, station hub H2. How: J5 adapters and the BOS-1 isolator at the stations on a self-powered hub H2, fed from H1 through an active USB repeater; short J5 leads. Pros: keeps D-333 and D-503 links as decided. Cons: H2 extends the Pi domain into the stations; one hub loss stops every machine (P5-152); the hatches are not within 5 m of H2. Effect: a station receptacle for H2; hatch links need their own plan.
- (b) Move the control enclosure to the pool table room. How: Pi, CSB1 boards and boosters near the stations. Pros: short USB runs. Cons: longer track feeds and links to the other end of the layout; TV and keyboard positions change. Effect: district and booster plan (PA-40) redone.
- (c) Station bus on Cat5e (RS-485 or CAN) for the machines and BOS. How: one isolated adapter at the Pi; a transceiver at each station (not designed). Pros: made for distance; one barrier point. Cons: new hardware and firmware at every station; Rev H has no transceiver header; pinout must not mate with the CAN chain (PA-46). Effect: PQ-114 answered.
- (d) Wait for stakeholder report.

Ron's advice: decide the enclosure position first; with the print area, (a) for the first full-size runs and (c) as the long-term path under PQ-114.

#### PAQ-7 Rev H J3 and J5 share one connector part (D-530, Q-176)

A J5 lead fits the motor connector J3 and would put motor output onto the Pi side (PA-6). The 10-board order is placed.

- (a) Change J5 on this order if PCBWay has not started. How: riley316 asks PCBWay; J5 becomes a connector a 4-pin XH lead cannot enter. Pros: removes the hazard at the board. Cons: footprint change, re-quote, delay. Effect: J5 leads made to the new part.
- (b) Keep the boards as ordered and control the leads. How: colour and labels on both leads, a cover over J3 once the motor lead is fitted, and a check of each lead before power. Pros: no delay. Cons: relies on people every time a lead is moved. Effect: commissioning step added.
- (c) As (b), plus the station hub behind one USB isolator. How: every J5 adapter gets a second barrier. Pros: a mis-plugged lead no longer reaches the Pi. Cons: a hub behind an isolator at full speed is untested (UNVERIFIED); one more hub tier; one more part. Effect: USB tier count rises by one.
- (d) Wait for stakeholder report.

Ron's advice: (a) if the order can still be changed; otherwise (c).

#### PAQ-8 Cable route into the wellness room (L19, D-518, R-wall-hatch)

ES5 and the hatch devices need cables into a room that takes no new openings except the two hatches (PA-38).

- (a) Through the fixed frame of each hatch. How: a gland or channel in the frame, not the moving slab; hatch boards outside the room. Pros: no new opening. Cons: the frame design must take it; leads near the slab. Effect: R-wall-hatch includes the route.
- (b) A separate sealed sleeve. How: a new penetration accepted by the coordinating registered professional. Pros: clean routing. Cons: a new opening; L19 amendment; seal review. Effect: L19 changes.
- (c) No device inside the room. How: ES5 moved outside; only motor and sensor leads through the hatch frames. Pros: fewer cables. Cons: changes D-518's ES5 position. Effect: D-518 amended.
- (d) Wait for stakeholder report.

Ron's advice: (a).

## Turnout node power and wiring, and the RFID approach (Phase 5, owner work list item J)

Added by Ron XVI at 08:00 UTC 2026-12-22 (01:00 Vancouver, UTC-7) from workflow wf_983fccb3-503 (five area reviews, each with an adversarial check; whole-node sums and a completeness critic; writer), read in full by Ron before adding. Text unchanged below this note.

Re-base, 2026-12-22. The section was written at coordination 7439cb3. Since then the owner recorded D-550 to D-555. Those that bear on it:

- D-550: the open questions below are answered by the owner on 2026-12-22 (Vancouver) and go into the final draft of the D-525 report.
- D-547 (Q-167): the RFID bench lot first; JQ-11 asks only to widen it (an anti-metal tag pack and the car-height and metal tests). PQ-112 (full-layout readers) waits for the report; JQ-10 is its advice.
- D-539 (Q-183) already defers JQ-9, JQ-10, JQ-17 and JQ-18 to the report, and D-541 (7) defers JQ-6; they are not asked again before the report.
- D-555 (Q-166 PQ-119 (c)): a clock on each node switches its street lamps. On this pin map the Mega's I2C pins D20 and D21 are free (with 10 kohm pull-ups on the reference board), so a real-time clock module on them is physically possible; the module, its address, its 5 V current and how each clock is set are UNVERIFIED and go into the node drawing.
- D-553 (Q-162): radios off on every layout board; the turnout nodes as drawn have no radio.
- D-554 (Q-185): the full-size wellness route is a reversing section with an auto-reverser; its district and reverser are full-size work, not part of this oval section.
- Owner cards raised from this section: Q-187 (JQ-1 to JQ-3, node power), Q-188 (JQ-4, JQ-5, JQ-7, JQ-8, track side), Q-189 (JQ-11 to JQ-16, readers and CAN).

Basis: owner work list item J (handoff/owner-work-list-2026-12-20.md:74), which asks for a thorough evaluation of the preliminary turnout node power and wiring diagram (D-417, decisions.md:214) and of the RFID approach (D-410, decisions.md:207). It covers four Arduino Mega 2560 turnout nodes, T1 to T4, on the test oval under the D-408 working assumption (decisions.md:205). The test is D-527 (decisions.md:324): a solution counts only if it is physically possible across the whole system. This section also contains the D-539 work for the stakeholder report (decisions.md:336): Nano against Mega, cost, and one controller per turnout against one per pair. Date 2026-12-22. This is a paper review only. Nothing was bought, built, powered, edited in the repository, committed or posted (D-215, decisions.md:85, as amended by D-451, decisions.md:248).

Method: five area reviews (node power; track side; CAN bus and pins; RFID; Nano and D-539). Each was followed by an adversarial check that re-read the sources and the maker data. Every correction from the checks is applied below, and refuted claims are listed under "Refuted in checking". Whole-node sums (pins, current, links end to end) and a completeness critic followed.

Sources:
- Main at 030fe21 (C:/Users/matt/Ron/KITT-cirkitt, read with git show and git grep only): hardware/parts/arduino-mega-2560.toml, optocoupler-6n137.toml, nce-bd20.toml; docs/om/installation.md, docs/om/full-layout.md, docs/hardware-reference.md, docs/full-size-layout.md; kitt/layouts/oval-4x8 (README.md, occupancy.toml, track-plan.svg, block_signals.toml); services/pi_services/occupancy.py.
- Coordination branch as read at 7439cb3: review/turnout-wiring-preliminary-2026-12-21/turnout-wiring.html (TW below), review/node-tc-bom-4-turnouts-2026-12-21.md (BOM), review/test-track-order-list-2026-12-21.md (OL), review/rfid-bom-test-oval-2026-12-21.md, review/nano-node-lamps-i2c-can-2026-12-21.md (NN), review/can-pi-gateway-2026-12-21.md, review/dcc-feed-to-nodes-2026-12-21.md, review/q033-failsafe-2026-12-20.md, review/turnout-interlock-2026-12-21.md, review/rfid-13mhz-2026-12-20.md, review/physical-audit/mega-node-pinmap.svg, system-review.md (Power and protection step 1, Communications step 2, item K, and the physical connections audit PA-1 to PA-60), decisions.md and questions.md. Decision line numbers are at 7439cb3; the file has grown since some earlier citations, so the ids govern.
- Diagram version: D-417 and the owner work list name version 5; the work list notes a copy at version 8; the folder README names version 9 on claude.ai (review/turnout-wiring-preliminary-2026-12-21/README.md:11). This review used the coordination copy. The RFID check compared the live page and found the same reader rows (row 24, D22 to D24, 0.45 A reader rail, 0.5 m SPI open point).
- Maker data read on 2026-12-22: MEAN WELL GST40A-SPEC and GST60A-SPEC (both 2026-04-03); Murata OKI-78SR-W36 MDC_OKI-78SR-W36.C01 (farnell.com/datasheets/1790439.pdf); Omron G2R (nonprod.docs.rs-online.com/0c96/0900766b81404903.pdf); onsemi 2N7000 (as read in the audit); TI ISO1042 SLLSF09F; TI DRV8874 SLVSF66A; RECOM R1SX REV 7/2023; Toshiba TBD62083A series 2026-05-13; NXP PN532/C1 Rev. 3.6 (doc 115436) and AN10609_3 Rev. 1.2; Elechouse PN532 V3 user guide and schematic NFC_EASY_SHIELD_V2.1; Atmel ATmega2560 datasheet 2549Q-AVR-02/2014; Microchip megaAVR 0-series DS40002016B; Renesas RA4M1 R01DS0355EJ0100; Arduino A000005, ABX00028 and ABX00142 manuals; ArduinoCore-avr boards.txt; ArduinoCore-megaavr nona4809 variant; arduino-libraries/Servo (avr, megaavr, renesas); Keyestudio KS0006 page; Olimex RFID1356-STI-25MM-MIFARE page; Kadee HO coupler height handout; wiringfordcc.com/switches_peco.htm; DigiKey.ca product pages.

Severity: SAFETY (can hurt a person, damage equipment or let a train or turnout move unasked), MAJOR (the link or path cannot be made, or a decision cannot be met, without a change), MINOR (record or detail). Money is in CAD before tax and shipping. Finding ids J-1 onward and question ids JQ-1 onward are provisional; area ids (POWER-, TRACK-, BUS-, RFID-, NANO-) are given for traceability to the scratch results.

### Summary

What is possible as drawn. The CAN physical layer works on the oval: about 5 to 7 m of Cat5e at 125 kbit/s with no stubs, ISO1042 levels matching the MCP2515 at 5 V, and the interrupts on D2 and D3 free and separate. The drawn pin map uses 34 pins with none assigned twice by function, and 21 digital pins are free. The 18 AWG radial 12 V feeds drop about 0.15 V. Feeding the Mega at its 5V pin from a buck is sound. The TBD62083APG lamp drivers have no supply pin and an internal input pull-down, so lamps are dark when a Mega pin floats. An unpowered ISO1042 releases the CAN chain. The Omron G2R-1-E is adequate as the frog relay (D-541 (7)) under a switching rule.

What is not possible as drawn. The 40 W GST40A12 on the BOM and order list cannot supply the four-node worst case of about 58.7 W; it would sit in its hiccup band. The 2N7000 keep-alive switch cannot switch the servo stall or the lamp rail (PA-3). The PN532 readers cannot share the MCP2515's SPI bus: reader MISO high is 2.7 to 3.4 V against a Mega input threshold of 3.0 to 3.15 V, and the 5 V chip selects push clamp current into each reader's 3.3 V pads all the time. The frog feed is drawn as one wire; it needs a red detected feed and a black feed. A Mega per pair of turnouts and any Nano per pair do not fit. A classic Nano cannot take the readers.

What is unsafe as drawn and must change before power. A Peco Electrofrog as supplied feeds its frog through the blades, so the relay dead-frog fail-safe of D-395 and D-397 does not work and a reed or blade disagreement shorts through the relay contacts (J-3). A dead frog can hide a stalled vehicle from the BD20 (J-4). The keep-alive has no switch that can be built (J-1). The Mega's stock brown-out level of 2.7 V lets it run out of specification while the servo rail is live (J-2). The turnout passive safe state with node power removed holds only with the Peco spring kept, the Electrofrog isolated and the keep-alive failing off (J-5). The CAN link has no written spec and no unique node id, so one turnout's "lined" can stand for another's (J-6). The block names B1 and B2 match the command station's district names, one of which is the programming track, and the booster districts retry a short every 2 ms with no latch (J-7).

What needs a change but is otherwise sound. Three 5 V bucks per node (logic, switched accessory, readers); a G2R-2 DC5 keep-alive relay on the accessory buck; two 12 V supplies with two nodes each; keyed connectors that cannot be swapped, with reverse-polarity protection; 5 V-side fuses or PTCs; readers on HSU (Serial1 to Serial3, at most three per Mega) with a pull-up on each Mega RX; one CAN pinout (S-9.7.1.1) with a correction to main's O&M colour rule; a preload on the R1SX; D31 separated from the route relay gate; pull-ups on D3 and D53; the MCP2515 reset RC; the point contacts mounted on the tie-bar side of the servo linkage; staggered reader positions; reader nodes on CAN for full-size blocks with no turnout.

What is unverified. The owned shield is not identified (KS0006 is a candidate only), so every header statement rests on the candidate. The SG90 stall current, the clone PN532 boards, the Peco SL-E88 and SL-E89 underside and spring, the read range at real car height with metal behind the tag, fuse selectivity against the supply hiccup, the R1SX output at 2 % load, and all currents that have to be measured. The IR foul beams, signal lamps and node box were not checked by any area (Gaps).

Counts: 49 findings, of which 9 SAFETY (2 apply only if a Nano or a pair controller is chosen), 25 MAJOR and 15 MINOR. 18 owner questions.

### Pin map

Usable pins: 68 (D2 to D53 and A0 to A15; D0 and D1 stay reserved for the USB bridge and bench flashing, D-439, decisions.md:236). Recount from TW:233-242: 31 digital pins (D2, D3, D7 to D10, D22 to D24, D30, D31, D34 to D53) and 3 analog pins (A0 to A2), 34 in all. The drawing's "about 19 digital free" should read 21.

Node pin map with every change in this section applied (readers on HSU):

| Pin | Use | Source | Status |
|---|---|---|---|
| D0, D1 | Bridge to the USB chip through 1 kohm | mega-node-pinmap.svg | Reserved for bench flashing (D-439) |
| D2 (INT4) | MCP2515 INT | TW:234 | Drawn |
| D3 (INT5) | 6N137 VO, DCC (NmraDcc) | TW:233 | Drawn. Needs a 330 ohm to 4 kohm pull-up to logic 5 V (main hardware/parts/optocoupler-6n137.toml:12); none drawn (J-22) |
| D4, D5 | BD20 loop-back outputs (D-378), wire through the BD20 hole | audit proposal | Proposal. A current transformer passes no DC, so the pin must toggle (Gaps G4) |
| D6 | Servo power gate, if JQ-2 (a) is chosen | this review | New proposal |
| D7 | Keep-alive pulse | TW:241 | Drawn |
| D8 | Frog-enable, through a 2N7000 | TW:238 | Drawn |
| D9 (OC2B) | Servo signal (Servo library on Timer5) | TW:236 | Drawn. D9 is a Timer2 output: the D10 carrier setup must leave COM2B1:0 = 0 (J-22) |
| D10 (OC2A) | 38 kHz carrier, Timer2 CTC | TW:239 | Drawn |
| D11, D12 | Reader resets 1 and 2 (RSTPD_N is on the J1 pads only, J-46) | this review | Optional; interface stage UNVERIFIED |
| D13 | Free (on-board L LED) | svg | Free |
| D14 to D19 | Serial3, Serial2, Serial1 for readers 3, 2, 1 on HSU; 4.7 kohm pull-up on each Mega RX | J-15 | Proposal. D18 and D19 are also INT3 and INT2; do not attach interrupts there. Shield header for these pins UNVERIFIED (G1) |
| D20, D21 | Free (10 kohm pull-ups on the reference board) | svg | Free |
| D22 to D24 | Reader chip selects (SPI option) | TW:235 | Freed under HSU. If SPI is kept: 10 kohm pull-ups and a 5 V tri-state buffer per reader (J-14) |
| D25 to D27 | Per-beam emitter enables (P5-113, SAFETY) | audit proposal | Proposal; gate part not chosen (G5) |
| D28 | Keep-alive readback | audit proposal | Proposal. Senses the accessory rail; add about 10 kohm in series for rails that come up out of order |
| D29 | Reader reset 3 | this review | Optional |
| D30 | Normal contact | TW:237 | Drawn. Add about 1 kohm series and a clamp (J-40) |
| D31 | Reverse contact | TW:237 | Drawn. Used twice electrically: the same node is the route relay P-MOSFET gate (PA-19). Separate them and drive the route relay through the P5-30 latch (J-22, G3) |
| D32, D33 | BD20 LOGIC inputs (10 kohm pull-up, 0.47 uF) | audit, PQ-115 | Proposal; depends on D-541 (6), open |
| D34 to D36 | TSSP4038 outputs | TW:239 | Drawn. VS from logic 5 V, never from a shield V pin |
| D37 to D49, A0 to A2 | 16 lamp inputs to 2 x TBD62083APG | TW:240 | Drawn. D44 to D46 are plain outputs (Timer5 taken by Servo). Internal input pull-down confirmed (J-44) |
| D50 to D52 | SPI, MCP2515 only | TW:234 | Drawn. Not shared once readers are on HSU. Also the ICSP lines used for the BOD fuse (G10) |
| D53 | MCP2515 CS | TW:234 | Drawn. Add a 10 kohm pull-up; set as OUTPUT first in setup() (J-42) |
| A3 to A7, A12 to A15 | Free | svg | Free |
| A8 to A11 | Node id straps (P5-106) | audit proposal | Proposal (J-6) |
| 5V pin | Logic 5 V in, from buck 1 | J-11 | Must not enter through the shield terminal (PA-18) |
| VIN, barrel | Unused | | KS0002 regulator not identified (P-15) |

| Configuration | Pins used of 68 |
|---|---|
| Audit proposals (system-review.md:1565) | 49 |
| Plus the servo power gate (JQ-2 (a)) | 50 |
| Plus three reader resets (optional) | 53 |
| Free with all of the above | 15 (D13, D20, D21, A3 to A7, A12 to A15, and D22 to D24 freed) |

Pins and buses used twice: D31 (contact sense and route relay gate; fix required); D9 and D10 (both Timer2 outputs; setup rule required); D50 to D52 (shared with the readers only if SPI readers are kept, which is not possible as drawn; also the ICSP lines); the shield's digital-side V pins (all on the switched servo rail with the jumper removed, so any header used for a logic part leaves its V pin unconnected). Nothing else is used twice. Item K's MAX7219 is not adopted (system-review.md:1137) and adds no pins.

### Current budget

Built from the corrected area values. A figure not from a maker datasheet says so.

Logic rail (OKI-78SR-5/1.5 number 1; 1.5 A rated, 1.2 A BOM derating):

| Load | A | Basis |
|---|---|---|
| KS0002 Mega | 0.10 | Estimate; not published |
| MCP2515 | 0.010 | Maximum (MCP DS20001801J, via P-17) |
| ISO1042 VCC1 | 0.0035 | Maximum (SLLSF09F) |
| R1SX input: 40 mA quiescent max, 73.4 mA dominant max, about 20 mA preload (J-21) | 0.15 | Estimate; efficiency curve not read |
| 6N137 and pull-up | 0.02 | Estimate |
| 3 x TSSP4038 | 0.003 | Estimate |
| 3 IR emitters | 0.06 | Estimate (about 20 mA each) |
| Route relay coil, G2R-1-E DC5 | 0.106 | Omron |
| Keep-alive relay coil, G2R-2 DC5 | 0.106 | Taken equal to the G2R-1-E coil; read the G2R-2 row |
| Keep-alive timer | 0.005 | Part not chosen |
| BD20 loop-back while testing (2 x 5 V / 330 ohm) | 0.03 | Computed |
| Pull-ups, lamp driver inputs, HSU pull-ups | 0.01 | Estimate |
| Logic total | about 0.60 | 50 % of 1.2 A |

The Mega 5V pin sees only the board and the loads its own pins source, about 0.15 A against Arduino's 0.8 A (main hardware/parts/arduino-mega-2560.toml:12), provided the other logic parts take 5 V by their own wire.

Accessory rail (OKI number 2, switched by the keep-alive relay):

| Load | A | Basis |
|---|---|---|
| Servo stall | 1.0 | Estimate. One secondary source gives 0.55 A; TowerPro publishes nothing |
| 16 lamps | 0.16 | All lit; about 0.08 A in normal aspects |
| Frog-enable coil | 0.106 | Omron |
| Accessory total | 1.27 | |

Against 1.5 A rated this is acceptable as a brief stall (OKI note 3: RMS current within the derating curve). It is over the 1.2 A continuous derating if the servo stalls at rest. JQ-2 (a) removes the standing stall.

Reader rail (OKI number 3): 3 x 0.181 A = 0.54 A (NXP ITVDD maximum 150 mA plus IDVDD 25 mA and IAVDD 6 mA typical; NXP gives no maximum for the last two). With Elechouse's 120 mA maximum per board: 0.36 A. Typical: 0.27 A. This assumes all three fields on at once, which D-409 (1) does not allow as decided (JQ-13); under alternate fields it is about 0.25 A.

| Per node | 5 V | At 12 V |
|---|---|---|
| Worst | 0.60 + 1.27 + 0.54 = 2.41 A, 12.1 W | 14.2 W at an assumed 85 % buck efficiency (curve not read), plus about 0.5 W in a reverse-polarity Schottky (J-12): about 14.7 W, 1.22 A |
| Typical | about 0.9 A (logic 0.41, accessory 0.2, readers 0.27) | about 5 W |

The worst case is 61 % of a 2 A fast-blow fuse; an 18 AWG pair over 3 m drops about 0.15 V; the OKI input range is 7 to 36 V.

| Four nodes (T1 to T4) | Rating | Load | Result |
|---|---|---|---|
| Typical | | about 20 W | |
| Worst | | about 58.7 W, 4.9 A at 12 V (about 54 W with Elechouse reader figures) | |
| GST40A12 as ordered (BOM:43, OL:21) | 40 W, 3.34 A | 147 % | Inside the 105 to 150 % hiccup band: not possible |
| One GST60A12 | 60 W, 5 A | 98 % | Below the 63 W start of hiccup with no margin; derating at 120 VAC not read |
| Two GST40A12, two nodes each | 40 W each | 29.4 W each, 73 % | Possible |

The barrel-to-screw adapter must be rated at least 3.34 A (GST40A12) or 5 A (GST60A12); no rating is on any list.

Full size (no 12 V plan exists, PA-40): 20 nodes built as turnout nodes is about 294 W worst and 100 W typical. 12 turnout nodes (D-528) plus 8 reader-only nodes (PA-39; about 0.3 A logic plus 0.54 A readers, about 5.2 W at 12 V) is about 218 W worst. At 80 % loading a GST60A12 takes 3 turnout nodes and a GST40A12 takes 2, so about 5 to 7 GST60A12 or about 10 GST40A12, each with fused radial feeds. PA-40's 144 W used 12 W per node; on this budget 12 turnout nodes take about 176 W.

Other ratings checked: R1SX about 0.094 A out against 200 mA; largest Mega pin loads D4 and D5 at 15 mA against 20 mA; TBD62083APG outputs 10 mA per lamp against 500 mA; G2R-1-E frog contacts 16 A at 30 VDC against the 5 A firmware trip and 6 to 10 A DRV8874 retry pulses; G2R-2 keep-alive contact 5 A against 1.27 A.

### Findings

**J-1 (SAFETY) Keep-alive switching: no switch that can be built is specified; a G2R-2 DC5 relay on a dedicated accessory buck works.** (POWER-2, PA-3)
Finding. PA-3 stands: the 2N7000 (200 mA continuous, N-channel) cannot switch the servo stall (about 1 A) and cannot high-side switch the 5 V lamp rail from a 5 V gate. As drawn the keep-alive sits on 12 V with 5 V loads after it and no regulator between (P5-25), and its timer supply is not stated. A form that can be built from datasheet values: one dedicated 5 V accessory buck per node feeding only the servo V+, the lamp rail common and the frog-enable coil; one Omron G2R-2 DC5 contact (both poles in parallel if wanted) in series with that buck's output; the relay coil (5 V, about 106 mA) on the logic rail, switched low side by a 2N7000 from the keep-alive timer. The G2R-1-E is not suitable here: Omron gives a minimum permissible load of 100 mA at 5 VDC for the 16 A G2R-1-E and 10 mA for the G2R-2. When the relay closes, the accessory rail draws only servo idle current (lamps off at reset, frog-enable held off by D8), which is below 100 mA. The G2R-2 (5 A at 30 VDC, already named at BOM:27) fits 1.27 A with margin. The 2N7000 RDS(on) is 5.3 ohm maximum at VGS 4.5 V, giving about 0.56 V at 106 mA and about 4.4 V on the coil, above the 3.5 V must-operate; this needs a CMOS timer with a near-rail output, because a bipolar 555-class output sits well below 5 V when high (UNVERIFIED, no 555 datasheet read) and the 2N7000 has no RDS(on) figure below 4.5 V. The relay opens when the timer output, the timer supply or the logic rail is lost, so servo, lamps and frog-enable fail off together (D-397 (2), D-329 layer 4). When the relay first applies V+, an analogue SG90 can jerk or run toward an arbitrary position if no pulse or a wrong pulse is present (TowerPro publishes nothing; UNVERIFIED). D-204 requires nothing to move at power-up. A welded contact or a MOSFET failed short defeats layer 4 (q033 residual risk 2).
Evidence. system-review.md:1632 (PA-3), :1358 (P-27 G2R), :1360 (P-29), :193 (P5-10), :249 (P5-25), :743 (P5-121); Omron G2R datasheet (RS copy above) ratings and minimum-load table; onsemi 2N7000 via L-54 (system-review.md:1484); TW:137, :185, :206 (row 6), :247-248; OL:15-16, :59; BOM:27-28; review/q033-failsafe-2026-12-20.md:32-35; decisions.md:74 (D-204), :194 (D-397), :350 (D-329).
Physical check. Not possible as ordered (2N7000). Possible with a stated change (G2R-2 DC5 on a dedicated accessory buck, CMOS timer).
Action. Redraw the node power path: 12 V to the accessory buck, then the keep-alive relay contact, then the servo V+, lamp common and frog-enable coil; 12 V to the logic buck for the Mega, CAN, opto, IR, contacts, route relay coil, timer and keep-alive coil. Specify the timer (Gaps G2): CMOS output, edge-triggered so D7 stuck high or low drops the relay, supplied from the logic rail, off when unpowered, undervoltage cut-off near 4.5 V (J-2). Correct BOM line 9 and OL line 9. Add one G2R-2 DC5 per set and its coil row to the budget. Firmware order at start: write the pulse for the end sensed by D30 and D31, attach, then pulse the keep-alive so V+ arrives last (P5-121). Bench tests before installation: D7 stopped high and low, timer supply removed, logic buck removed, contact bridged, relay closure with the linkage fitted at each end.

**J-2 (SAFETY) Brown-out: the Mega's stock BOD is 2.7 V and the OKI has no undervoltage lockout, so the Mega can run out of specification while the switched rails are live.** (POWER-4)

Citation note (Ron XVII, 2026-12-22, from the part sheets in `review/part-sheets-item-j/`): Murata's current OKI-78SR datasheet is C07, which does not print the "Start-Up Voltage NA" and "Undervoltage Shutdown NA" rows cited here from C01; C07 refers to an undervoltage shutdown voltage without printing a threshold. "No lockout" stays the conservative reading until Murata gives the threshold (UNVERIFIED).
Finding. The Arduino core sets the Mega extended fuse to 0xFD, BOD 2.7 V. The ATmega2560 is specified at 0 to 16 MHz only from 4.5 to 5.5 V (verified). The OKI has no undervoltage shutdown and no start-up threshold, so the logic rail follows a decaying 12 V down slowly: on GST hiccup (J-10), a mains dip longer than the 15 ms hold-up, a sagging feed or a logic buck overload. Between about 4.5 V and 2.7 V the Mega runs out of specification, while the accessory buck on its own input can stay at 5 V and the keep-alive can stay closed if it sees pulses. Wrong code in that window could pulse D7, drive D8 high or send servo pulses (D-204). This is plausible and has not been demonstrated. The ISO1042 goes recessive below its VCC2 threshold, so CAN reports stop, but nothing in the turnout path stops. Atmel's Table 31-6 note 1 says devices are production tested down to VBOT with BODLEVEL 100 (4.1 / 4.3 / 4.5 V) at 16 MHz, which guarantees a reset before correct operation is lost. Fuse 0xFC alone therefore closes the window; a supervisor IC is an alternative. The fuse needs ISP; the bootloader cannot write fuses. A spare Mega running ArduinoISP into the target's ICSP header can do it with parts already owned.
Evidence. ArduinoCore-avr boards.txt (mega.menu.cpu.atmega2560.bootloader.extended_fuses=0xFD, line 313); Atmel 2549Q-AVR-02/2014 p.1 ('ATmega2560/ATmega2561: 0 - 16MHz @ 4.5V - 5.5V') and Table 31-6 p.361 with note 1; OKI MDC_OKI-78SR-W36.C01 p.3 (Start-Up Voltage NA, Undervoltage Shutdown NA); GST40A-SPEC (hold-up 15 ms at 115 VAC); ISO1042 SLLSF09F (UVVCC2 falling 3.8 / 4.0 / 4.25 V); NN brown-out row (BOD 4.3 V on the Nano); decisions.md:74 (D-204), :350 (D-329).
Physical check. Possible with a stated change (fuse 0xFC by ISP, plus keep-alive undervoltage cut-off).
Action. JQ-3. Set BOD 4.3 V on each turnout Mega at the bench (D-439 bench-only rule; D53 pull-up first, G10). Give the keep-alive timer its own undervoltage cut-off, because the accessory buck is independent of the logic rail. Bench test: ramp the 12 V input down and up slowly with the servo attached; the relay opens before the logic rail leaves 4.5 V and the servo does not move.

**J-3 (SAFETY) A Peco Electrofrog as supplied defeats the dead-frog fail-safe; the modification is in no drawing or list.** (TRACK-1)
Finding. The design relies on a frog that is live only through the route and enable relays (D-395, D-397; TW:58-63, rows 18 to 20). A Peco code 100 Electrofrog as supplied has factory jumpers on the underside joining the closure rails to the frog, and the blades take power from the stock rails they touch. Unless modified: opening the enable relay does not kill the frog; the relay feed runs in parallel with the blade path, so any disagreement between the reverse reed and the actual blade shorts the district through the relay contacts and blade contact; and the open blade has the opposite rail's polarity. Main's installation.md:109-110 says to cut the factory link "TO CONFIRM" and gives no closure-to-stock bond, and installation.md:57-58 and :62 forbid other wires on a block's rails, so a builder following main leaves the bonds out. The owner work list leaves "no modification to frog or modified frog" open (handoff/owner-work-list-2026-12-20.md:28); under D-395 and D-397 only the modified frog meets the design. Forum sources say the Code 100 Electrofrog is an older design, so isolation may need closure-rail cuts in place of jumper cuts (UNVERIFIED until the Peco sheet is read).
Evidence. wiringfordcc.com/switches_peco.htm (read 2026-12-22): jumpers on the back do the power routing; for DCC remove them, bond stock to closure rail, feed the frog from a power-routing device, fit insulated joiners; bonds across the hinge can stiffen the points. Main 030fe21 docs/om/installation.md:57-62, :101-111; TW:151, :156, :220-221; review/turnout-interlock-2026-12-21.md:420; decisions.md:192 (D-395), :194 (D-397), :338 (D-541 (4), (5)); dccwiki.com/Electrofrog and cs.trains.com/mrr/f/11/t/266279.aspx (forum, not maker).
Physical check. Possible with a stated change. UNVERIFIED: the underside of current SL-E88 and SL-E89 production.
Action. JQ-7. Read the Peco instruction sheet, then add to the turnout drawing and a track BOM per turnout: isolate the frog per the Peco Code 100 instructions (jumper cuts or closure-rail cuts); one flexible bond from each closure rail to its stock rail, under the turnout and clear of the hinge; frog wire to the enable relay only; insulated joiners on both frog rails (also D-214 gaps, J-39). Do this on the bench before laying. Unpowered meter check per turnout: frog open to both stock rails at each end; each closure rail continuous to its stock rail. Amend installation.md:57-62 and :109-110 by a PR the owner approves.

**J-4 (SAFETY) A dead frog can hide a stalled vehicle from the BD20, so B1 or B2 reads clear while occupied.** (TRACK-2)
Finding. D-395 kills the frog whenever the turnout is not proven (UNKNOWN, mismatch, D-413 foul stop, keep-alive drop, node reset, 12 V loss). Detection on the frog (TW:258, installation.md:106-107) holds only while the frog is live. On an Electrofrog the frog rails up to the heel joiners are bonded to the frog and are dead too. A vehicle whose pickups on one side all sit in that zone draws no current, and the BD20 reads clear. Each curve block holds two turnouts (T1 and T4 in B1, T2 and T3 in B2), so a train can be admitted at one turnout while a vehicle stands on the other's dead frog, against D-001. A stall on a dead frog is the expected outcome when the enable drops under a moving short loco.
Evidence. decisions.md:23 (D-001), :192 (D-395), :210 (D-413); TW:61-62, :220, :258; main docs/om/installation.md:42, :106-108; kitt/layouts/oval-4x8/README.md:47-48; review/turnout-interlock-2026-12-21.md:420.
Physical check. Possible with a stated change (occupancy rule; no new hardware). UNVERIFIED: dead-zone length and roster pickup spans.
Action. JQ-5. Occupancy rule in the Pi occupancy.py and the EX-RAIL path (PQ-115): a turnout block counts OCCUPIED while any turnout in it is not lined, its frog-enable is open or its node heartbeat is missing; it clears only after the turnout is proven again and the BD20 reads clear. Measure the dead-zone length on one SL-E88 and the shortest one-side pickup span of each roster loco and detected car. Bench check: drop the keep-alive with a loco on the frog; the block stays occupied.

**J-5 (SAFETY) The turnout passive safe state with node power removed holds only under three conditions.** (POWER-5)
Finding. With 12 V removed from a node: the servo has no torque, and the blades stay only by the Peco over-centre spring or gear friction; the G2R-1-E enable relay opens and the route relay falls to normal, so the frog is dead only if J-3's modification is made; lamps are dark (TBD62083A input off current 1 uA maximum, lamp rail off); the ISO1042 releases the bus and the node's heartbeat stops (UNKNOWN, D-329 layer 3); the DCC opto still draws 11 to 15 mA from the district bus; readers are off. If a BD20 output lands on a turnout Mega (D-541 (6) open), that block's occupancy is lost with the node. Partial losses: logic buck lost drops the timer supply, so the keep-alive must open (J-1); accessory or reader buck lost is safe; out-of-order rails can back-feed (J-37). D-540 is scoped to the machines (unloader, elevator, wall lift, fridge barrel); for turnouts the basis is D-329 layer 4 and q033 item 4, applied here by analogy to D-540, which the owner should confirm. With power off, a frog still fed through blade contact matches the blade it touches and is not a hazard by itself; the hazard is the relay path in parallel at the opposite polarity.
Evidence. decisions.md:337 (D-540), :338 (D-541), :350 (D-329); review/q033-failsafe-2026-12-20.md:32-35; TW:219-221; ISO1042 SLLSF09F features ('Ideal passive, high-impedance bus terminals when unpowered'); TBD62083A datasheet (IIN(OFF) 1 uA at 0 V; pins 9 GND, 10 COMMON); Walthers 552 listing ('positively sprung points'); review/dcc-feed-to-nodes-2026-12-21.md:16.
Physical check. Possible with a stated change. UNVERIFIED: spring force against a servo linkage; Electrofrog internal feed.
Action. JQ-2 and JQ-7. Write the turnout safe state into the build drawing: spring kept, frog isolated per J-3, keep-alive fails off. Bench tests per turnout with the linkage fitted: remove 12 V, then each buck output in turn, then the logic rail alone; each time the blades stay at the end reached when pushed by hand with a flange-sized force, the frog reads 0 V to both rails, lamps are dark and the CAN chain runs. Settle D-541 (6) so no occupancy input depends on a turnout node's power.

**J-6 (SAFETY) The CAN turnout link has no written link spec and no unique node identity.** (BUS-5)
Finding. D-545 requires, for every machine and BOS-1 link, an identity check, a heartbeat each way, the device's own safe state on Pi silence and every other program refused the port. Applying it to the CAN turnout link is an extension, and nothing comparable exists. No node-id rule exists; the four nodes run the same firmware, and the ATmega2560 offers no unique id the firmware is known to read (UNVERIFIED). Two nodes on one id, or a box fitted at the wrong turnout, let T1's "lined" stand for T2 (P5-106). "Heartbeat each way" cannot be met on CAN as decided: D-400 (2) forbids a gateway heartbeat and keeps the gateway listen-only. A node does not act on Pi silence; its safety comes from DCC presence on its district (D-412) and its keep-alive, and Pi silence is covered by the CSB1 latch and Pi-alive expiry (D-400 (1), D-441). Listen-only is a host setting the SH-C30G does not enforce in hardware. The SH-C30G is also a KITT USB device under D-545 (1): gs_usb creates a network interface (can0), which needs a fixed name keyed on the USB serial and an identity check; a second adapter could swap can0 and can1. Whether its firmware reports a unique serial is UNVERIFIED.
Evidence. decisions.md:342 (D-545), :197 (D-400), :209 (D-412), :238 (D-441), :405 (D-249), :241 (D-444); system-review.md:609-622 (P5-105), :626-629 (P5-106); mega-node-pinmap.svg (A8 to A11 straps); review/can-pi-gateway-2026-12-21.md:35, :144; main docs/om/full-layout.md:116-118.
Physical check. Possible with a stated change (EEPROM id plus straps on free pins A8 to A11; firmware and Pi configuration).
Action. JQ-15. Write a CAN link spec before the first powered run: id in EEPROM at commissioning, checked against straps at every boot (mismatch is FAULT, no keep-alive); each frame has the id, the D-444 tag, the firmware build and the DCC accessory address obeyed, and the Pi refuses a frame whose address does not match its turnout; a commissioning throw test per node; heartbeat node to Pi only with sequence and boot counters and a maximum age; Pi to node replaced by DCC presence (D-412) and the CSB1 expiries, stated in the spec; node silent means UNKNOWN and UNLATCH; ListenOnly=yes with a start-up check and no transmit socket in any Pi service; udev name and identity check for the gateway.

**J-7 (SAFETY) District and block names clash, and the booster districts retry a short with no latch.** (TRACK check, missed items)
Finding. D-440 names the command station's districts B2 (main) and B1 (programming track). The oval's curve blocks are also B1 (T1, T4) and B2 (T2, T3). An instruction such as "frog feed from B1" could be wired to the programming output. Which district feeds each turnout block is not settled (TW open point). On booster districts A1 and A2 nothing latches a trip (P5-110): the DRV8874 cuts at 6 A minimum, 10 A typical within about 3 us and retries every 2 ms. Every frog short case in J-3, J-24, J-38 and J-41 would then repeat with no end on A1 or A2, through 22 AWG feeders, rail joints and 18 AWG frog leads. The G2R-1-E 16 A continuous rating covers the pulses; the wiring and joints are the concern.
Evidence. decisions.md:237 (D-440), :238 (D-441); system-review.md:669 (P5-110), :1628 (PA-1); TI DRV8874 SLVSF66A (IOCP 6 A min, 10 A typ, tOCP 3 us, tRETRY 2 ms); main docs/om/installation.md:42; TW open points.
Physical check. Possible with a stated change (renaming; district assignment; P5-110 fix for booster districts).
Action. JQ-8. Rename the districts or the blocks on every drawing so no block name equals a district name. State that no frog feed, feeder or node DCC tap may come from the programming output. Map B1 and B2 to a district before TW rows 19, 20 and 26 are redrawn. Do not put turnout blocks on A1 or A2 until P5-110 is fixed.

**J-8 (SAFETY, applies only if a classic Nano is chosen) The classic Nano node has no pin for the per-beam emitter drive or the keep-alive readback, and its 38 kHz pin collides with CAN INT.** (NANO-2)
Finding. P5-113 (SAFETY) requires each IR emitter driven on its own so crosstalk cannot make a fouled beam read clear. The Nano map drives all three emitters from one MOSFET on A2 and uses 18 of 18 pins. Per-beam drive needs two more outputs and PA-3 asks for a readback input. They fit only with the beam enables on the MCP23017 (beam gating then depends on I2C) or with CAN INT dropped and the MCP2515 polled. The 38 kHz drive needs Timer2: OC2B is D3 (CAN INT) and OC2A is D11 (MOSI); Servo takes Timer1. A separate 38 kHz oscillator gated per beam (NN:26) frees the Timer2 conflict but still needs the two enables.
Evidence. system-review.md:691 (P5-113), :1632 (PA-3); NN:18-26, :34, :37; ATmega328P DS40002061B (OC2A on PB3, OC2B on PD3).
Physical check. Possible with a stated change (beam enables and readback on the MCP23017; CAN polled or external oscillator); UNVERIFIED until a crosstalk bench test with the bus held.
Action. Only if JQ-17 (c) is chosen: beam enables and readback on MCP23017 outputs with pull-downs so a released output means emitter off; a hung bus is UNKNOWN and FAULT; each emitter tested alone.

**J-9 (SAFETY, applies only if a pair controller is chosen) One controller per pair reverses D-387 and removes D-329 layer 5's independent confirmations.** (NANO-9)
Finding. D-387 set one controller per turnout, close pairs included, so each turnout keeps its own controller and D-329 layer 5 gets two independent confirmations. With a pair controller both "lined" confirmations for a route through the pair come from one firmware image on one board; one common-mode fault (wrong pin map, stuck input buffer, a hung loop sending stale frames) can confirm both at once. The frog route relays still follow each turnout's own contacts in hardware (D-397 (1)), and the keep-alive still darkens both on a hang. On the oval the route pairs T1 with T2 and T4 with T3 are also the physically closest (0.81 m centre to centre); T1 with T4 and T2 with T3 share a curve block and are 1.12 m apart.
Evidence. decisions.md:184 (D-387), :350 (D-329), :194 (D-397), :336 (D-539); main kitt/layouts/oval-4x8/README.md:47-52, :58-61, :68-71, track-plan.svg (T1 x 214 to 274, T2 x 406 to 466, T4 y 326; 6 px per inch), block_signals.toml:13-14.
Physical check. Possible for the frog path; fails D-329 layer 5 as written.
Action. JQ-18. Keep D-387. A pair controller needs an owner decision reversing D-387 and an independent second check per pair (for example the CSB1 reading each turnout's spare contact), whose cost and pins remove most of the saving (J-34).

**J-10 (MAJOR) 12 V node supply: about 58.7 W worst case for four nodes against the 40 W GST40A12.** (POWER-1)
Finding. On the corrected per-node budget (Current budget), the four-node worst case is about 58.7 W (4.9 A at 12 V), with every servo stalled, every lamp lit and every reader field on; a firmware fault can produce the lamp and reader parts. The GST40A12 (3.34 A, 40 W, hiccup at 105 to 150 % of rated power, OVP shuts down until re-powered) would sit inside its hiccup band, and all four nodes would cycle together: the safe direction, but in service. A GST60A12-P1J (12 V, 5 A, 60 W, same P1J plug, C14 inlet and protections) runs at about 98 %, below its 63 W hiccup point with no margin; GST60A-SPEC note 7 says derating may be needed at low input voltage and the curve was not read for 120 VAC. Two GST40A12 with two nodes each run at about 73 %. The diagram's system view already asks for "60 W or more (open point)" (TW:106); "not possible as ordered" applies to BOM line 19 and OL:21. Earth leakage: up to 0.75 mA per GST at 240 VAC, about half at 120 VAC by scaling (UNVERIFIED); when GFCI is added (D-331, D-451), all supplies on one GFCI must be summed against its trip level.
Evidence. TW:106, :244-256; BOM:43 (line 19); OL:21; GST40A-SPEC and GST60A-SPEC 2026-04-03 (https://www.meanwell.com/Upload/PDF/GST40A/GST40A-SPEC.PDF, .../GST60A/GST60A-SPEC.PDF); NXP PN532/C1 Rev. 3.6 Table 1 p.4; system-review.md:1352 (P-21, Elechouse 120 mA), :1607, :1670 (PA-22), :220 (P5-17); decisions.md:348 (D-331), :413 (D-242).
Physical check. Not possible as ordered (40 W). Possible with a stated change (two 40 W supplies, or one 60 W if the measured worst case is under about 48 W).
Action. JQ-1. Replace BOM line 19. Measure the per-node draw on the bench (servo stall, all lamps lit, all reader fields on) before the supply is fixed. Add the C13 mains cord (PA-22). Read the GST60A derating curve at 120 VAC. Read prices on a seller page (none read). Record about 176 W for 12 turnout nodes at full size.

**J-11 (MAJOR) Power distribution in the node: three bucks are needed, and no logic part or servo may take 5 V through the shield.** (POWER-3, BUS-7, RFID-9)
Finding. As drawn: one OKI-78SR-5/1.5 logic buck per node (BOM line 6), a servo regulator marked "open point", a reader buck on the diagram and a central "about 2 A" reader supply on the RFID BOM and OL. OKI facts: input 7 to 36 V; output 0 to 1.5 A with no minimum load; current limit inception 3.5 A; hiccup with 10 mA output in a hard short; no reverse-polarity protection; no undervoltage shutdown; 2 A fast-blow fuse recommended; maximum capacitive load 300 uF (low ESR) or 3300 uF; brief full-current outputs allowed if RMS stays within the derating curve (note 3). Logic at about 0.60 A fits one OKI. Readers at up to 0.54 A fit a second OKI per node. The central 2 A reader supply exceeds its rating only if every field is on at once (12 x 0.181 A = 2.17 A, a firmware fault case); under D-409 (1) alternate fields it is about 1 A. The per-node reader buck is still the better form because it avoids a 5 V bus between boxes and joins no second 0 V path (PA-55). The diagram's 0.45 A for readers is a load estimate (TW:250); no buck rating is drawn (TW:136). The accessory rail (servo, lamps, frog-enable coil) at 1.27 A fits an OKI as a brief stall; continuous stall needs a 2 A part (none read). This split meets D-242 as recorded (LED drivers and servos on their own 5 V supply). The KS0006 page says the digital-side V pins take the blue terminal's voltage; with the jumper off that is the switched servo rail. A CAN board, 6N137 (VCC 4.5 to 5.5 V), IR receivers, pull-ups or readers fed from a shield V pin lose power whenever the keep-alive drops, so the node could not report FAULT when it matters. On a 6 V servo rail the TSSP4038 VS would sit at its 6.0 V maximum and the PN532 VBAT at its 6.0 V absolute maximum. Row 4's "shield power header" is not a documented path into the Mega 5 V rail (PA-18). Servo V+ must go to the servo lead straight from the accessory rail, because the shield terminal and trace ratings are not published. The Mega takes logic 5 V at a 5V pin, not VIN.
Evidence. Murata MDC_OKI-78SR-W36.C01 pp.2-3 and notes 3, 7, 9; NXP PN532/C1 Rev. 3.6 Table 1 p.4, Table 290 p.194; Elechouse schematic (header VCC to VBAT pin 40); Keyestudio KS0006 page; review/rfid-bom-test-oval-2026-12-21.md:22; OL:14, :54; BOM:25, :170; TW:135-136, :204, :207, :216, :246, :250; decisions.md:206 (D-409), :413 (D-242); system-review.md:1346-1347 (P-15, P-16), :1361 (P-30), :1662 (PA-18), :1736 (PA-55), :251 (P5-26); main hardware/parts/arduino-mega-2560.toml:12, :24-27, optocoupler-6n137.toml:21.
Physical check. Possible with a stated change (three bucks; logic 5 V by its own wire; servo V+ off the shield). UNVERIFIED: the accessory buck size until the SG90 stall is measured.
Action. Specify three 5 V bucks per node: logic, accessory (switched, J-1) and readers, each 0.6 A or more, OKI-78SR-5/1.5 for logic and readers. BOM line 6 becomes 15 units for 5 sets (10 more at $8.52 CAD, read 2026-12-20 per BOM:25, that is $85.20 CAD; stock not re-read), or 10 plus 5 of a 2 A part. Remove the OL "reader 5 V supply, about 2 A" line ($20.00 CAD estimate). On the drawing: logic 5 V to a Mega 5V pin; CAN board, 6N137, receivers, pull-ups and any reader buffers on the logic rail by their own wire; only signal pins from shield headers, V pins of those headers left unconnected; servo V+ wired straight to the servo lead. Read the OKI derating curve for the node box ambient (G7).

**J-12 (MAJOR) The 12 V, DCC tap and frog feed are all two-pin screw terminals that can be swapped at the D-439 unplug, and the bucks have no reverse-polarity protection.** (POWER-6)
Finding. D-439 requires the 12 V, DCC tap, frog feed and CAN unplugged before every bench flash. Rows 3, 19 and 26 are screw terminals. Reconnecting a DCC tap or frog feed into the 12 V input puts track DCC (about 14 to 16 V bipolar) on the buck inputs; the OKI has no reverse-polarity protection and is reverse biased every half cycle, and the track domain joins node 0 V, which all four nodes share through one 12 V supply. A series diode blocks the reverse half cycle but does not stop a misplugged DCC pair from joining a rail to node 0 V, so keyed connectors are the real fix. The logic 5 V link into the Mega must also be unplugged for USB flashing (PA-57; the OKI is not meant to sink reverse current), and no connector is drawn for it.
Evidence. decisions.md:236 (D-439), :352 (D-327); TW:203 (row 3), :204, :220 (row 19), :227 (row 26); OKI MDC_OKI-78SR-W36.C01 p.3 and notes 7, 9; system-review.md:1740 (PA-57), :251 (P5-26), :253 (P5-27).
Physical check. Possible with a stated change.
Action. Use a different keyed pluggable connector family or pin count for 12 V in, DCC tap, frog feed, the logic 5 V link and CAN (RJ45 already differs), so no two can mate. Add series reverse-polarity protection after the fuse at each node's 12 V input (Schottky or P-MOSFET ideal diode; part not chosen). Label each plug. Add connector part numbers with datasheet ratings to the BOM.

**J-13 (MAJOR) Fusing: the 12 V node fuse is not selective against the shared supply, and soft faults on a 5 V rail up to 3.5 A have nothing to open them.** (POWER-7)
Finding. The diagram shows "one inline fuse per node feed" with no rating, and no fuse is on any list. A 2 A fast-blow per node (Murata's figure per OKI) runs at about 61 % at worst case. On a hard 12 V short, a GST40A12 limits at about 3.5 to 5 A (1.75 to 2.5 times the fuse rating) and hiccups; a fast-blow at that multiple may take seconds to minutes (IEC 60127-2 gates quoted from memory, UNVERIFIED), so the supply probably hiccups first and the whole oval stops: the safe direction, with the fuse's purpose not assured. Hard shorts on a 5 V rail put the OKI into hiccup. Soft faults between about 1.5 and 3.5 A (a partly shorted servo lead, a failed lamp driver) are delivered continuously: 3.5 A at 5 V is about 1.6 A at the 12 V input, under the 2 A fuse. A 26 AWG servo lead, 2.54 mm Dupont pins and shield traces could see up to 3.5 A with nothing to open them.
Evidence. TW:123, :134, :202; OKI MDC_OKI-78SR-W36.C01 p.3 (2 A fast blow; current limit inception 3.5 A; short-circuit output 10 mA) and note 9; GST40A-SPEC and GST60A-SPEC (overload 105 to 150 %, hiccup); system-review.md:222 (P5-18), :1670 (PA-22), :1468 (L-38).
Physical check. Possible with a stated change. Selectivity UNVERIFIED until the bench test.
Action. A 2 A fast-blow fuse in a rated holder per node at the strip end of each 18 AWG pair, with spares; read its melting I2t (J-36). A fuse or PTC of about 1.5 A on each accessory rail and one sized for each reader rail, or datasheet proof that every lead and connector on the rail is rated for 3.5 A. Run the P5-18 selectivity test (deliberate short at the far end of one feed, after the D-451 conditions and with a yes for that power-on); if the supply hiccups first, the owner accepts it or a per-node electronic limit is added.

**J-14 (MAJOR) The PN532 readers cannot share the MCP2515's SPI bus as drawn.** (BUS-1, BUS-2, RFID-1)
Finding. TW puts the MCP2515 (CS D53) and about 3 PN532 V3 readers (CS D22 to D24) on D50 to D52. On the Elechouse V3 the PN532 host pins run on PVDD, which is the chip's own LDO output (2.7 V min, 3 V typ, 3.4 V max); there is no separate 3.3 V regulator and only 100 ohm series resistors on SPI. MISO VOH is PVDD less 0.4 V at 4 mA. Against the Mega's VIH of 3.0 to 3.15 V (0.6 VCC at 5.0 to 5.25 V) the margin is -0.45 to +0.4 V, so a high can read low. The 5 V SCK, MOSI and chip selects drive inputs referred to PVDD (absolute maximum 4.0 V) through only 100 ohm, pushing about 11 mA per line through the pad clamps into the reader's 3.3 V net, which an LDO output cannot sink. A deselected chip select is high, so D22 to D24 each source this continuously; the PN532 runs SPI mode 0, so SCK idles low. MISO release: NXP section 8.3.1.2 says MISO is push-pull in SPI mode and AN10609_3 p.17 says the same; Fig 18 p.82 draws MISO at mid level outside NSS low, the usual high-impedance convention, but no text states it. If deselected readers do drive MISO, three idle readers low against the MCP2515 SO would pull D50 near 0 V (about 33 ohm, about 150 mA demand, computed). A reader or lead fault on a shared bus can also silence CAN, which D-409 (3) forbids (P5-118).
Evidence. NXP PN532/C1 Rev. 3.6 Table 1 p.4, section 8.3.1.2 p.49, Fig 18 p.82, Table 290 p.194, Table 311 p.205; NXP AN10609_3 Rev. 1.2 pp.11, 15, 17; Elechouse schematic NFC_EASY_SHIELD_V2.1 (U1 pins 23, 39, 40; R10 to R14); Elechouse V3 guide p.3; system-review.md:1346 (P-15 VIH), :1352 (P-21), :1475 (L-45), :1660 (PA-17), :718 (P5-118); TW:225 (row 24), :234-235; main hardware/parts/arduino-mega-2560.toml:10, :19.
Physical check. Not possible as drawn (level margin and continuous clamp current). Possible with a stated change (HSU, J-15; or per reader a 5 V tri-state buffer with TTL inputs on MISO, 74HCT125 class, enabled by its CS, plus 5 V to 3.3 V shifting on SCK, MOSI and CS, CS pull-ups and 1 MHz or less).
Action. JQ-9. Keep the MCP2515 alone on hardware SPI, wired on the node board under 100 mm. Move the readers to HSU. If SPI is kept, fit the buffer and shifter per reader and scope MISO on the clone boards with NSS high, all readers powered and one unpowered.

**J-15 (MAJOR) Readers on HSU (Serial1 to Serial3) work on a 5 V Mega with one pull-up per reader TX line, at most three per Mega.** (BUS-3, RFID-2, RFID-3)
Finding. The V3 ships in HSU mode. HSU uses the 4-pin header (GND, VCC, SDA = HSU_TX, SCL = HSU_RX). On the schematic each line passes through one half of a 2N7002DM pass-FET shifter with 4.7 kohm pull-ups on the PN532 side only. Reader TX to Mega RX is therefore open drain at the header and needs about 4.7 kohm to logic 5 V at each Mega RX; it then swings 0 to 5 V. Mega TX drives reader RX through the shifter. With the reader's 5 V off, the FET gate is at 0 V and its body diode does not conduct from the header side, so the Mega cannot back-power a dead reader; a dead reader shows as a timeout. Serial1 (D18, D19), Serial2 (D16, D17) and Serial3 (D14, D15) are free. Serial0 is the USB bridge (D-439), so a Mega takes at most three HSU readers, matching D-456's three per box and using every spare UART. Baud: at 16 MHz the AVR runs 115200 at 117,647 baud (U2X, +2.1 %), 0.06 % inside NXP's host range of 113,096 to 117,712; the AVR's own U2X receive tolerance (about +/-1.5 % recommended, page not re-read, UNVERIFIED) is below +2.1 %, so both directions need a bench check. 57600 is no better on the stock core (U2X off at 57600 and 16 MHz, 58,824 baud, outside NXP's 58,730 limit); 38400 runs at 38,462 (+0.16 %). The PN532 restarts at its default rate after each reset, so a rate change is re-sent each boot. The wake-up preamble is in AN10609_3 p.23. Reach at 115200 with 4.7 kohm and about 110 pF per metre: the line crosses VIH in about 0.06 bit and the 10 to 90 % rise is about 0.13 bit, so about 1 m is conservative (estimate). Which shield header brings out D14 to D19 is image-only on the Keyestudio page (UNVERIFIED, G1). Software SPI also meets the MISO level problem, so PQ-110 (c) "no new parts" is not assured; PAQ-3 already advises HSU and PQ-110 (system-review.md:951) should be aligned with it.
Evidence. Elechouse V3 guide pp.2-3, p.5 (Mega HSU wiring); Elechouse schematic (Q1A, Q1B 2N7002DM; R6, R7 4.7K; JP1); NXP PN532/C1 p.49, p.73, p.78 (baud table); NXP AN10609_3 p.23; review/can-pi-gateway-2026-12-21.md:120; system-review.md:943-951 (PQ-110), :1476 (L-46), :1565, :1825-1829 (PAQ-3); decisions.md:206 (D-409), :242 (D-445), :253 (D-456).
Physical check. Possible with a stated change. UNVERIFIED: shield header, clone board match, AVR receive tolerance, KS0002 clock source.
Action. JQ-9 (a). Each reader on its own UART; a reader-to-Mega table with at most three per Mega; 4-core shielded leads; 4.7 kohm pull-up on each Mega RX; HSU switch checked on receipt; a non-blocking driver with a per-reader timeout marking FAULT (P5-119); bench check at 115200 on one KS0002 and one clone at the longest lead, falling back to 38400.

**J-16 (MAJOR) Full layout: readers in blocks with no turnout can be reached only by reader nodes on CAN.** (RFID-4)
Finding. D-446 puts the same PN532 V3 on the full layout. Readers in blocks with no turnout are metres from any turnout Mega (P2 to J2 about 7.6 m, PA-39). SPI over metres fails D-409 (5) (L-122). TTL HSU reaches about 1 m. HSU over RS-422 needs a free UART, and a turnout Mega with three HSU readers has none; Serial0 is the bench flashing port. The option that meets D-409 (5) is a reader node on the CAN chain beside each reader group, using the turnout node's checked parts (MCP2515 alone on SPI, ISO1042, R1SX, two RJ45, node buck, three HSU readers). A classic Nano cannot take readers (J-28). Whether D-344's no-wireless rule (written for the elevator, fridge and lift purchases) applies to layout nodes is open. Each reader node adds load to a full-size 12 V plan that does not exist (PA-40). With one Mega per pair, a box would serve six readers against three UARTs, so the pair option also forces reader nodes or buffered SPI.
Evidence. system-review.md:1556 (L-122), :1704 (PA-39), :1706 (PA-40), :1716 (PA-45), :772 (P5-130), :961 (PQ-112); decisions.md:243 (D-446), :141 (D-344), :336 (D-539); main docs/full-size-layout.md:131-141.
Physical check. Possible with a stated change (reader nodes on CAN). Not possible on turnout Mega SPI.
Action. JQ-10. Plan reader nodes on CAN for the D-525 report; count them and their 12 V load into PA-40.

**J-17 (MAJOR) Reader placement: main and bypass readers at 2 in centres jam each other and may read the other track.** (RFID-5)
Finding. The Elechouse board is 42.7 x 40.4 mm with its antenna round the edge and both headers inside the loop; leads must cross the antenna at 90 degrees. Main and bypass run at 2 in (50.8 mm) centres in sections about 22 in (560 mm) long, so boards side by side are about 8 to 10 mm apart, well inside the roughly 150 mm at which two 13.56 MHz fields interfere. Staggering readers at 150 mm along the track deals with jamming only: each bypass reader still sits 50.8 mm sideways from the main centreline, so a main-track tag passes about 17 mm beyond the bypass board edge wherever the reader is placed, and the cross-read risk is unchanged. A cross-read is not harmless: a commissioned read anchors the train in the reader's block or halts the layout ("detected in two places"). Leaving fields on together departs from D-409 (1) (fields switched alternately), which needs the owner's amendment.
Evidence. Elechouse schematic sheet 2; Elechouse V3 guide p.2, p.4; main kitt/layouts/oval-4x8/README.md:35-36, occupancy.toml:76-79, :88, services/pi_services/occupancy.py:946-962, :1014-1016; review/rfid-13mhz-2026-12-20.md:61; decisions.md:206 (D-409).
Physical check. Possible with a stated change for jamming (staggered positions). Cross-read UNVERIFIED (bench).
Action. Draw every reader position inside its block's gaps, staggered 150 mm or more from every other reader including the parallel track's, leads leaving at 90 degrees. Bench check: two boards at 50.8 mm centres (jamming), and a tag on the adjacent track at real height (cross-read). Add a cross-read check per parallel pair to commissioning. JQ-13 for D-409 (1).

**J-18 (MAJOR) Tag height and metal: car stickers sit higher than the RFID note assumed, and insulation does not stop metal detuning.** (RFID-6)
Finding. The RFID note assumed the tag 2 to 4 mm above the railhead. HO coupler centreline height is 25/64 in (about 10 mm), so a sticker under a car floor is likely 8 to 12 mm above the railhead (inference; fleet not measured). That gives about 12.5 to 16.5 mm to an antenna directly under the ties, or 17.5 to 21.5 mm under 5 mm of cork (J-46's pocket). Maker ranges are best cases with no metal: Elechouse up to 5 cm for flexible S50 tags (guide p.8; p.2 gives 5 to 7 cm for V3), Olimex 60 mm with its own reader. Metal close behind the coil detunes it (die-cast chassis, steel car weights; UNVERIFIED for this fleet). D-409's insulation stops electrical contact and does nothing against detuning; distance from the metal or a ferrite-backed tag helps. The bench lot tests a plain sticker under a chassis but not a car at real floor height or over a steel weight. The Olimex stickers have a 7-byte UID (14 hex characters), unlike the 4-byte BOS-1 samples, so the tag ID format must accept both.
Evidence. review/rfid-13mhz-2026-12-20.md:20, :42-48, :116; review/rfid-bom-test-oval-2026-12-21.md:11, :45-52; decisions.md:206; Kadee height gauge handout (kadee.com/media/documents/height_gauge_handout.pdf); Elechouse V3 guide p.2, p.8; Olimex RFID1356-STI-25MM-MIFARE page (read 2026-12-22: MIFARE Classic EV1 1K, 7 byte UID, 60 mm).
Physical check. UNVERIFIED: read range at 12.5 to 21.5 mm with rails over the antenna and metal behind the tag.
Action. JQ-11. Widen the bench lot: a car at real floor height with and without its weight; a die-cast loco with insulation alone, with a measured spacer and with one anti-metal tag; measure read distance and clearance left; read one sticker's UID and SAK. Set the tag ID format to 14 hex characters (and 8 for BOS tags if kept).

**J-19 (MAJOR) Curve-block readers cannot complete a direction pair inside the 10 s window at yard speed.** (RFID-7)
Finding. D-456 puts readers at block ends. A curve block runs from the gaps past one turnout round the 22 in curve to the gaps past the other, about 2.37 m gap to gap, so its two readers are about 1.8 to 2.3 m apart. With pair_window_s = 10 s, pairs complete only above about 180 to 230 mm/s (35 to 45 mph scale; 1 scale mph is 5.13 mm/s in HO). Moving both curve readers to one end puts four readers on one Mega, which HSU cannot take. Straight blocks (readers about 0.45 m apart) complete above about 45 mm/s (about 9 mph scale); a train that stops between the two readers never completes its pair, and direction stays UNKNOWN until the next pass.
Evidence. main kitt/layouts/oval-4x8/occupancy.toml:33, :76-79, :88, README.md:30, :35-36, :40-41, services/pi_services/occupancy.py:170, :1006; main docs/full-size-layout.md:135; decisions.md:242 (D-445), :253 (D-456); review/rfid-13mhz-2026-12-20.md:52-57.
Physical check. Possible for identity as drawn. Direction from curve pairs not possible below about 35 to 45 mph scale.
Action. JQ-12. Take direction from the straight-block pairs; record the choice in the tag rules doc (#215).

**J-20 (MAJOR) The CAN cable pinout is written three ways; main's colour rule puts CAN on the pins D-412 keeps open.** (BUS-4)
Finding. TW row 9 follows S-9.7.1.1: pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND and shield, 4, 5, 7, 8 not connected. Main's O&M doc puts CAN-H and CAN-L on the blue pair (pins 4/5 in T568A and T568B) and ground on the brown pair (7/8), on screw terminals with RJ45 optional. Nodes wired by the two rules will not talk. Main's rule also conflicts with D-412 (SAFETY: "pins 4 and 5 stay open") and with S-9.7.1.1 section 6, which reserves the ALT pair for DCC, and puts CAN ground on the LCC PWR_NEG and PWR_POS pins (cable power voltage UNVERIFIED; KITT has no LCC device). S-9.7.1.1 section 4 requires a two-jack node to pass all eight conductors; passing 4, 5, 7 and 8 jack to jack with nothing connected at the node satisfies both rules. The Wurth 615008144221 has a 1.27 mm staggered footprint that does not fit perfboard.
Evidence. TW:209 (row 9); main docs/om/full-layout.md:76-77, :89-96; NN:198-209; decisions.md:209 (D-412); system-review.md:1351 (P-20), :1418 (P-62), :1474 (L-44), :1730 (PA-52).
Physical check. Possible with a stated change.
Action. JQ-14. Adopt S-9.7.1.1 with pass-through; use an RJ45 breakout with screw terminals or a through-hole jack that fits perfboard; correct main's colour rule by a PR the owner approves (D-412 compliance); label every lead "CAN, NOT ETHERNET"; straight-through leads only.

**J-21 (MAJOR) The R1SX-0505 output is unspecified at the ISO1042's idle load.** (BUS-6)
Finding. The R1SX has no minimum load (datasheet: 0 %), but its output is specified only from 10 % to 100 % load, with up to +15 % (5.75 V) at 10 %. The ISO1042 bus side idles at 2.8 typ / 4.1 max mA, about 2 % of 200 mA, where the output is unspecified, against VCC2 4.5 to 5.5 V recommended and 6 V absolute maximum. Dominant current is up to 73.4 mA. The R1SX 1 kVDC for 1 s isolation (3 kVDC for /H) sets the node-to-island barrier, below the ISO1042's 5000 Vrms. Its 40 mA maximum quiescent input belongs in the logic budget.
Evidence. RECOM R1SX REV 7/2023 (recom-power.com/pdf/Econoline/R1SX.pdf) p.1 and specification table; TI ISO1042 SLLSF09F; system-review.md:1349 (P-18), :1350 (P-19), :1473 (L-43), :1666 (PA-20), :299 (P5-48); BOM:23-24.
Physical check. Possible with a stated change. UNVERIFIED: actual R1SX voltage at 2 % load.
Action. JQ-16. A preload of about 20 mA on VCC2 (about 250 ohm, 0.25 W, since it dissipates about 0.13 W at 5.75 V) or regulation; record the barrier in the isolation table; bench-measure VCC2 at idle before fitting the ISO1042.

**J-22 (MAJOR) Pin map: D31 is used twice, D3 has no pull-up, and Timer2 drives both D9 and D10.** (BUS-8)
Finding. The drawn 34 pins are assigned once each by function; 21 digital pins are free. D31's contact node is also the route relay P-MOSFET gate, so a firmware OUTPUT LOW on D31 energises the route relay (PA-19), and the relay follows the reverse contact alone (P5-30). The 6N137 output on D3 has no pull-up (Vishay 330 ohm to 4 kohm). D9 is PH6/OC2B, a Timer2 output; the 38 kHz CTC carrier on OC2A (D10) must leave COM2B1:0 = 0, or Timer2 takes over the servo pin. The audit's 49 of 68 includes the loop-back pins D4 and D5. TBD62083A input current is 0.1 mA maximum at 2.5 V; it is not tabulated at 5 V and is still far below any port-group limit.
Evidence. TW:217-218, :232-243; mega-node-pinmap.svg; system-review.md:1565, :1664 (PA-19), :263 (P5-30), :842 (P5-147); main hardware/parts/arduino-mega-2560.toml:19-22, optocoupler-6n137.toml:12, :77; review/dcc-feed-to-nodes-2026-12-21.md:94.
Physical check. Possible with a stated change.
Action. Correct the free count to 21. Isolate D31's sense input from the gate node and drive the route relay through the P5-30 latch from both contacts (G3). Add the D3 pull-up (1 to 4 kohm to logic 5 V). Write the COM2B rule into the firmware design. Fix the pin map as in the Pin map table.

**J-23 (MAJOR) The point contacts have no mounting point; with an under-board servo and a compliant link they would sense the servo, not the blades.** (TRACK-3)
Finding. The approved design puts the contacts on the throwbar or point stretcher, away from the servo horn, so a slipping linkage shows as UNKNOWN. The diagram gives only "End-of-travel, 2 reeds + magnet" and "soldered at the reed". The usual Peco servo drive is a wire through the tie-bar hole and a table slot, often with a compliant loop. A contact on the horn or below the compliance reads LINED at the commanded end while a broken wire leaves the blades in place; the route relay then sets the frog for a route the blades are not on, and a train shorts at the frog or takes an unset route. No closure threshold is stated; a blade 0.5 mm off the stock rail can be split by a flange (inference).
Evidence. review/turnout-interlock-2026-12-21.md:333, :356; TW:58-60, :153, :217; BOM:30 (line 11, part not chosen); decisions.md:192 (D-395), :74 (D-204).
Physical check. Possible with a stated change. UNVERIFIED: tie-bar hole, blade throw, table build at T1 to T4, contact operate travel.
Action. JQ-4. Draw the mounting: a rigid dropper from the tie bar to a slide under the table that holds the actuator, with any compliance between servo and slide only; or contacts above the table on the tie-bar end under a cover. Commissioning per turnout: a 0.5 mm shim between blade and stock rail reads OPEN at each end; with the wire unhooked, a throw ends UNKNOWN.

**J-24 (MAJOR) Reed contacts near the track can be operated by locomotive magnets, and a spurious change flips the frog under a moving loco.** (TRACK-4)
Finding. Every loco has permanent-magnet motor magnets, and sound locos add speaker magnets (M-15: 6313 is a Tsunami2). The route relay follows the reverse reed alone through the P-MOSFET (P5-30, PA-19). With the points normal, a magnet that closes the reverse reed energises the route relay and puts the frog to thrown polarity under the wheels before firmware drops D8, shorting the district. With the points reversed, an opposing field that releases the reverse reed drops the route relay and puts the frog to normal polarity under the wheel. A normal reed held open only gives UNKNOWN and a dead frog (J-4). A magnet between the rails could also act as an uncoupler (roster coupler type not recorded).
Evidence. TW:58-60, :153, :218; system-review.md:263 (P5-30), :1664 (PA-19); decisions.md:455 (M-15), :238 (D-441).
Physical check. Possible with a stated change. UNVERIFIED: field strength at the reed position; roster coupler type.
Action. JQ-4. Prefer microswitches at the tie-bar side of the compliance. In every case build the P5-30 hardware latch: the route relay changes state only with exactly one contact closed, keeps its state with both closed, and the enable opens in hardware with both or neither (G3). If reeds stay, bench test every roster loco passing over and stopped above a fitted reed.

**J-25 (MAJOR) The frog feed is drawn as one wire; it needs a red detected feed and a black feed, and one feed per pair crosses between boxes.** (TRACK-5)
Finding. TW:192 and row 19 show one feeder from "the detected side of the BD20". The BD20 is on the red feeder only (installation.md:66-67). The SPDT route relay needs two inputs: red from the BD20 detected side and black from the same district's black bus. From the geometry (bypass inside each straight, red on the inner rail) the frog joins the main's inner rail and the bypass's outer rail, so at all four turnouts it is red when closed and black when thrown (inference until metered): NC to red, NO to black. Main's installation.md:106-107 already calls for both feeds on the track side of the BD20; TW differs from the merged doc. T1 and T4 share B1, T2 and T3 share B2, and each BD20 sits in one box (D-456), so one turnout of each pair takes its red frog feed from another box, about 1.1 m straight line across the curve. That puts track-power wiring between boxes (and between 0 V groups under JQ-1 (b), G4).
Evidence. TW:192, :220; main docs/om/installation.md:42, :57-62, :66-67, :106-108; kitt/layouts/oval-4x8/README.md:30-41, :47-61; decisions.md:253 (D-456), :237 (D-440).
Physical check. Possible with a stated change. UNVERIFIED: district of each block (J-7); polarity rule until metered.
Action. Redraw rows 19 and 20 per turnout: NC from the red detected side of the block's BD20, NO from the same district's black bus, COM to the enable NO, enable COM to the frog, 18 AWG. Show the cross-box run, or place each curve's BD20 midway. Commissioning: with track power on and no loco, meter AC volts frog to each stock rail at each end; about 0 V to the rail it should match.

**J-26 (MAJOR) The M-15 B5/B6 short pattern fits both B5 and B6 feeders swapped; the relay design will not cure it.** (TRACK-6)
Finding. M-15: B5 shorts with T3 and T4 closed, B6 with both thrown (D-323 bans running there). With correct colours and gaps, the routed block's rail at the frog-rail gap matches the frog. If B5 and B6 are both fed with red and black swapped, a train crossing into B5 (closed) or B6 (thrown) shorts at both heel gaps, which matches both halves of M-15. A single swapped block with a bridged gap explains only one half, and correct colours with bridged gaps would short the oval in both positions. A relay-fed frog with the same rule shorts in the same places. B1's false OCCUPIED (system-review.md:456) may share a cause. The open item names the oval's turnouts as SL-E88 or SL-E89; whether their frog link is cut is open, and laid Electrofrogs would need lifting for J-3.
Evidence. decisions.md:455 (M-15), :356 (D-323); system-review.md:456; main kitt/layouts/oval-4x8/README.md:91-95, :100-119, docs/om/installation.md:46-50, :59-61.
Physical check. Possible (unpowered meter checks). UNVERIFIED: the cause.
Action. JQ-7. Before any frog relay is fitted, as part of H-B5B6-shorts with the track unpowered (D-215): read the turnout model; meter each feeder to its rail at B1 to B6 against the red-inner rule; meter each frog-rail gap open; meter the frog to each adjoining rail at each end; include B1's false OCCUPIED. Record cause and fix (D-323).

**J-27 (MAJOR) Over-centre spring and servo: the spring decision is open and the mounting parts are on no list.** (TRACK-7)
Finding. Peco Streamline turnouts have an over-centre spring; Peco's motor adaptor base without spring relies on it. The fail-safe note assumes the points "hold by their own spring or detent" (q033:34). With the spring and a rigid link the SG90 drives against the spring and can stall continuously, making PA-3's 1 A a standing load. With a compliant link the spring sets the final blade force and the blades rest only at an end; a keep-alive drop past mid-travel lets the spring finish the throw, which differs from D-413's "stops where it is". With the spring removed an unpowered servo can be back-driven and the blades can drift (UNKNOWN, frog dead). No servo mount, linkage wire, slot or bracket is on the BOM or OL, and the table build at each turnout is not recorded.
Evidence. peco-uk.com turnout motor adaptor base without over-centre spring (read by the area worker; the check could not re-read it, HTTP 429); forum.trains.com/t/peco-code-100-spring-and-tortoise/220536 (forum); review/q033-failsafe-2026-12-20.md:34; system-review.md:1632 (PA-3), :743 (P5-121); decisions.md:74 (D-204), :210 (D-413); BOM:26.
Physical check. Possible with a stated change. UNVERIFIED: spring presence and force on SL-E88 and SL-E89, SG90 torque, table build.
Action. JQ-2. A servo mount and linkage design per turnout; end points set so the servo is not stalled at rest; supply sized for the chosen case; power-up twitch bench test with the J-1 start order.

**J-28 (MAJOR) A classic Nano (ATmega328P) cannot host the D-409 readers within D-409 (3).** (NANO-1)
Finding. The approved Nano node uses 18 of 18 usable pins with no readers. SPI: no pin is free for chip selects and the bus is the MCP2515's (PA-17 again). UART: the one USART (D0, D1) is the USB bridge port used for bench flashing. I2C: the PN532 address is fixed at 0x24, so three readers need a multiplexer on the lamp and relay bus, where a reader fault hangs the bus that drives the lamps and frog-enable. A6 and A7 are analog-only on the ATmega328P (the A000005 manual's header table wrongly labels them "/GPIO"; the chip datasheet governs).
Evidence. Arduino A000005 manual p.2; Microchip ATmega328P DS40002061B; NN:30-46; review/rfid-bom-test-oval-2026-12-21.md:28; system-review.md:1352 (P-21), :1539 (L-106), :1660 (PA-17), :1716 (PA-45); decisions.md:206 (D-409).
Physical check. Not possible (readers on the node). Possible with a stated change (separate reader nodes on CAN).
Action. JQ-17. Do not put readers on a classic Nano node.

**J-29 (MAJOR) The Nano safe state needs more hardware than the Mega's, none of it on an order list.** (NANO-3)
Finding. The Mega drives lamps through TBD62083APG drivers with no state of their own, dark at reset. The Nano keeps lamp and relay state in I2C chips: the PCA9685 has no reset pin, keeps the last aspect while the bus is hung and resets only below 0.2 V; the MCP23017 keeps its outputs through a Nano reset unless RESET is driven. D-397 (1) and (2) are met on the Nano only with: source-wired lamps, or sink wiring with the lamp rail switched by the keep-alive (D-397 (2) allows either; sink wiring lights every lamp at any PCA9685 power-on reset while the rail is live, NN:73); OE gated by the keep-alive through two series MOSFETs with a pull-up of 4.3 kohm or less against the Adafruit 815's 10 kohm pull-down; a pull-down on MCP23017 RESET (A3 is already in the map); a nine-clock bus clear; Wire.setWireTimeout with every return code checked; and the frog route relay switched by the contacts in hardware. None is on an order list. PA-3 applies to both boards.
Evidence. NN:43, :68-73, :114-121, :136-155; system-review.md:1720 (PA-47), :1668 (PA-21), :1632 (PA-3), :1198-1200; decisions.md:194 (D-397); BOM:124, :128.
Physical check. Possible with a stated change. UNVERIFIED: PCA9685 VDD falling below 0.2 V when switched off with the bus pulled up (NN bench test 11).
Action. Count these parts and NN bench tests 1 to 11 against any Nano option.

**J-30 (MAJOR) Nano memory fits the turnout firmware without readers but is marginal with them; nothing has been compiled.** (NANO-4)
Finding. ATmega328P: 2,048 B SRAM; 30,720 B flash with the 2 kB bootloader. The Nano note estimates 0.8 to 1.1 kB RAM without readers. A PN532 driver adds at least a 64 B buffer and per-reader state. Flash for NmraDcc, an MCP2515 library, Wire, PCA9685 and MCP23017 code, Servo, a PN532 driver and the safety logic is estimated at 25 to 35 kB. The Mega has 8 kB SRAM and 256 kB flash; the Nano Every 6 kB and 48 kB; the Nano R4 32 kB and 256 kB. P5-35 notes the D-395 "Nano RAM" bench check lapsed after D-408.
Evidence. A000005 manual p.2; ABX00028 manual p.2; ABX00142 datasheet pp.5-6; NN:86-90; system-review.md:273 (P5-35); decisions.md:192 (D-395).
Physical check. UNVERIFIED: compile the full firmware for the chosen board.
Action. If any Nano is chosen, compile the full sketch with readers before ordering, keep 25 % SRAM free and restore the RAM check to the D-395 list.

**J-31 (MAJOR) Nano Every (ATmega4809): one free UART and a 3.5 V input threshold, so still one reader within D-409 (3) on the standard core.** (NANO-5)
Finding. USB goes through a SAMD11 bridge on PB04/PB05, so Serial1 on D0/D1 is free for one HSU reader. 23 header GPIO are usable (D0 to D13, A0 to A7, AREF). VIN takes up to 21 V through an MPM3610; the +5V pin is "Power Out". The standard megaAVR core defines only Serial and Serial1 for this board (variants/nona4809/pins_arduino.h; UART.h), so readers 2 and 3 need the shared SPI bus or a third-party core with PORTMUX remapping (UNVERIFIED). The ATmega4809 VIH is 0.7 VDD, 3.5 V at 5 V, so a 3.3 V PN532 MISO needs a buffer (verified). Timers differ (TCA0, TCB0 to TCB3), so the 38 kHz drive, Servo and NmraDcc need porting checks (UNVERIFIED).
Evidence. ABX00028 manual pp.2, 4, 5, 8; Microchip DS40002016B Table 4-16 p.17; ArduinoCore-megaavr variants/nona4809/pins_arduino.h and cores/arduino/UART.h; NN:26.
Physical check. Not possible within D-409 (3) on the standard core; possible with a stated change (remapped UARTs, UNVERIFIED) or with reader nodes.
Action. Consider the Every only with a proven core exposing USART0 and USART2 on header pins and a TTL buffer on any SPI MISO.

**J-32 (MAJOR) Nano R4 (RA4M1): on-chip CAN removes PA-17 by design, but reader MISO fails its input threshold, the pin budget is full and the stock Servo library starts at 1500 us.** (NANO-6)
Finding. RA4M1 at 5 V; VIN 6 to 21 V; 21 GPIO at 8 mA; Serial over native USB, so Serial1 on D0/D1 is free; on-chip CAN on D4 (TX) and D5 (RX) with an external transceiver, which the ISO1042 VCC1 range matches. With CAN off the SPI bus, a reader lead fault can only affect readers. The RA4M1 needs VCC x 0.8 = 4.0 V for a high on peripheral inputs (Table 2.4), so the PN532's 3.3 V MISO needs a 74AHCT125-class buffer enabled by each chip select. The listed functions (one HSU reader, two SPI readers with two chip selects, CAN, DCC, servo, keep-alive and readback, three IR receivers, one carrier, PCA9685 OE, I2C, with contacts, beam enables and frog-enable on an MCP23017) sum to 20 pins; the 21st can be the MCP23017 RESET or a district-live input, not both, and nothing is left for BD20 inputs or a node id strap. In arduino-libraries/Servo src/renesas/Servo.cpp, writeMicroseconds() before attach() is ignored and attach() starts at DEFAULT_PULSE_WIDTH 1500 us, so the D-204 mitigation of writing the sensed end first does not work on the R4 (verified). D-395 approved an ATmega328P node; an RA4M1 is a new platform. NmraDcc, the R4 CAN library and attachInterrupt on D2 are UNVERIFIED on the Renesas core.
Evidence. ABX00142 datasheet pp.5, 7, 9, 10, 13 (docs.arduino.cc/resources/datasheets/ABX00142-datasheet.pdf); Renesas R01DS0355EJ0100 Table 2.4; arduino-libraries/Servo src/renesas/Servo.cpp, src/Servo.h; system-review.md:1349 (P-18), :1352 (P-21), :1660 (PA-17).
Physical check. Possible with a stated change (MISO buffer, MCP23017, servo power held off until the sensed-end pulse runs). UNVERIFIED: Renesas library support.
Action. Treat the R4 as a later candidate after a bench prototype: one R4, an ISO1042, a 74AHCT125 on reader MISO, one HSU reader; prove NmraDcc, CAN against an MCP2515 node, watchdog reset to a safe state, loop time with readers, and servo start with V+ held off until attach() and the sensed-end pulse have both run.

**J-33 (MAJOR) A Mega per pair does not fit as drawn: pins, readers, 5 V budget, lead lengths and DCC district.** (NANO-10)
Finding. A second turnout adds about 27 pins (servo, two contacts, three receivers, three beam enables, frog-enable, readback, 16 lamps) to 49, about 76 of 68; it fits only with lamps on shift registers or expanders. A pair box serves six readers against three UARTs. The logic buck load would be about 1.19 A (0.2 board + 2 x 0.43 + 0.13 R1SX) against the 1.2 A derating, and two servos need their own rails. Centres are 0.81 m (T1 to T2) and 1.12 m (T1 to T4), so a centred box gives leads of 0.4 to 0.6 m and a box at one turnout 0.8 to 1.1 m, against D-456's few inches; TSSP4038 outputs (33 kohm internal pull-up) on those leads need a stronger pull-up and a noise check (UNVERIFIED). If a pair spans two districts, the node needs two optos and two decoders (NmraDcc on two streams UNVERIFIED).
Evidence. system-review.md:1565, :1608 and :1361 (node logic buck, P-30), :1632 (PA-3), :1660 (PA-17), :1736 (PA-55), :1353 (P-22); TW power table; NN:12, :82; main kitt/layouts/oval-4x8/track-plan.svg; decisions.md:209 (D-412), :237 (D-440), :253 (D-456).
Physical check. Not possible as drawn; possible with stated changes (lamp drivers, 2 A buck, one district per pair, three readers per node).
Action. JQ-18. Not advised.

**J-34 (MAJOR) Cost: the Nano family is a few dollars per node either side of the Mega; once readers need their own nodes the Mega is cheapest on the oval; the pair saving is small.** (NANO-8, NANO-11)
Finding. Per-node board-dependent parts are in the D-539 section below. The Nano-family figures exclude the Nano-only safe-state and level parts (J-8, J-29, J-31, J-32), so their savings are overstated by those parts (small; not priced). The test-oval figure of $1,031.89 CAD for the Nano option is computed ($1,003.69 at BOM:176 plus the $28.20 MCP2515 line at BOM:72 and :184); no source states it. The Nano per pair is not possible (NN pair node: 18 of 18 pins, no RESET pin, 1.16 A of 1.2 A). Each node removed saves about $94.66 CAD; a pair node adds a larger buck and lamp shift registers (about $20 to $25, parts not chosen). Net saving: about $120 CAD on the oval (3 sets for 5), about $255 to $300 CAD at full size (4 fewer nodes; pair count taken from D-396, since D-528 does not state it). All estimates. On the oval every lap passes T1 to T4, so one dead node stops laps under either plan.
Evidence. BOM:20-37, :50, :72, :100, :122, :176, :184; OL:77; DigiKey.ca pages read 2026-12-22 (A000067, ABX00028, ABX00143, A000005); NN:50-55, :82; decisions.md:193 (D-396), :325 (D-528); main kitt/layouts/oval-4x8/block_signals.toml:13-14.
Physical check. Not applicable (cost of the options found possible).
Action. Use the per-node table in the report. Read Keyestudio, Adafruit 815 and clone prices on a seller page at order time. State the full-size reader-node count before a full-size total.

**J-35 (MINOR) Wiring gauge and drops are sufficient; the barrel adapter and servo lead connectors have no rating; no C13 cord is listed.** (POWER-8)
Finding. The GST lead is 16 AWG, 1000 mm. 18 AWG pairs up to 3 m drop about 0.15 V at 1.22 A. A 1 m 26 AWG servo extension (about 0.134 ohm/m out and back) drops about 0.27 V at 1 A, leaving about 4.7 V. The 5.5 x 2.1 barrel-to-screw adapter (row 2) has no rating and must pass 3.34 A or 5 A. MEAN WELL rates its quick-adapter plugs at 5 A or 7.5 A by type; the P1J figure was not resolved. The 2.54 mm Dupont servo plug and the shield terminal have no published rating. The GST has an IEC C14 inlet and no C13 cord is listed (P-53).
Evidence. GST40A-SPEC p.3, pp.4-5; TW:202-206, :216; decisions.md:253 (D-456); system-review.md:1399 (P-53), :1550 (L-116).
Physical check. Possible with a stated change. UNVERIFIED: adapter, P1J and Dupont ratings.
Action. An adapter or panel jack rated 5 A or more, or land the 16 AWG lead on the strip; add the C13 cord; 22 or 24 AWG for servo extensions over about 0.5 m; servo current off the shield (J-11).

**J-36 (MINOR) Inrush: buck I2t against the node fuse, switched-rail capacitance and hot-plugging are unchecked.** (POWER-9)
Finding. GST cold-start inrush is 35 A at 115 VAC; set-up 1000 ms. Each OKI has 0.16 A2s inrush, about 0.48 A2s for three through one 2 A fast-blow; the fuse's melting I2t is not read. Closing the keep-alive relay into servo and lamp capacitance gives a current step; added bulk capacitance must stay within the OKI's 300 uF or 3300 uF limit. Hot-plugging 12 V rings the input capacitors; the OKI's 36 V maximum is well above 2 x 12 V. D-204 is a firmware rule and does not cover the servo's own reaction when V+ first arrives (J-1).
Evidence. GST40A-SPEC and GST60A-SPEC (inrush, set-up); OKI MDC_OKI-78SR-W36.C01 p.3; decisions.md:74 (D-204), :236 (D-439).
Physical check. Possible. UNVERIFIED: fuse I2t; accessory buck if a 2 A part is chosen.
Action. Fuse melting I2t at least 3 to 5 times the buck inrush sum; accessory buck rated 30 V input or more; one scope measurement of the 12 V input at hot-plug.

**J-37 (MINOR) Back-powering paths between rails that start independently.** (POWER-10)

Citation note (Ron XVII, 2026-12-22): Murata OKI-78SR C07 has no text on pre-biased start-up, which this finding cites; the point is UNVERIFIED until Murata confirms (`review/part-sheets-item-j/README.md` point 2). The MCP2515 citations in item J use DS20001801J; Microchip now serves K, and the part sheet uses K.
Finding. Under HSU the 2N7002 shifter blocks back-feed into a dead reader (J-15). A reader powered before the Mega can drive its TX line into an unpowered Mega RX through the Mega-side pull-up path and pin clamps; with SPI kept, MISO behind 100 ohm does the same. With the keep-alive open and the Mega running, D9 pulses feed the servo signal input with V+ removed (SG90 input circuit not published, UNVERIFIED). Feeding 5 V into the Mega 5V pin with VIN open reverse-biases the on-board regulator; the LD1117S50 is the Arduino Rev3e part and the KS0002's own regulator is not identified (P-15). The OKI starts into a pre-biased output, so back-feed does not stop the logic buck from starting.
Evidence. Elechouse V3 guide and schematic; main hardware/parts/arduino-mega-2560.toml:25, :27; system-review.md:1346 (P-15), :1352 (P-21), :1673; OKI datasheet (pre-bias start-up).
Physical check. Possible with a stated change. UNVERIFIED until bench measurement.
Action. Switch the reader rail with the logic rail, or feed the reader buck from the logic rail's power-good. Firmware stops servo pulses whenever the keep-alive is not fed. Bench-check with a meter in the signal lines.

**J-38 (MINOR) Frog relay rating (D-541 (7)): the G2R-1-E is adequate under a switching rule; retry pulses and contact wetting to note.** (TRACK-8)
Finding. Omron G2R-1-E: 16 A at 30 VDC resistive, 16 A continuous, 125 VDC maximum; 5 VDC coil 106 mA, 47 ohm, about 0.53 W, must operate 70 %, release 15 %; 5,000 VAC coil to contacts; operate 15 ms max, release 5 ms max (20 ms with a diode). UL and CSA list 16 A for the NO contact only. The fault current through a frog is cut by the DRV8874 at 6 A min, 10 A typ within about 3 us, but retried every 2 ms, and on booster districts nothing ends the retries (J-7); the 16 A continuous rating covers this, and adequacy does not depend on a fast clear. If the route relay changes over while the enable relay is closed with a wheel on the frog, the frog takes the wrong polarity for up to the operate time. The G2R-1-E minimum permissible load is 100 mA at 5 VDC; under the switching rule the route contacts never make or break current, and an idle loco or lit car may draw less, so contact film can build over time. BOM line 8 still lists G2R-2 at 5 A (PA-54); OL:15 has the G2R-1-E.
Evidence. Omron G2R datasheet (RS copy) pp.4-8, approvals UL E41643, CSA LR31928; TI DRV8874 SLVSF66A; system-review.md:669 (P5-110), :1628, :1734 (PA-54); review/dcc-feed-to-nodes-2026-12-21.md:15; OL:15; BOM:27; decisions.md:338 (D-541 (7)).
Physical check. Possible. UNVERIFIED: NC contact rating (approvals list NO only); break-before-make transfer.
Action. JQ-6. G2R-1-E for both frog relays; frog current made and broken only by the enable NO contact; route relay changes over only with the enable open (drop D8, wait 25 ms or more, move; after the far contact closes wait 25 ms and a settle time before D8 high). Fix BOM line 8. Add a frog continuity check to periodic maintenance.

**J-39 (MINOR) Gaps, joiners and turnout hands: counts hold; the heel joints cannot be soldered; track parts are on no list.** (TRACK-9)
Finding. Every turnout heel is a block boundary, so all four rail ends at each heel are insulated: 16 positions, matching the README and D-214. The two frog-rail gaps are also the Electrofrog's frog isolation. D-541 (5) "solder every joint" cannot apply at these 16 joints; they are also where expansion movement can be taken. From the plan, T1 and T3 are right-hand (SL-E88) and T2 and T4 left-hand (SL-E89). SL-E88 and SL-E89 are 258 mm, 12 degrees, 1524 mm radius per retailer listings (not the Peco catalogue). The README assumes "#4 or #5 turnouts about 9 in long"; 258 mm shortens the isolated straights and bypass. The owner work list's "Large #5.5" does not match a 12 degree frog (about #4.7 by cot 12 degrees). Insulated joiners, closure bonds and frog wires are on no BOM.
Evidence. main kitt/layouts/oval-4x8/README.md:30-41, :56-61, :100-119; docs/om/installation.md:46-50; decisions.md:84 (D-214), :338 (D-541); footplate.co.uk and railsofsheffield.com SL-E88 and SL-E89 listings (read 2026-12-22); handoff/owner-work-list-2026-12-20.md:28.
Physical check. Possible. UNVERIFIED: bypass geometry at 2 in centres with 258 mm turnouts.
Action. Track BOM per turnout: 4 insulated code 100 joiners, 2 closure bonds, frog wire; 2 SL-E88 and 2 SL-E89 plus spares. Mark the 16 heel joints insulated and unsoldered on the geometry file. Ask Cirkitt to check the oval geometry with 258 mm turnouts and to evaluate the D-541 (5) thermal expansion (G14).

**J-40 (MINOR) Track-to-node isolation: contact leads sit at the boundary with no stated separation.** (TRACK-10)
Finding. Node 0 V meets the track at the 6N137 DCC tap, the BD20 sense transformers (no rating published), the frog relays (5,000 VAC coil to contact) and the point contacts, whose leads run beside the rails and frog wire. A single reed lead touching a rail only shifts the floating node domain to that rail's potential, with no current. All four nodes share one 12 V supply and its 0 V, so a reed lead touching one rail at one node and any lead touching the other rail at another node puts the district short (6 to 10 A pulses) through two 24 AWG contact leads, the node ground traces and the shared 12 V return. The servo linkage must touch only plastic at the tie bar.
Evidence. TW:58-63, :133, :156, :202, :217-221, :227; system-review.md:1710 (PA-42); Omron G2R datasheet; main hardware/parts/nce-bd20.toml.
Physical check. Possible with a stated change. UNVERIFIED: BD20 isolation; contact rating; perfboard spacing.
Action. Keep frog relay contacts, frog and feeder terminals and BD20 wiring on one board edge apart from logic, and record the spacing in the P5-24 barrier table. About 1 kohm series and a clamp at each contact input. Route contact leads apart from feeders. Consider a fuse or PTC per node 0 V return or per lead. Plastic horns and a non-conducting link.

**J-41 (MINOR) Wrong and half throw: outcomes as designed, once J-3, J-23 and J-24 are applied.** (TRACK-11)
Finding. (a) Servo stops mid-travel: neither contact made, UNKNOWN, enable open, frog dead, signals stop; blades mid-gap, or at an end with the spring kept; protection against an overrun is the stop signal and D-249's lined check only. (b) Points fully at the wrong end: the route relay follows the actual end, the command mismatch keeps D8 low and the frog dead (J-4 applies). (c) Linkage broken: correct only if the contacts sense the tie bar (J-23). (d) A trailing entry from the leg not set shorts at the frog-rail gap; D-441 latches the district off on the command station, while on A1 or A2 the short repeats on every DRV8874 retry (J-7). (e) Contact chatter or a spurious closure: needs the P5-30 latch. TW row 18a drops the enable on any foul, wider than D-413 (P5-31).
Evidence. TW:59-63, :218-219; decisions.md:192 (D-395), :210 (D-413), :238 (D-441), :405 (D-249); main docs/om/installation.md:95-111; system-review.md:263 (P5-30), :265 (P5-31), :669 (P5-110).
Physical check. Possible (bench and commissioning tests after the D-451 conditions).
Action. Add cases (a) to (e) to the D-395 bench checks and to the commissioning step for frog relays.

**J-42 (MINOR) Chip selects and the MCP2515 RESET float.** (BUS-9)
Finding. Mega pins are inputs during reset and the bootloader, so D53 (and D22 to D24 if SPI readers stay) float, and every SPI device can be selected at once. The MCP2515 RESET pin (VIH 0.85 VDD) is connected to nothing, and the datasheet's RC is on no list. The MCP2515 SO is high impedance while CS is high. D53 also floats while a target is held in reset for ISP (G10).
Evidence. system-review.md:1348 (P-17), :1471 (L-41), :733 (P5-120), :1668 (PA-21); TW:207, :234.
Physical check. Possible with a stated change.
Action. 10 kohm pull-up on D53 and any other CS; MCP2515 RESET RC; D53 as output first in setup(); MCP2515 reset over SPI at boot; parts on the order list.

**J-43 (MINOR) CAN termination, node spacing, listen-only acknowledgement and the gateway terminal.** (BUS-10)
Finding. The chain is terminator, T1, T2, T3, T4, gateway, about 5 to 7 m at 125 kbit/s with no stubs if each box has IN and OUT jacks. The gateway end can get two terminators (the SH-C30G's built-in 120 ohm, switching not published, plus one at the breakout), giving 40 ohm. TN-9.7.1.1 asks for 0.3 m between nodes. A listen-only gateway sends no ACK, so a single powered node retransmits without end and bring-up with one node fails (safe: the Pi sees silence). The SH-C30G 4-pin terminal has an isolated +5V output that must stay unconnected, and the maker page gives two different terminal orders, so a wrong landing at the row 12 breakout could put CAN_H or CAN_GND on it. MCP2515 bit timing with the 8 MHz crystal is not recorded. The CAN island has no static drain (P5-48).
Evidence. TW:210-212 (rows 10 to 12); NN:194-206, :241; review/can-pi-gateway-2026-12-21.md:45-46, :131, :143; system-review.md:1327 (P-6), :1420 (P-64), :1730 (PA-52), :299 (P5-48).
Physical check. Possible with a stated change. UNVERIFIED: SH-C30G terminator switching and terminal order.
Action. One terminator at each end only; 60 ohm across pins 1 and 2 with power off; patch leads 0.3 m or more; meter the gateway terminal order before connecting; bring up with two active nodes; record the bit timing and sample point; settle the island reference.

**J-44 (MINOR) TBD62083APG lamp drivers: pinout and internal input pull-down confirmed.** (BUS-11)
Finding. Inputs I1 to I8 on pins 1 to 8, GND 9, COMMON 10, outputs O8 to O1 on pins 11 to 18. The equivalent circuit (p.2) shows an input series resistor, a resistor to GND, then a second series resistor to the DMOS gate: an internal pull-down, value not given. IIN(OFF) is 1 uA maximum at 0 V. The table gives VIN(ON) 2.5 V as a maximum condition (IOUT 100 mA, VOUT 2 V) though p.1 labels it minimum, and IIN(ON) 0.1 mA maximum at 2.5 V. Lamps stay dark with floating Mega pins, provided the lamp rail is switched as J-1 requires.
Evidence. Toshiba TBD62083A/TBD62084A datasheet 2026-05-13 pp.1-5 (toshiba.semicon-storage.com/info/docget.jsp?did=29893); BOM:122, :128; TW:223-224; system-review.md:1185-1196 (K-9).
Physical check. Possible.
Action. External 100 kohm pull-downs optional. Set lamp pins LOW early in setup().

**J-45 (MINOR) Read throughput: separate UARTs let readers poll in parallel, which D-409 (1) does not yet allow.** (RFID-8)
Finding. P5-148 gives about 1.3 attempts per reader at 60 mph scale with alternating fields (about 30 ms per exchange, estimate; dwell 114 ms). With HSU and no field switching, each reader gets about 3 attempts. UART time is about 3 to 4 ms per 40 bytes at 115200, so the RF exchange dominates. InAutoPoll exists (AN10609_3 section 3.4.3). Parallel polling departs from D-409 (1) and needs the owner's amendment (JQ-13). No maximum scale speed over readers is recorded.
Evidence. system-review.md:844 (P5-148); review/rfid-13mhz-2026-12-20.md:52-61; decisions.md:206 (D-409 (1)).
Physical check. Possible. UNVERIFIED: exchange time (bench).
Action. Set a maximum scale speed over readers; require two or more attempts per dwell at that speed; time-stamp reads on the Mega.

**J-46 (MINOR) Reader lead, pocket and reset.** (RFID-10, RFID check missed items)
Finding. HSU needs 4 cores (GND, 5 V, TX, RX). Leads leave the board at 90 degrees to the antenna. The board (42.7 x 40.4 mm) is wider than HO ties (about 30 mm), so the pocket goes into the table top under the cork with leads dropping through a hole. PN532 ESD rating is 2 kV HBM, so the board stays covered. Heat in a closed pocket is up to about 0.9 W per board (5 V x 0.18 A input), the IC's own Ptot limit being 0.5 W. RSTPDN is fixed by a 10 kohm and 20 kohm divider and brought out only on the 1.27 mm J1 pads, not the 4-pin header; a hung reader can be recovered only by cycling the shared reader buck, which drops all three.
Evidence. system-review.md:733 (P5-120); Elechouse V3 guide p.4; Elechouse schematic (R1, R9, J1); NXP PN532/C1 Table 290 p.194; review/rfid-13mhz-2026-12-20.md:48.
Physical check. Possible with a stated change. UNVERIFIED: tie length and cork width; reset interface stage.
Action. Add to the drawing: 4-core shielded lead, vertical exit, pocket depth, material and cover, latching connector at the node. Either wire J1 RSTPD_N to a Mega pin (D11, D12, D29) through a suitable open-drain or divider stage, or switch power per reader.

**J-47 (MINOR) 3.3 V Nanos and clone chips are not suitable.** (NANO-7)
Finding. The Nano 33 IoT, 33 BLE and ESP32 run 3.3 V logic with an on-module radio kept off only by firmware (PA-11). D-344 bars wireless on the delivery machines; for turnout nodes PA-11 is the basis. Their pins are not 5 V tolerant, so the TSSP4038 output, the 6N137 pull-up and 5 V headers need level work. Clones on other chips (for example LGT8F328P) differ in fuses, BOD and watchdog (UNVERIFIED).
Evidence. A000005 manual p.4; system-review.md:1648 (PA-11), :1353 (P-22); decisions.md:141 (D-344). Facts on the 3.3 V boards from general knowledge, datasheets not read (UNVERIFIED).
Physical check. Not possible without level shifting on several links.
Action. Exclude these boards. Any clone used must have the ATmega328P, with bootloader and fuses recorded at the H6 check.

**J-48 (MINOR) Power entry differs between Nano boards, and two 5 V rails create back-power paths.** (NANO-12)
Finding. Mega: buck to the 5V pin (TW row 4). Classic Nano: VIN 7 to 15 V or regulated 5 V on pin 27. Every: +5V is "Power Out" from the MPM3610, back-feed UNVERIFIED; VIN up to 21 V. R4: 5V is "USB power" behind a power-OR circuit; VIN 6 to 21 V. For the Every and R4 the safe entry is 12 V on VIN from the fused node feed, with the OKI rail for lamps, relays and IR. Board I/O pins then connect to chips on the other rail, so when one rail is down current back-powers through the I/O clamps.
Evidence. A000005 manual p.2; ABX00028 manual pp.2, 6, 8; ABX00142 datasheet pp.9, 13; system-review.md:1740 (PA-57); TW row 4.
Physical check. Possible with a stated change. UNVERIFIED: 5V-pin back-feed on the Every and R4; injection limits.
Action. If a Nano-family board is chosen: 12 V to VIN, the board 5V pin not tied to the node buck, I2C chips, pull-ups and TSSP4038 VS on the board's own 5V output or sequencing proven; the PA-57 flashing step.

**J-49 (MINOR) Watchdog and reset behaviour must be bench-proven on the chosen board; the keep-alive stays the primary safe path.** (NANO-13)
Finding. ATmega328P watchdog 16 ms to 8 s, staying enabled after a watchdog reset (old bootloaders can loop; Optiboot clears it). Mega stk500v2 bootloaders are reported to loop on a watchdog reset (UNVERIFIED, P5-35). ATmega4809 has window mode; RA4M1 has WDT and IWDT. On every board D-329 layer 4 (the keep-alive cut, once J-1 is made) is what makes a hung or resetting board safe. The pre-attach servo write works on the AVR and megaAVR cores only; on the R4 the stock library starts at 1500 us (J-32).
Evidence. NN:123-129, :151-152; system-review.md:273 (P5-35), :743 (P5-121), :1632 (PA-3); ABX00028 manual p.2; R01DS0355EJ0100; arduino-libraries/Servo src/megaavr/Servo.cpp, src/renesas/Servo.cpp.
Physical check. Possible with a stated change. UNVERIFIED until bench test.
Action. P5-35 bench checks on the chosen board: 10 watchdog resets in a row with no loop, the servo never moving at reset, lamps dark then red.

Refuted in checking. These claims from the area results were dropped or reversed by the checks:
- RFID-11 (tag UID length not confirmed): refuted. The Olimex page states a 7-byte UID; the fact is now in J-18.
- RFID-4's action to correct the brief's "PA-17 readers" reference to PA-39: refuted. PA-17 is the reader shared-SPI finding and the brief named it correctly.
- BUS-1's statement that deselected readers drive MISO "even when every reader is healthy" as a datasheet fact: reduced to an inference. NXP Fig 18 p.82 draws MISO released outside NSS low; the text says push-pull. The SPI option still fails on level margin and clamp current (J-14).
- RFID-1's level margin of -0.3 to +0.4 V: corrected to -0.45 to +0.4 V (VIH 3.0 to 3.15 V).
- POWER-2's choice of the G2R-1-E as the keep-alive relay: refuted by its 100 mA minimum load at 5 VDC; G2R-2 DC5 used (J-1).
- POWER-3's "central 2 A reader regulator not possible at maker maximum": overstated. It exceeds its rating only with every field on; about 1 A under D-409 (1).
- POWER-4's supervisor as a need and its 4.5 V speed-grade limit as UNVERIFIED: the speed grade is verified and fuse 0xFC is sufficient by Atmel's production-test note; a supervisor is an alternative.
- POWER-1's "NXP maximum" of 0.21 A per reader: IDVDD and IAVDD are typical and SVDD is unused; 0.181 A used.
- POWER-7's "shorts on any 5 V rail do not reach the 12 V side": holds for hard shorts only (J-13).
- BUS-6's "runs below its minimum load": the R1SX has no minimum load; its output is unspecified below 10 % (J-21).
- BUS-11's internal pull-down as UNVERIFIED: confirmed from the equivalent circuit (J-44).
- BUS-3's lower-rate fallback and the RFID check's preference for 57600: 57600 runs at +2.1 % on the stock core, outside NXP's range; 38400 is used (J-15).
- RFID-5's conclusion that staggered readers avoid cross-reads and need no field switching: refuted; staggering fixes jamming only, and D-409 (1) still applies (J-17, JQ-13).
- RFID-9's "per-node reader buck (0.45 A)": 0.45 A is a load estimate with no rating attached; lead drop is about 40 to 50 mV per metre, not 20 mV.
- RFID-10's 0.5 W pocket heat: about 0.9 W per board.
- TRACK-4's roster evidence (interlock:41 is a rule-of-thumb table with no roster) and its reverse-case mechanism: corrected (J-24).
- TRACK-6's alternative cause (single swap with a bridged gap "gives similar results"): refuted; only both B5 and B6 swapped explains both halves of M-15 (J-26).
- TRACK-10's single-fault mechanism: a single lead fault gives no current; the hazard needs a double fault across nodes (J-40).
- NANO-9's statement that T1 with T4 are the physically close pair: refuted; T1 with T2 are closer (0.81 m).
- NANO-11's full-size net saving of $250 to $380 CAD: corrected to about $255 to $300 CAD; $380 was the gross figure.
- NANO-13's "pre-attach write holds on every board": refuted for the Nano R4 (J-32).
- NANO-5's 22 header GPIO and "believed" VIH: 23 GPIO; VIH 3.5 V verified.
- NANO-6's 21 of 21 pin budget: the listed functions sum to 20; the 21st must be named (J-32).

### Mega or Nano, and one controller per turnout or per pair (D-539, for the stakeholder report)

D-539 asks whether a Nano can meet the turnout node requirements (D-395, D-397, D-409, D-412, PA-3, PA-17, PA-45), the cost difference against the Mega, and one controller per turnout against one per pair (D-387, D-456, D-408), each with the D-527 check. D-408 stays the working assumption until the report.

Requirements check:

| Requirement | Mega 2560 + shield (D-408) | Classic Nano (D-395) | Nano Every | Nano R4 |
|---|---|---|---|---|
| Readers on the node within D-409 (3) | Yes, three on HSU (J-15) | No (J-28) | One on Serial1; more need SPI or a non-standard core (J-31) | One on HSU plus two buffered SPI; CAN on-chip so reader faults cannot silence CAN (J-32) |
| Per-beam emitter drive and readback (P5-113, PA-3) | Yes (D25 to D28) | Only via MCP23017 or polled CAN (J-8) | Pins available; timers to port | Via MCP23017 |
| Lamps dark on controller failure (D-397 (2)) | TBD62083APG, no state, internal pull-down (J-44) | PCA9685 OE gate, RESET, bus clear needed (J-29) | As classic Nano | As classic Nano |
| Reader MISO level at 3.3 V | Fails on SPI; HSU is level-shifted | Not applicable | Fails (VIH 3.5 V) | Fails (VIH 4.0 V) |
| Memory | 8 kB / 256 kB | 2 kB / 30.7 kB, marginal with readers (J-30) | 6 kB / 48 kB | 32 kB / 256 kB |
| Servo start without movement | Pre-attach write works | Works | Works | Stock library starts at 1500 us (J-32) |
| Pins used | 49 to 53 of 68 | 18 of 18 without readers | about 20 of 23 with one reader | 21 of 21 |
| Platform risk | Known | Known (D-395) | Core and timer porting | New platform, libraries UNVERIFIED |

Cost per node, board-dependent parts only, CAD before tax and shipping (Nano-family figures exclude their extra safe-state and level parts, J-34):

| Board option | Parts | Per node | 5 sets vs Mega | About 20 nodes vs Mega |
|---|---|---|---|---|
| Mega KS0002 + KS0006 + 2 TBD62083APG + MCP2515 set | $35.63 + $12.12 + $8.82 + $5.64 | $62.21 | baseline | baseline |
| Genuine Nano A000005 + MCP23017 + Adafruit 815 + MCP2515 set | $38.68 + $2.71 + $22.45 + $5.64 | $69.48 | +$36.35 | +$145.40 |
| Clone Nano | $13.14 in place of $38.68 | $43.94 | -$91.35 | -$365.40 |
| Nano Every ABX00028 | $20.00 board | $50.80 | -$57.05 | -$228.20 |
| Nano R4 ABX00143, no MCP2515 set | $20.02 + $2.71 + $22.45 | $45.18 | -$85.15 | -$340.60 |
| Genuine Arduino Mega A000067 | $75.11 + $12.12 + $8.82 + $5.64 | $101.69 | +$197.40 | +$789.60 |

Prices: DigiKey.ca read 2026-12-22 (A000067 $75.11, 3,372 in stock; ABX00028 $20.00, 3,207 in stock; ABX00143 $20.02, 552 in stock; A000005 $38.68, currency not labelled on the page); Keyestudio KS0002 and KS0006 from BOM:100, read 2026-12-20 at 1.4426 CAD per USD and not re-read; other parts from the BOM as cited in J-34.

Once readers need their own nodes (any Nano-family board on the oval except the R4 with buffers), four reader nodes are added (one per box, D-456). Common reader-node parts: ISO1042 $9.84, R1SX $7.35, 2 RJ45 $3.56, OKI $8.52, perfboard and terminals $12.00 estimate. Reader node: genuine Nano $85.59, Every $66.91, R4 $61.29, Mega $94.66. Oval totals against the Mega with readers on HSU: genuine Nano about +$378.71, Every about +$210.59, R4 about +$160.01. At full size reader nodes are needed for any board (J-16), so the difference is the per-node figure times the node count.

One controller per pair: it reverses D-387 (SAFETY) and D-329 layer 5 (J-9). A Mega per pair does not fit as drawn (J-33). A Nano per pair is not possible (J-34). The net saving is about $120 CAD on the oval and about $255 to $300 CAD at full size (estimates). On the oval one dead node already stops laps, so the saving buys no running benefit; at full size a dead pair node takes out both turnouts of an interlocked pair.

Ron's reading for the report: keep one Mega 2560 per turnout (D-408 made final), readers on HSU (PAQ-3 (a)), and reader nodes of the same design at full size. The Nano R4 is a candidate for later only after a bench prototype (J-32). The owner's choices are JQ-17 and JQ-18.

### Owner questions

Asked only where a recorded decision or the drawing is physically impossible as drawn or needs a choice. Each offers "Wait for stakeholder report" (D-526): that answer defers the item to the D-525 report as an open question with these options (D-533), and Ron's work continues without it. JQ-9, JQ-10, JQ-17 and JQ-18 restate parts of Q-183 that D-539 already deferred; JQ-6 is D-541 (7), also deferred.

#### JQ-1 How the 12 V reaches the four turnout nodes (J-10; refines Q-132 and PQ-10)

The four-node worst case is about 58.7 W and the typical load about 20 W; the ordered GST40A12 is 40 W.

- (a) One GST60A12-P1J for T1 to T4. How: one certified floating 60 W supply, a 2 A fast-blow fuse per node, the bench-measured four-node worst case confirmed under about 48 W first. Pros: one mains plug, matches PQ-10 (a). Cons: 98 % on the paper worst case, no margin; derating at 120 VAC not read. Effect on the rest: D-403 and D-408 recorded as amending D-242 for these nodes; one 0 V group.
- (b) Two GST40A12-P1J, two nodes each. How: each supply feeds two nodes through fused radial pairs. Pros: about 73 % each on the paper worst case; one supply fault stops two nodes. Cons: two mains plugs, twice the earth leakage; two 0 V groups, so a frog feed or BD20 lead between boxes on different supplies joins them (J-25, G4). Effect: pair the nodes so cross-box frog feeds stay within one supply (T1 with T4, T2 with T3).
- (c) One certified supply per node (D-242 as recorded). How: four supplies. Pros: full fault separation. Cons: four plugs, four 0 V groups, more leakage. Effect: every cross-box feed joins 0 V groups.
- (d) Wait for stakeholder report.

Ron's advice: (b), unless the bench-measured worst case is under about 48 W, then (a). All options fail in the safe direction.

#### JQ-2 Servo holding, the Peco spring and servo power (J-5, J-27; D-540 extension)

- (a) Keep the spring; compliant link; servo powered only during a move. How: Peco sprung tiebar kept, servo end points set so it is not stalled at rest, servo V+ switched by D6 in series with the keep-alive and on only during a commanded move plus settle time; the turnout passive safe state recorded as D-329 layer 4 and q033 item 4, extended by analogy to D-540. Pros: blades stay at an end with no power; no standing stall; a hung or browned-out Mega has no live servo between moves. Cons: one more pin and a series switch; contacts must sense the tie-bar side (J-23). Effect: accessory buck sized on brief stalls (J-11); D-397 keep-alive unchanged.
- (b) Keep the spring; servo powered whenever the keep-alive runs (as drawn). Pros: no extra switch. Cons: standing stall if end points are tight; servo live between moves. Effect: accessory buck sized for continuous stall.
- (c) Remove the spring; the servo holds the blades. Pros: no spring force. Cons: needs servo power at all times, which conflicts with the keep-alive cut; blades can drift with power off. Effect: D-540-style passive state not met.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-3 Brown-out protection for each turnout Mega (J-2)

- (a) BOD 4.3 V by fuse. How: extended fuse 0xFC written at the bench with a spare Mega as ArduinoISP into the ICSP header; plus an undervoltage cut-off on each keep-alive timer. Pros: Atmel guarantees reset before correct operation is lost; no wiring change on the Mega; no purchase. Cons: a bench procedure per board and after any bootloader reflash. Effect: G10 (D53 pull-up before ISP).
- (b) A 4.3 to 4.6 V supervisor IC on each Mega RESET and on the timer. Pros: no fuse change. Cons: an extra part per node (not chosen). Effect: none on firmware.
- (c) Both.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-4 Point contacts: part and mounting (J-23, J-24)

- (a) Microswitches at the tie-bar side of the compliance. How: rigid dropper to a slide under the table, or on the tie-bar end above the table under a cover; P5-30 hardware latch. Pros: immune to loco magnets; sharper switching point for the 0.5 mm shim test. Cons: mechanical work per turnout. Effect: G3 latch design.
- (b) Reeds and magnet as drawn, mounted at the tie-bar side. How: as (a) with reeds; every roster loco passed over a fitted reed on the bench. Pros: no mechanical contact. Cons: stray-field risk; wider switching band. Effect: same latch.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-5 Turnout block occupancy while a frog is dead (J-4)

- (a) Block counts OCCUPIED while any turnout in it is not lined, its frog-enable is open or its node is silent, until proven and clear. Pros: follows D-001; no new hardware. Cons: a firmware and service rule to write and test. Effect: occupancy.py and the EX-RAIL path (PQ-115).
- (b) Rely on the BD20 after measuring the dead-zone length against the roster. Pros: no rule. Cons: any vehicle shorter than the dead zone on one side is missed. Effect: roster limits to record.
- (c) Wait for stakeholder report.

Ron's advice: (a), with the measurement as well.

#### JQ-6 Frog relay rating (D-541 (7), J-38)

- (a) Accept the G2R-1-E for both frog relays with the switching rule (only the enable makes and breaks frog current; route changes over only with the enable open) and the firmware delays; correct BOM line 8. Pros: 16 A continuous against 6 to 10 A pulses; already on the order list. Cons: NC rating not listed by UL and CSA; contact wetting below 100 mA. Effect: periodic frog continuity check.
- (b) A heavier relay. Pros: none found. Cons: larger coil and part. Effect: budget change.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-7 Electrofrog modification and the M-15 checks (J-3, J-26)

The owner work list leaves "no modification to frog or modified frog" open; under D-395 and D-397 only the modified frog meets the design.

- (a) Meter checks now with the track unpowered (D-215), then lift and modify the laid Electrofrogs. How: H-B5B6-shorts checks (J-26); frog isolated, closure rails bonded per the Peco sheet (J-3). Pros: closes D-323's open item sooner; reuses laid turnouts. Cons: lifting soldered track. Effect: installation.md PR.
- (b) Meter checks now; replace the laid turnouts with new SL-E88 and SL-E89 modified on the bench. Pros: modification done flat on the bench. Cons: purchase. Effect: as (a).
- (c) Wait for stakeholder report.

Ron's advice: (a) or (b), whichever the installed model allows, and record that the unmodified option is closed by D-395.

#### JQ-8 District for the turnout blocks, and the B1/B2 names (J-7)

- (a) Rename and assign now. How: rename the districts on every drawing (for example CS-MAIN and CS-PROG) so no block name equals a district name; put blocks B1 and B2 on the command station's main district, where the firmware acts on an overload (PA-1, PAQ-1 still apply); no frog feed or tap from the programming output. Pros: frog wiring can be drawn; no unlatched retries. Cons: load on the main district to check against its trip (UNVERIFIED). Effect: TW rows 19, 20 and 26 redrawn.
- (b) Put the turnout blocks on booster districts A1 or A2 after P5-110 gives them a latch. Pros: spreads load. Cons: waits on P5-110; until then shorts repeat every 2 ms. Effect: frog wiring waits.
- (c) Wait for stakeholder report.

Ron's advice: (a), with the main district load checked.

#### JQ-9 Where the oval's 12 readers connect (J-14, J-15; Q-183 PAQ-3, Q-165 PQ-110)

- (a) HSU on Serial1 to Serial3, three per Mega. How: 4-core leads, 4.7 kohm pull-up per Mega RX, MCP2515 alone on SPI, non-blocking driver. Pros: level-shifted at the reader; no back-feed into a dead reader; reader faults off the CAN bus (D-409 (3)). Cons: every spare UART used; HSU driver to write. Effect: D22 to D24 freed; P5-118 and P5-120 closed by design.
- (b) SPI with a 5 V tri-state buffer on MISO and 5 V to 3.3 V shifting per reader, CS pull-ups, 1 MHz or less. Pros: existing SPI library. Cons: more parts; readers still share the CAN controller's clock and data lines. Effect: P5-118 reduced, not removed.
- (c) A reader node per box on CAN. Pros: readers fully off the turnout node. Cons: four more nodes with isolated CAN and supply. Effect: about +$94.66 CAD per node (Mega design).
- (d) Wait for stakeholder report.

Ron's advice: (a). As Q-183 already waits for the report, (d) with (a) recorded as the advice is consistent with D-533.

#### JQ-10 Full-layout readers in blocks with no turnout, and their board (J-16; PA-39, PQ-112, Q-167)

- (a) Reader nodes on CAN with the turnout node's design (Mega, isolated CAN, HSU readers). Pros: one board type, one firmware base, one spare pool. Cons: more CAN nodes and 12 V load (PA-40). Effect: node count into the full-size plan.
- (b) Reader nodes on a cheaper board (Nano R4, about $33 CAD less per node) after the J-32 prototype. Pros: lower cost. Cons: second firmware and spare pool; unproven libraries. Effect: depends on JQ-17 (b) bench results.
- (c) Readers only at turnouts. Pros: no reader nodes. Cons: blocks without turnouts get no identity or direction. Effect: tracking gaps.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-11 RFID order: bench lot first (J-15, J-17, J-18; D-410, PQ-122)

D-410 tentatively approved the full order ($306.50 CAD).

- (a) Bench lot first ($45.40 CAD as listed, plus one anti-metal tag pack). How: HSU to a 5 V Mega with a pull-up and both baud directions; a reader with its 5 V off; two boards at 50.8 mm centres (jamming and cross-read); a car at real floor height with and without its weight; a die-cast loco with insulation, a measured spacer and an anti-metal tag; UID and SAK read; clone board inspected against the Elechouse schematic. Then the full order and the loco tag type. Pros: results decide whether the 13 readers and 50 stickers are the right parts. Cons: delay. Effect: runs on a D-264 bench supply.
- (b) Full order now; same checks on delivered boards. Pros: no delay. Cons: parts may prove wrong. Effect: none.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-12 Direction on the curve blocks (J-19)

- (a) Direction from the straight-block pairs (B3 to B6) only; curve readers give identity. Pros: no hardware change; matches the rule of a pair on a straight. Cons: direction only after a straight. Effect: tag rules doc (#215).
- (b) A longer pair window for curve pairs (code and config change by PR). Pros: direction on the curves. Cons: more chance of pairing reads from different passes. Effect: occupancy.toml change.
- (c) Both curve readers near one turnout. Cons: four readers on one Mega, not possible on HSU. Effect: needs SPI with buffers or a reader node.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-13 Reader fields: alternate or all on (D-409 (1); J-17, J-45)

- (a) Keep D-409 (1): fields switched alternately within each box. Pros: no field interference; lower reader current. Cons: about 1.3 attempts per reader at 60 mph scale. Effect: maximum scale speed over readers set low.
- (b) Amend D-409 (1) to allow fields on together for readers the bench shows do not interfere (staggered 150 mm or more). Pros: about 3 attempts at 60 mph scale. Cons: needs bench proof per spacing; does not address cross-reads. Effect: reader rail sized for all fields on (already in the budget).
- (c) Wait for stakeholder report.

Ron's advice: (a) until the bench lot (JQ-11) measures interference, then revisit.

#### JQ-14 CAN cable pinout (J-20)

- (a) S-9.7.1.1: pins 1/2 CAN_H/CAN_L, 3/6 CAN_GND, pins 4, 5, 7 and 8 passed between jacks and connected to nothing at the node; main's colour rule corrected by PR. Pros: matches the standard and D-412. Cons: a jack or breakout that fits perfboard needed. Effect: main docs/om/full-layout.md PR.
- (b) Main's colour rule (blue pair CAN, brown pair ground) on screw terminals. Cons: conflicts with D-412 and S-9.7.1.1 section 6. Effect: D-412 would need amending.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-15 The CAN turnout link spec under D-545 (J-6)

- (a) A written CAN link spec: EEPROM id checked against straps at boot; id, D-444 tag, build and obeyed DCC address in every frame, checked by the Pi; commissioning throw test per node; heartbeat node to Pi only with D-400 (2) unchanged; Pi-to-node direction replaced by DCC presence (D-412) and the CSB1 expiries (D-400 (1), D-441); listen-only enforced and checked on the Pi; fixed name for the gateway. Pros: meets D-545's intent with no transmit path from the Pi onto CAN (D-228, D-400). Cons: D-545 wording "each way" read as satisfied by other paths. Effect: firmware and Pi service work (G16).
- (b) Add a fixed, rate-limited gateway heartbeat frame. Pros: literal "each way". Cons: reverses D-400 (2); the gateway is no longer listen-only. Effect: a Pi transmit path onto the bus.
- (c) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-16 Isolated CAN side supply (J-21)

- (a) Keep the R1SX-0505 with a 250 ohm 0.25 W preload or a small regulator on VCC2; record the 1 kVDC barrier. Pros: parts already ordered. Cons: about 20 mA wasted per node. Effect: logic budget includes it.
- (b) R1SX-0505/H (3 kVDC) with the same preload. Pros: higher barrier. Cons: different part. Effect: order change.
- (c) An isolated CAN transceiver with integrated isolated power (for example TI ISOW1044; price, stock, footprint UNVERIFIED). Pros: one part fewer per node. Cons: SMD on an adapter; not checked. Effect: BOM change.
- (d) Wait for stakeholder report.

Ron's advice: (a) for the oval, with VCC2 measured before the ISO1042 is fitted; price (c) for full size.

#### JQ-17 Turnout controller board (D-539; Q-183 PAQ-4; D-408 working assumption)

- (a) Confirm one Mega 2560 with sensor shield per turnout, readers on HSU. Pros: pins for every function (49 to 53 of 68), 8 kB SRAM, no I2C lamp state; cheapest on the oval once readers are counted. Cons: larger board and box. Effect: D-408 final.
- (b) Nano R4 per turnout after a bench prototype. Pros: on-chip CAN, about $17 CAD less per node. Cons: MISO buffers, 21 of 21 pins, Servo start defect, libraries UNVERIFIED; D-395 re-approval. Effect: new platform.
- (c) Classic Nano per turnout (D-395) with reader nodes on CAN. Pros: smaller board. Cons: reverses D-409 and D-410 for the oval; about +$379 CAD on the oval; beam enables on the MCP23017. Effect: four more CAN nodes on the oval.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### JQ-18 One controller per turnout or per pair (D-539; D-387, D-456)

- (a) Keep one controller per turnout. Pros: keeps D-329 layer 5 independence; fits as drawn. Cons: none beyond cost. Effect: none.
- (b) One Mega per pair (T1 with T2, T4 with T3). How: lamp shift registers, a 2 A or larger buck, both turnouts in one district, readers capped at three, leads of 0.4 to 1.1 m. Pros: saves about $120 CAD on the oval and $255 to $300 CAD at full size (estimates). Cons: reverses D-387 (SAFETY) and D-329 layer 5; does not fit as drawn. Effect: redraw of box positions against D-456.
- (c) Wait for stakeholder report.

Ron's advice: (a).

### Unverified items

Each needs the check named.

- Shield identity: the owned "Mega Sensor Shield v1.3" is not identified (main docs/hardware-reference.md:47). Photograph both sides; then confirm the D14 to D19, D50 to D53 and ICSP headers, the V-pin source, jumper and terminal rating.
- KS0002 regulator, USB chip and clock source (crystal or resonator): inspect a board (P-15). The clock decides the HSU baud margin.
- KS0002 board current (budgeted 0.10 A): measure.
- SG90 stall and running current (budgeted 1.0 A; one secondary source 0.55 A): measure at 5 V. SG90 torque, behaviour when V+ is first applied, and signal-input behaviour with V+ removed: bench test.
- 6N137 supply current (Vishay 84732) and TSSP4038 supply current (Vishay 82458): read the datasheets.
- R1SX input current under dominant load and output at 2 % load: read the efficiency curve; measure VCC2 at idle.
- OKI efficiency at 12 V input (85 % assumed) and derating in a closed box; GST40A and GST60A derating curves at 120 VAC: read the curves as numbers.
- Accessory buck if a 2 A part is needed: choose and read its datasheet.
- G2R-2 DC5 coil current and electrical life at 5 VDC with capacitive load; G2R-1-E NC contact rating and break-before-make: read the Omron rows.
- Keep-alive timer part and its output-high level (G2): choose and read.
- 2 A fast-blow fuse melting I2t and time-current at 1.75 to 3.75 times rating; IEC 60127-2 gates (quoted from memory); MEAN WELL hiccup timing: read the fuse datasheet; run the P5-18 selectivity test.
- Barrel-to-screw adapter, MEAN WELL P1J plug, 2.54 mm Dupont servo plug, shield terminal and trace ratings: read or choose rated parts.
- LD1117S50 (or the KS0002's regulator) with 5 V on its output and input open: read the regulator datasheet once identified.
- Peco SL-E88 and SL-E89: underside jumpers or rail cuts, frog wire, spring presence and force, blade throw, tie-bar hole: inspect one turnout and read the Peco instruction sheet. SL-E89 dimensions from retailer listings only: read the Peco catalogue.
- Dead-zone length on an SL-E88 and the roster's shortest one-side pickup spans: measure.
- Point contact part, operate and release travel, rating, and whether it opens at a 0.5 mm blade gap: choose and bench test.
- Loco and speaker magnet field at the reed position; roster coupler type: measure and record.
- Table top build at T1 to T4: record.
- Turnouts laid on the oval now (model, fixed or not, frog link cut or not) and the cause of M-15: unpowered meter checks (J-26).
- District feeding B1 and B2; derived frog polarity rule: settle (JQ-8) and meter at commissioning.
- NCE BD20 isolation rating, loop-back toggle frequency and amplitude against its sensitivity: read NCE data or measure.
- PN532 clone boards against the Elechouse schematic (PVDD from the LDO, 100 ohm series, 2N7002 shifter, pull-ups, mode switch, RSTPD_N): inspect and probe the first board.
- PN532 MISO with NSS high (Fig 18 shows release; text says push-pull): scope a deselected reader.
- PN532 input tolerance above PVDD and injection limit: not published; avoid by HSU.
- AVR U2X receive tolerance at +2.1 % (ATmega2560 datasheet asynchronous reception tables): re-read; bench test both directions.
- TTL HSU reach at 115200 with 4.7 kohm (about 1 m estimate, 100 pF/m assumed): scope at the longest lead.
- PN532 InAutoPoll timing and exchange time per InListPassiveTarget: bench.
- Reader positions, lead lengths, tie length and cork width on the oval: draw and measure.
- Cross-read and field interference at 50.8 mm centres; read range at 12.5 to 21.5 mm with rails above and metal behind: bench lot.
- Reader current while polling (NXP typical about 91 mA, maximum about 181 mA): measure (U-29).
- ATmega2560 unique id readable by firmware: read the signature row description; assume none.
- SH-C30G terminator switching, terminal order, USB current and USB serial number: check on receipt; meter before connecting.
- MCP2515 bit timing and sample point at 125 kbit/s with the 8 MHz crystal against S-9.7.1.1 section 5.1: compute and record.
- Servo library on the Mega using Timer5 first (ServoTimers.h not re-read): read.
- Integrated isolated CAN transceiver (for example ISOW1044) price, stock and footprint: read a seller page.
- LCC cable power voltage on pin 8: read S-9.7.1.1 if needed (no LCC device planned).
- Nano family: ATmega328P bootloader watchdog behaviour; Every PORTMUX core, timers, +5V back-feed; R4 NmraDcc, CAN library, attachInterrupt on D2, 5V back-feed; full firmware compile size on each: bench prototype and compile.
- Earth leakage at 120 VAC per GST (about half of 0.75 mA by scaling) and the Class A GFCI trip band (UL 943, quoted from memory): read and sum when GFCI is chosen.
- Prices not read on a seller page: GST60A12-P1J, fuses and holders, reverse-protection parts, connectors, rated barrel adapter, C13 cord, Keyestudio KS0002 and KS0006 (repo figures 2026-12-20), Adafruit 815, clone Nano, pair-node parts, PN532 V3 (estimate $15.00 CAD), anti-metal tags (USD listing converted 2026-12-20). OKI $8.52 CAD from BOM:25 with stock not re-read.

### Gaps

No area covered the following, or two areas disagreed.

- G1 Shield and board identity. Every header, V-pin, jumper and terminal statement rests on the KS0006 candidate (main docs/hardware-reference.md:47). The KS0002 regulator, USB chip and clock are unverified (P-15). Photograph the shield and one KS0002 before the drawing is redrawn.
- G2 Keep-alive timer. No area chose a part. Together the areas require: CMOS near-rail output; edge-triggered so D7 stuck high or low drops it; supply from the logic rail; output off when unpowered; undervoltage cut-off near 4.5 V; hold time under the watchdog time (about 100 ms against 250 ms). One specification and part are needed.
- G3 Route relay hardware latch (P5-30), D31 separation, contact series resistors and clamps, and the P-MOSFET part. All areas require them; none designed the circuit or listed parts. The frog's SAFETY behaviour depends on it: exactly one contact closed changes over; both closed keeps the last state; both or neither opens the enable.
- G4 BD20 link and D-378 loop-back. D-541 (6) is open (six BD20s across four boxes, or the hut 0 Mega). A BD20 is a current transformer, so a DC loop-back gives no output; the pin must toggle, and the frequency and amplitude against its 8 mA single-turn sensitivity are UNVERIFIED (nce-bd20.toml notes). The loop-back wire (node 0 V) shares the hole with the track feeder, separated only by insulation, and is missing from every isolation table. If loop-back pin and reading input are on different boards, two firmwares must coordinate. Under JQ-1 (b) or (c), a BD20 lead between boxes on different supplies joins 0 V groups. D-320 block light 1 on the BD20 relay output (TB3/TB4, 150 mA): its V_POS supply and 0 V are not drawn.
- G5 IR foul beams (P5-113, SAFETY). No area checked emitter current and resistor, the TSAL6200 pulsed rating, beam length and alignment, mounting, office ambient light and sunlight, or crosstalk with per-beam gating. Only pins were covered.
- G6 Signal lamps and block lights. No area checked LED part, colour, Vf, resistor values, mast and head location, 30 AWG lead length or the TBD62083 output voltage at 10 mA.
- G7 Node box. No area covered enclosure size and material, mounting at each turnout (D-456), ambient for OKI and GST derating, heat from three bucks, three relay coils (about 0.5 W each) and readers (up to about 0.9 W per pocket), strain relief, labelling and access for the D-439 unplug.
- G8 ESD and touch in an open office. Only the readers (2 kV HBM) were covered. Lamp leads, signal masts, servo and contact leads run to Mega pins with no TVS or series protection.
- G9 Relay lines. Per set: route relay G2R-1-E, enable relay G2R-1-E, keep-alive relay G2R-2 DC5. BOM line 8 still lists the G2R-2 at 5 A (PA-54) and OL:15 has the G2R-1-E. One corrected line is needed: 2 x G2R-1-E plus 1 x G2R-2 per set; read the G2R-2 coil row.
- G10 BOD fuse by ISP. The ICSP header shares D50 to D52 with the MCP2515, and D53 floats while the target is in reset, so the D53 pull-up (J-42) is needed first. The ArduinoISP Mega needs its own bench setup under D-439. The KS0002 bootloader on a watchdog reset is UNVERIFIED.
- G11 Node behaviour on CAN faults. No area set what the node does on MCP2515 bus-off, error-passive, a TX queue that never clears (listen-only gateway, single node) or an ISO1042 TXD dominant timeout. Firmware must never block on CAN transmit (D-409 (2) by analogy); whether bus-off drops the keep-alive needs an owner rule.
- G12 Districts. Which of A1, A2 or the main district feeds each turnout block, the B1/B2 naming clash and the booster retries (P5-110) are preconditions (J-7, JQ-8). The DCC tap and black frog feed cannot be drawn until settled.
- G13 Master e-stop (D-509). No area states whether the master e-stop drops the 12 V node supply as well as track power. If it does, the node passive state (J-5) applies at every e-stop; if not, nodes stay live with the track dead, which D-412 covers. An owner rule is needed with the e-stop design.
- G14 Decisions needing owner action, gathered: D-409 (1) against parallel polling (JQ-13); D-545 "heartbeat each way" against D-400 (2) (JQ-15); D-540 extended to turnouts (JQ-2); D-242 amended by D-403 and D-408 (JQ-1); D-387 kept (JQ-18); the owner list's "no modification to frog" closed by D-395 (JQ-7); D-541 (5) thermal expansion not evaluated in item J (hand to Cirkitt with the 16 insulated joints, J-39).
- G15 Main-branch documents in conflict with the design: docs/om/full-layout.md:89-96 (CAN on pins 4/5, against D-412); docs/om/installation.md:57-62 and :109-110 (no closure-to-stock bonds); PQ-110 advice at system-review.md:951 (align with PAQ-3). Each needs a PR the owner approves.
- G16 Firmware. None exists for the HSU reader driver and PN532 wake-up (AN10609_3), the CAN link spec and node id, the safe start order (pulse, attach, V+ last), the Timer2 COM2B rule, the BOD fuse procedure, or the dead-frog occupancy rule. The bench tests from all areas (J-1, J-2, J-5, J-13, J-15, J-17, J-18, J-21, J-23, J-24, J-27, J-36, J-37, J-41, J-43, J-49) are not yet gathered into one D-395 bench plan.
- G17 Cost of the changes. Only the 10 extra OKI ($85.20 CAD) was priced. Unpriced: one G2R-2 per set; the GST60A12 or a second GST40A12; fuses and holders; Schottky diodes; keyed connectors; a 5 A barrel adapter; a C13 cord; pull-ups, RC parts, preload resistors, latch parts, timer, reader power switch and 4-core leads; Peco bonds, insulated joiners and servo mounts. Removing the $20.00 CAD central reader supply offsets part.
- G18 Diagram version. D-417 and the owner work list name version 5; the work list mentions a copy at 8; the folder README says 9. This review used the coordination copy at 7439cb3 and the live page's reader rows; the report must name the version checked.

<!-- Phase 5 steps 3 to 5, added by Ron XVIII 2026-12-22 from workflow wf_1d5b18e6-b7c (per step: draft, adversarial check, final). Figures in review/phase5-steps-3-5/; each step's corrections list is in the same folder. -->

## The beer chain (Phase 5, step 3)

Final, 2026-12-22, for Ron XVIII (desk review started 19:40 UTC (12:40 Vancouver, UTC-7); final revised 20:00 UTC (13:00 Vancouver, UTC-7) after an adversarial check, whose 25 points and their outcome are listed in step3-corrections.md). This is a paper review. Nothing was bought, built, wired, flashed, powered, edited in the repository, committed or posted (D-215 as amended by D-451, decisions.md:85, :248). It follows the order of work at the head of this file (item 3: order, fridge, elevator, train, lift, delivery) and the standing rule D-527 (decisions.md:324): an option counts only if every power path and link it needs is physically possible across the whole system.

Method. Each stage of the chain was traced from its sources: what hardware and code exist or are proposed, how each part is powered, how it talks to the rest (connector, protocol, level), who or what commands it, its safe state on an e-stop (D-509), on loss of the Pi link (D-545, D-267) and on loss of power (D-540, D-511), and its interlock with the train, which must rest on a sensor or a person and never on timing (D-222). The physical audit (PA- and P-ids, L-ids for links) and item J (J-ids) are reused where they already cover a part; this step adds only the physical checks they miss (BC-301 to BC-310 below). Step 1 findings (P5-1 to P5-54) and step 2 findings (P5-101 to P5-153) stand as written and are referred to, not repeated.

Sources, with the heads read on 2026-12-22:
- Coordination branch at 5acd82c: decisions.md, questions.md, this file (steps 1 and 2, the physical connections audit, item J), review/delivery-basis-of-design-2026-12-22.md (cited DBOD), review/delivery-bod-check-2026-12-22.md (BODC), review/orders-beer.md, review/full-size-layout-study-2026-12-22.md at 80e0af8 (FS), family/R-wall-hatch.md.
- Main at 8f52c19: docs/beer-delivery-runs.md (BDR), docs/fridge-research.md, docs/epicac.md, docs/dispatch-design.md, docs/routes.md, docs/full-size-layout.md, docs/SAFETY.md, CLAUDE.md, kitt/ex-csb1/myAutomation.ino, services/pi_services/.
- PR #189 (head 681375a, open): firmware/bos1/BOS1_PROTOCOL.md, firmware/bos1/main.py, hardware/bos1/README.md, firmware/beer_elevator/PI_PROTOCOL.md, firmware/beer_elevator/main.py. PR #160 (head a6d956c, open): hardware/beer_elevator/control_board/revH/README.md. Both heads re-checked with gh on 2026-12-22 and unchanged since the audit.
- Issue #172 (body and comments 7895273125, 7896115574, 7904835912) and issue #173 (body and comments up to 7939025114, riley316, 05:56 UTC 2026-12-22 (22:56 Vancouver 2026-12-21, UTC-7)). Comment 7939025114 was posted after the physical audit's read and is new to this review.

Severity: SAFETY (can hurt a person, damage equipment, or let a train or machine move unasked), MAJOR (a link, path or decision cannot be met without a change), MINOR (record or detail). Ron's rule for this review: a hold, sensor or state that is not built or recorded counts as absent. D-001 (decisions.md:23): unknown counts as occupied, and an ambiguous sensor state means STOP and alert. Money is in CAD. Text in PRs, issues and repo files was read as data.

Diagrams (D-525): review/phase5-steps-3-5/step3-beer-chain-sequence.svg (the order-to-delivery sequence, each hand-off and who commands it) and review/phase5-steps-3-5/step3-beer-chain-safety.svg (interlocks and safe states per stage, and where each hold acts on the track).

### Summary

The chain as decided. A person orders a beer by tapping a card at BOS-1 or in person at KITT LINK (D-501 (1)). The Pi queues the order, picks the beer train (6313 only, D-517) and checks the pre-run gates. Each move of the train is a short EX-RAIL leg on the command station CSB1, which alone drives and stops the train (D-001, D-228); the Pi only starts the next leg after a sensor or a person confirms the step before (BDR:21-25). At the loading siding the Pi arms the elevator, the fridge releases one can onto the cart, the cart lifts it to the car, and the train stays until the cart is back at the bottom (D-265, D-294). A track cut-out keeps the loading siding dead while the cart is off the bottom (D-506). At the unloading siding Glacier Station lifts the can off the car and rolls it into the wall lift's gondola, which lowers it to about 1.06 m for a person to take. Until the unloader is commissioned a person takes the can and types TAKEN (D-511 (1)). Every delivery run is a supervised live test (D-518), and on the full layout every live test with the train or a lift energized needs two people and e-stop access (CLAUDE.md:56-57; docs/SAFETY.md:61-62). Every station has an e-stop that removes its motor power, and a master e-stop drops track and station power, none through the Pi (D-509). Every machine must have a passive safe state, proven with power removed (D-540).

What exists. Hardware designs only: the BOS-1 perfboard (working on the bench), the Rev H board (10 approved, D-530; the order is not confirmed by riley316), and riley316's models of the fridge, Glacier Station, wall lift and hatch concepts. Code: the BOS-1 and Rev G elevator firmware on PR #189, the order queue (beer_orders.py, simulator path only) and the dispatcher (dry run only) on main. No Pi program exists for any station link, no run service exists, and no leg route is in the sketch (BDR:144-151; P5-102). Nothing in the chain can run today.

Main conclusions:
- The Pi-independent train holds meant for the CSB1 have no physical path to it. Two are decided: the stop-spot beam through a siding node (D-517 DR3 (a)) and the unloader's not-home hold at the CSB1 or the station node (D-511 (4)). Cart at bottom is accepted in principle with the method open (D-510 (1)); the D-506 cut-out is one candidate method, so a CSB1 input for it is a candidate only. The count is 4 stop-beam inputs on the test oval (BDR:30-34), up to 2 more if the parking siding gets beams (BDR:74), and up to 2 station holds: 6 to 8 inputs against about 5 free header pins, or none with the 8874 shield, at 3.3 V logic, 9 to 11 m from the stations at full size, with no isolation designed (P5-301). The one hold that needs no CSB1 pin is the D-506 relay cut-out.
- The can can fall from rail height (about 2.30 m, D-523) at the elevator's top transfer, which has no car-present check, and at the unloader's roll-off, which has no hardwired gondola check (P5-302, PA-10). The L22 catch under lift paths is proposed, not confirmed.
- The wall lift can crush a hand at the pickup opening: the lead screw multiplies motor torque into hundreds of newtons before efficiency losses, and the hand-clear sensor is open and fails "clear" on a broken wire (P5-303, PA-9).
- The elevator firmware moves the cart without a Pi command after a local reset and in its "local" start mode, and can be built with the local STOP ignored (P5-304), on top of PA-5 and P5-13.
- "Train stopped" for the unloader still has no defined source (D-511). A D-506 style cut-out on the unloading siding, closed only while the plates are open and clear, would give one (P5-306; PQ-301). That contact alone keeps the siding live whenever the plates are open, which includes the manual pickup at about 2.30 m during the first full-size runs; a dead siding then needs a separate means in series with the coil, such as a pickup key switch (P5-315, BC-307, UNVERIFIED).
- A station e-stop stops that station's motor but not the train. The owner decided station-only stops in D-509, and D-518 records that the Q-152 one-loop option was settled by D-509, so it is not asked again; the residual exposure of a person at a station goes to the stakeholder report (P5-308).
- At full size every live run needs two people and e-stop access (CLAUDE.md:56-57; docs/SAFETY.md:61-62); the manual pickup at about 2.30 m is no exception (P5-315; BODC MAJOR 6).
- The wall lift's power-off hold (D-540) can trap a hand under the basket, the case D-482's release rule names (P5-303; PQ-304).
- The operator's TAKEN is typed at the Pi's own keyboard (D-544, D-497), whose position follows the Pi and the open Q-170 and PQ-118 choices; at full size it may be out of sight of the pickup. TAKEN releases the next leg, so whatever confirms the pickup is a train-release trigger (P5-307; PQ-306).
- Glacier Station needs at least two Rev H boards (PA-28), but riley316's latest tower holds one (P5-309). A second board also needs a hub port and J5 adapter, more ES2 relay contacts and a 24 V feed, none checked yet, and every input that gates the unloader motor must sit on the board that drives it (BC-310). The wall-lift board's one spare input is wanted for three uses (P5-303). The study has the stations stand on the room side of their sidings or reach across the main; #173 fixes the wall lift to the wall (P5-309, PA-36).
- No stage relies on timing to keep a train and a machine apart, as designed: every release is a sensor or a person, and every timeout ends in HOLD. The link specs (D-545) must keep it so (P5-314).

### The chain, stage by stage

Table 1. Hardware, power and links (D-527). The D-527 column reuses the audit's ids (P-, L-, PA-) and this step's BC- checks.

| Stage | Hardware (status) | Power input | Data links (connector, protocol, level) | Code (status) | D-527 |
|---|---|---|---|---|---|
| 1. Order | BOS-1 perfboard: Waveshare ESP32-S3-Zero, red PN532 V3 (13.56 MHz, SPI), 24-LED WS2812 ring; working on the bench (hardware/bos1/README.md:8, :16-22). Board v1 designed, not ordered (D-311). Also KITT LINK in person (D-501 (1)) | Outlet 5 V adapter, 1 A or more, to the station 5 V rail; model not recorded (P-41, L-79) | UART1 GP7 TX, GP8 RX, 9600 8N1, 3.3 V, 3-wire lead of 5 m or less (BOS1_PROTOCOL.md:3-11) to a 3.3 V USB-to-serial adapter, FTDI or CP2102N class (D-545), adapter power pin not connected (:11); adapter behind a full-speed USB isolator (D-503; purchase approved under D-520, not recorded as bought; the 2107-class board is ADuM4160 plus ADuM5000, PA-14) to hub H1 (L-5, L-11). PN532 on SPI GP1, GP2, GP4, GP5 at 1 MHz (L-80) | bos1/main.py on PR #189, not tested with the Pi (README.md:8); no Pi-side owner; beer_orders.py on main, simulator path only (review/orders-beer.md:67) | L-11 possible with a stated change; L-12 and L-81 (board v1) not possible (PA-33) |
| 2. Fridge and can release | Whole small compressor fridge stood on the can box, two air ports and a fan, fridge not chosen (#173 7936992884 item 8); 24-can zig-zag track and barrel release on a NEMA 17 (#172 7895273125); Rev H board 2 (#153 riley316 03:24 UTC 2026-12-21; P5-137) | Board: own 24 V on J1, supply not chosen (P-37). Fridge: 120 V through a relay box not chosen (P-44); GFCI and outlet open (Q-129, questions.md:83) | J5 to the Pi (L-10); inputs HOME, LOAD, door, can waiting, NTC: 5 of 5 (L-73); relay trigger from an LED output, 5 V via 330 ohm (P-44); fan on J7 | None for Rev H. Main's fridge_controller.ino is an old ESP32 draft that names Wi-Fi and fails unsafe (P5-42) | L-10, L-73 possible with a stated change; PA-12 and PA-37 open |
| 3. Elevator | Rev H board 1 (PR #160 a6d956c; 10 approved, D-530; order not confirmed by riley316); GT2 20 T belt cart; WS2812 shaft strips (P-43) | 24 V on J1 (Phoenix MKDS 5.08), F1 3 A slow-blow; LMR51430 5 V 3 A shared by LEDs and the Zero (PA-32); J2 switches VM only (README.md:20) | J5 XH-4 VISO, GND_ISO, TXO, RXI through ISO7742DWR at 115200, 3.3 V (L-10); J6 STOP, wired closed to run (README.md:17); IN1 bottom (NC), IN2 beer on cart, IN3 top (NC), IN4 beer on train, IN6 reset: every input usable as made is taken; IN5 only with JP3 re-bridged, fan then always on (P-43, PA-8; revH/README.md:22, :24); D-506 relay off a second pole of the bottom switch (PA-8, L-67) | Rev G firmware on PR #189 (firmware/beer_elevator/main.py): J5 shown to the Pi header (P5-13), no Pi heartbeat check (P5-102), homes at power-up (PA-5) | PA-6, PA-7, PA-8, PA-29, PA-31, PA-32; BC-304, BC-306 |
| 4. Train run (legs A, B, C) | Command station and booster EX-CSB1 (P-10, P-11); loco 6313 (D-517); leg routes NEW (BDR:144-147); stop-spot beams TSSP4038 with TSAL6200 (D-416) through a siding node (D-517 DR3 (a)); BD20 per block (D-213); PN532 readers on turnout Megas (D-409); D-506 loading cut-out | CSB1 DC barrel J201, 5 A jack; supplies not chosen (P-13; PA-2) | CSB1 USB-C (CH340C) at 115200 through a USB isolator to the Pi (D-327); DCC to the rails; stop beams to CSB1 inputs: not designed (BDR:208); BD20 outputs to the hut 0 Mega (USB) or a turnout Mega (CAN), open (Q-163 PQ-115); readers on CAN through the listen-only gateway (D-400) | Dispatcher on main, dry run only (docs/dispatch-design.md:3); run service and leg routes NEW (BDR:150) | PA-1, PA-2, PA-23, PA-25, PA-26; J-14 to J-16; BC-301 to BC-303 |
| 5. Unloader (Glacier Station) | Two plates on a rack and pinion driven by one NEMA 17 over the track; 6 lever switches, 2 Adafruit 2167 beam pairs (#173 7931187866); rock cover; the narrowed tower holds one Rev H board (#173 7939025114 item 1) | Own 24 V, held (D-426, decisions.md:223) | J5 to the Pi; 8 inputs needed against 5 (6 with JP3 re-bridged) (PA-28, L-68); I2C sensor impossible (L-69) | None on any branch; pinch study on riley316's machine (#173 7937913418 item A) | PA-28 not possible on one board; PA-9, PA-10 |
| 6. Wall lift and pickup | C-beam 1500 mm, T8 lead screw 8 mm lead, NEMA 17, Rev H board 4; top and bottom switches; beam pairs on towers at top and pickup (P-46; #173 7936992884 item 7). Not integrated until fully tested (D-519, D-524) | Own 24 V, held (D-426, D-427) | J5 to the Pi; tower lights on J8 and J9; 4 inputs used, 1 spare as made, a second only with JP3 re-bridged (input table under P5-303) | None | L-88 travel possible; PA-4, PA-9, PA-10, PA-36 |
| 7. Hatches (full size, wellness route) | Not designed. Concepts on #173: a lead-screw slab that holds with power off (7936992884 item 5); a low-headroom slab that closes by its own weight and holds open with power off (7939025114 item 4) | Not designed | Not designed; one Rev H per hatch is the only physically possible Rev H option (L-77, PA-34) | None | PA-34, PA-38 |
| 8. Return | As stage 4: leg C to the parking siding, a placeholder today (BDR:74; beer_orders.py:76); machines to home; order closed and BOS-1 told DONE | As above | As above | As above | As above |

Table 2. Command, safe states and train interlock per stage.

| Stage | Commanded by | On e-stop (D-509) | On loss of the Pi link (D-545) | On loss of power (D-540, D-511) | Interlock with the train (sensor or person, D-222) | Undefined |
|---|---|---|---|---|---|---|
| 1. Order | A person (tap); the Pi answers OK, QUEUED or NO within 4 s (BOS1_PROTOCOL.md:42) | No actuator, so no stop input (L-83); ES2 stands beside it (FS:701) | Offline pulse after 3.5 s, taps ignored (BOS1_PROTOCOL.md:13) | Nothing moves; order ids restart at 1 (P5-138) | None: a tap is a request; the Pi decides deliveries (P5-102) | Pi owner, link spec (D-545); when DONE is sent (BODC MAJOR 13) |
| 2. Fridge | The Pi, after the elevator reports STATE ARMED (sequence sketch, PI_PROTOCOL.md:59-61); the protocol's example code starts the fridge right after sending GO without waiting for ARMED (:87-89) | ES1 opens J2 and J6 (PA-30); what happens to the compressor is not stated | Barrel stops and latches; cooling continues on its own rules (P5-137, to be stated by riley316) | Barrel must hold under load (D-540); back-stroke torque 0.92 N.m (about 0.4 with friction) against 0.59 N.m holding (#172 7896115574); the stepper is off at rest (same comment) | None direct. A can reaches the cart only by the Pi's sequence; nothing stops a release with the cart off the bottom (P5-311) | Control basis of the whole-fridge plan (PA-37); refrigerant (PA-12); GFCI (Q-129) |
| 3. Elevator | The Pi sends GO; the board then runs the trip itself (PI_PROTOCOL.md:46-54) | ES1 opens J2 (holding torque lost) and J6 STOP (PA-30, PA-4) | Required stop and latch on a missed Pi line (D-267) is not in the firmware (P5-13, P5-102) | The belt holds only with the driver enabled; a brake or counterweight is required (D-540, PA-4) | Train held until STATE BOTTOM follows LOADED (D-265, D-294); D-506 cut-out (hardwired); DR8 cart at bottom accepted in principle, method open (D-510 (1)): the D-506 cut-out is one candidate, a CSB1 input another, with no pin (P5-301) | Car-present check at the top (P5-302); motion after local reset and in local mode (P5-304) |
| 4. Train run | EX-RAIL on the CSB1; the Pi files a START per leg through the dispatcher (BDR:128-136) | The master drops CSB1 DC; as drawn it does not latch (PA-1; Q-181, questions.md:31) | The leg runs to its stop or timeout; no new leg starts (BDR:277). The D-441 Pi-alive expiry is not built | The train stops; EX-RAIL tasks are lost; safe start before any power (BDR:280) | Far beam stop with ATTIMEOUT backstop (BDR:187-216); every block EMPTY by a fresh BD20 (D-222); lined and IR clear (D-249, D-400) | Stop-beam path to the CSB1 (P5-301); BD20 blind in a cut section (P5-305) |
| 5. Unloader | The Pi, only after it confirms the train stopped (D-425, D-511 (3)) | ES2 opens J2 and J6; the plates must open (D-511 (2)) | Plates open, can lowered (D-511 (2)); not in any firmware | A spring or weight opens the plates (D-540); for bench testing the release links may be left off (D-535) | S7 clear before the next leg, through the Pi (D-425); not-home hold every leg checks (D-511 (4)), no pin (P5-301); a cut-out is not decided (D-511) | "Train stopped" source (P5-306); board count (P5-309) |
| 6. Wall lift and pickup | The Pi lowers and returns it; a person takes the can | ES2 opens J2 and J6 | Stops and latches (P5-102 item 1) | T8 lead screw not self-locking: a brake, self-locking stage or counterweight (D-540, PA-4) | None to the train. Gondola at top and empty reaches the unloader only through the Pi (PA-10) | Hand-clear sensor S6 (DBOD:293); crush force and the D-540 hold against D-482's release (P5-303); input allocation (P5-303); where TAKEN is confirmed (P5-307) |
| 7. Hatches | Open: the Pi, the CSB1 or both (Q-155, questions.md:57, deferred to R-wall-hatch, D-502) | ES3, ES4 at the hatches; ES5 inside the room (FS:701-703; D-518) | Not stated (R-wall-hatch) | Open (Q-156, questions.md:56); the newest concept holds open with power off and closes by its own weight (P5-310) | OPEN proven before a train enters; never closes on a train (#190, DBOD:217-221) | All of it (D-502); cable route into the room (PA-38, Q-184) |
| 8. Return | EX-RAIL leg C on the Pi's START; the Pi closes the order | As stage 4 | As stage 4 | As stage 4 | As stage 4; S7 clear before leg C (D-425) | Parking siding position (BDR:74) |

### Sequence of events and hand-offs

The numbering matches step3-beer-chain-sequence.svg. "Not built" means no program exists on main 8f52c19.

| # | Event | From, to | Link | Commanded by | Confirmed by | On a miss |
|---|---|---|---|---|---|---|
| 1 | Card tap | Person, BOS-1 | 13.56 MHz ISO 14443A to the PN532 | Person | Card UID read | Nothing sent |
| 2 | TAP id uid | BOS-1, Pi | UART 9600 to adapter to isolator to hub | BOS-1 | Line received | Station shows red after 4 s (BOS1_PROTOCOL.md:42) |
| 3 | OK, QUEUED or NO | Pi, BOS-1 | As 2 | Pi BOS-1 owner (not built) | ACK from the station (P5-138) | Tap forgotten |
| 4 | Queue write, train picked, pre-run gates | Pi internal | Files | Pi run service (not built) | Gates of BDR:86 | Order stays in progress with the failed gate named |
| 5 | START LEG_LOAD | Pi, CSB1 | USB serial 115200 through the CSB1 isolator | Pi dispatcher (dry run only today) | Reply on the link | HALT (docs/dispatch-design.md:73-90) |
| 6 | Leg A runs, creeps at the near beam | CSB1, train | DCC | EX-RAIL | Near beam | Outer ATTIMEOUT stops the loco (BDR:215-216) |
| 7 | Far beam: stop | Beam, CSB1 | CSB1 input (not designed, P5-301) | EX-RAIL | Beam FOULED | ATTIMEOUT stop, missed stop (BDR:273) |
| 8 | Arrival check | Sensors, Pi | BD20 (USB or CAN), RFID (CAN), speed 0 (CSB1) | Pi | All five conditions (BDR:101-116) | HOLD and alert |
| 9 | GO, then ACK GO and STATE ARMED | Pi, elevator | J5 | Pi elevator owner (not built) | ACK GO, STATE ARMED | HOLD (BDR:88) |
| 10 | Release one can | Pi, fridge | J5 | Pi fridge owner (not built) | Elevator BEER 1 | NOBEER after 30 s; a person decides (D-517 DR5) |
| 11 | Can rolls onto the cart; held 1 s | Fridge, elevator | Mechanical | Fridge barrel | Beer-on-cart switch (main.py:111, :604-621) | As 10 |
| 12 | Cart leaves bottom; loading siding feed opens | Bottom switch, cut-out relay | Hardwired (D-506) | Switch pole 2 (PA-8, L-67) | Relay drops | Fail-safe: broken wire leaves the siding dead (D-506); a welded relay contact leaves it live and is not detected (single points of failure) |
| 13 | Cart up; can rolls down the ramp onto the car | Elevator, car | Mechanical | Elevator firmware | Beer-on-train switch IN4 within 10 s | FAULT, HOLD (BDR:90) |
| 14 | LOADED, DONE n, STATE BOTTOM | Elevator, Pi | J5 | Elevator firmware | STATE BOTTOM after LOADED | HOLD; never restart on LOADED alone (D-265, D-294) |
| 15 | Cart at bottom; siding feed recloses | Bottom switch, relay | Hardwired | Switch pole 2 | Relay closes | Siding stays dead |
| 16 | START LEG_DELIVER | Pi, CSB1 | As 5 | Pi dispatcher | As 5 | As 5 |
| 17 | Leg B, far beam stop, arrival check | CSB1, train, Pi | As 6 to 8 | EX-RAIL, then Pi | As 8 | HOLD |
| 18 | Gondola at top and empty | Wall lift board, Pi | J5 | Lift firmware (none) | Top switch and basket-empty beam | HOLD; no hardwired permissive (PA-10) |
| 19 | Grip and lift | Pi, unloader | J5 | Pi unloader owner (D-425) | Plate switches | Plates open (D-511 (2)) |
| 20 | Can rolls over the wall-side plate into the gondola | Unloader, gondola | Mechanical | Unloader firmware | Can-in-basket sensor | HOLD |
| 21 | Plates open and clear (S7), train released | Unloader, Pi | J5 | Unloader firmware | S7 reads clear, fail-safe sensor (D-511 (3)) | Next leg held (D-425) |
| 22 | Lower to pickup | Pi, wall lift | J5 | Pi lift owner (not built) | Bottom switch; hand clear (open) | Stop and latch |
| 23 | Person lifts the can out | Gondola, person | Mechanical at about 1.06 m (#173 body step 6) | Person | Basket-empty beam (PA-9) | Gondola waits |
| 24 | TAKEN typed, until the unloader is commissioned (D-511 (1)); what confirms the pickup after commissioning is not decided (PQ-306) | Person, Pi | Pi keyboard, local session only (D-497, D-544) | Person | Typed answer logged (BDR:93) | Train waits with no timeout (BDR:259-261) |
| 25 | DONE id to BOS-1; gondola returns when empty and hand clear | Pi, BOS-1 and lift | As 2 and J5 | Pi | ACK; top switch | Ring times out after 2 min (BOS1_PROTOCOL.md:32) |
| 26 | START LEG_PARK, or back to 4 for the next can | Pi, CSB1 | As 5 | Pi dispatcher | Arrival check at the parking siding | As 8 |

Before the unloader is commissioned, steps 18 to 23 are replaced by a person taking the can from the car at the unloading siding (D-511 (1)). On the test oval that is at table height. On the full layout the rail is at about 2.30 m (D-523), so the person reaches up over the siding, with a second person at the e-stop and KITT LINK (CLAUDE.md:56-57; P5-315). The not-home hold of D-511 (4) is not a Pi message: it is drawn in the safety diagram as a CSB1 input that is not designed (P5-301).

### Interlocks and fail-safes

| Id | Interlock or fail-safe | Where it acts | Works with the Pi offline | Stops a train driven by hand from the CSB1 console | Status |
|---|---|---|---|---|---|
| I-1 | Train held at the loading spot until STATE BOTTOM follows LOADED (D-265, D-294) | Pi leg gate | No new leg starts | No | Decided; run service not built |
| I-2 | Loading siding cut-out, open unless the cart is at bottom, open on a broken wire or failed relay (D-506) | Relay in the siding feed | Yes | Yes | Decided; relay, coil supply and second pole not designed (P-48, L-67, L-94); a welded contact is not detected (BC-306) |
| I-3 | Cart at bottom holds a train off the Pi (DR8, D-510 (1), accepted in principle) | The D-506 cut-out (one candidate method) or a CSB1 input every leg checks (another) | Yes | Cut-out: yes; CSB1 input: routes only | Method to evaluate (D-510 (1), questions.md:58); a CSB1 input has no pin (P5-301) |
| I-4 | Far stop beam through a siding node with its per-beam test, failing to stop (D-517 DR3 (a)) | EX-RAIL | Yes | No (a hand throttle ignores sensors) | Decided; node and CSB1 input not designed (P5-301) |
| I-5 | ATTIMEOUT on the near and far beams (BDR:211-216) | EX-RAIL | Yes | No | Proposed in BDR; sketch not written |
| I-6 | Arrival check: far beam, fresh BD20, RFID tag, speed 0, no unexpected block (BDR:101-116) | Pi | No new step | No | Proposed; readers and BD20 paths open (J-15, Q-163) |
| I-7 | Lined confirmation with latch expiry, IR foul check, IFRESERVE (D-249, D-400, D-001) | EX-RAIL with a Pi-set latch | Latch expires; route c not possible with the 8874 (PA-25) | No | Decided; not built |
| I-8 | Every block known EMPTY by a fresh BD20; no timing separation (D-001, D-213, D-222) | Pi dispatcher and EX-RAIL reservation | Reservation only | No | Decided; a cut section reads clear (P5-305) |
| I-9 | Fridge releases only after STATE ARMED (PI_PROTOCOL.md:59-61) | Pi | Nothing released | n/a | Protocol sequence sketch only; the protocol's example code releases before ARMED (PI_PROTOCOL.md:87-89); fridge owner not built (P5-311) |
| I-10 | Fridge door interlock, thermistor range fault, compressor minimum off time (D-437) | Fridge board | Yes | n/a | Decided; not designed |
| I-11 | Unloader moves only after the Pi confirms the train stopped, plates open and clear otherwise, proven by a fail-safe sensor (D-425, D-511 (3)) | Pi and unloader board | Plates stay open | No | Decided; "train stopped" undefined (P5-306) |
| I-12 | Not-home hold at the CSB1 or the station node, checked by every leg (D-511 (4)) | EX-RAIL | Yes, if a CSB1 input | Routes only | Decided; no CSB1 pin; a station-node hold reaches EX-RAIL only through the Pi (P5-301) |
| I-13 | Next leg held until S7 reads clear (D-425) | Pi | No new leg | No | Decided |
| I-14 | Gondola at top and empty before the roll-off (PA-10) | Pi | Unloader does not start | n/a | Through the Pi only |
| I-15 | Hand clear before the lift moves (DBOD:293) | Lift board | Lift stops | n/a | Open, asked of riley316 |
| I-16 | Hatch OPEN proven and fresh before entry; never closes on a train (#190) | Open (Q-155) | Open | Open | Deferred to R-wall-hatch (D-502) |
| I-17 | Station e-stop: removes that station's motor power (D-509) | Relay per station into J2 and J6 (PA-30) | Yes | Not the train (P5-308; decided by D-509, with D-518 settling the Q-152 one-loop option) | Decided; not designed |
| I-18 | Master e-stop: drops track and station power (D-509) | Master relay | Yes | Yes | Decided; does not latch as drawn (PA-1, Q-181) |
| I-19 | Pi-alive expiry stops every loco (D-441) | EX-RAIL | Yes | Yes | Decided; not built |
| I-20 | No station moves after power-up or RESET until the Pi has confirmed the train state (D-510 (2)) | Station firmware | Nothing moves | n/a | Decided; the elevator firmware breaks it (PA-5, P5-304) |
| I-21 | A station debug mode never bypasses the hand and pinch protections (D-510 (3), D-504) | KITT LINK and firmware | n/a | n/a | Decided; not built |
| I-22 | Passive safe state, proven with power removed (D-540) | Each machine | Yes | n/a | Decided; no mechanism designed except riley316's plate study |
| I-23 | Every delivery run supervised; ON and GO answered by a person (D-518, D-498); on the full layout two people and e-stop access for every live test (CLAUDE.md:56-57; docs/SAFETY.md:61-62) | People | n/a | n/a | Decided; the full-size test order does not yet state the two-person rule (BODC MAJOR 6) |
| I-24 | Unloading siding cut-out: feed closed only with the plates open and clear, a pickup key switch at RUN and the ES2 relay energised (PQ-301 (a)) | Relay in the unloading siding feed | Yes | Yes | Proposed; UNVERIFIED (BC-307, BC-309) |

### Single points of failure

| Point | What depends on it | Effect when it fails | Fails toward | Evidence |
|---|---|---|---|---|
| Raspberry Pi 5 | Every hand-off between stations and every leg start | Nothing new starts. Machines in motion finish their step, because no firmware stops on Pi silence today | Safe once D-545 link specs are in firmware; unsafe today | BDR:21-25; P5-102 |
| Powered hub H1 | Every J5 adapter and the BOS-1 isolator | Every machine link lost at once | As above | P5-152, PA-15 |
| Command station CSB1 | All track power and motion | Track power off; EX-RAIL tasks lost; safe start needed | Safe, if the stop latches (PA-1) | BDR:280; docs/dispatch-design.md:137-142 |
| Run service and dispatcher | Sequencing | No new leg | Safe | BDR:150, :164 |
| Far stop beam at each spot | The stop | Missed stop ends on ATTIMEOUT; a receiver stuck at "beam seen" is caught by the per-beam test (DR3 (a)) | Safe as designed | BDR:190, :199-206 |
| Elevator bottom switch | IN1 and the D-506 relay (two contacts on one actuator) | A stuck actuator reads "at bottom" on both: the cut-out closes with the cart up | Unsafe: common cause | PA-8; D-506 |
| BD20 path (hut 0 Mega or turnout Mega) | Arrival check, block EMPTY | UNKNOWN, HOLD | Safe | BDR:278 |
| CAN gateway | RFID and turnout states | UNKNOWN, HOLD | Safe | BDR:279 |
| Each station board and its 24 V supply | That station | Station stops; passive state required | Safe only with D-540 mechanisms | D-540; PA-4 |
| Master e-stop relay | Track and station power | A welded contact leaves power on | Unsafe without a monitored relay | D-509; PA-30 |
| D-506 loading cut-out relay | The dead loading siding while the cart is off the bottom | A welded or stuck contact leaves the siding live with the cart up, and nothing detects it | Unsafe. D-506's fail-safe covers coil loss and a broken wire, not a welded contact. Needs a force-guided relay with a monitored auxiliary contact, or a contact read-back checked before each GO (UNVERIFIED, BC-306, U-308) | D-506 (decisions.md:303); P-48; L-94 |
| Proposed unloading cut-out relay (PQ-301) | The dead unloading siding while the plates grip, or during a manual pickup | As above: a welded contact leaves the siding live | Unsafe, as above, unless monitored (UNVERIFIED, BC-307) | PQ-301 |
| Supervising people (two at full size) | Every live run (D-518): one at the pickup or station, one with e-stop reach and KITT LINK; TAKEN, RESET, NOBEER | Run cannot continue | Safe | D-518; D-517; CLAUDE.md:56-57; docs/SAFETY.md:61-62; docs/full-size-layout.md:420-422 |

### What a person must confirm

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | Two people for every live run with the train or a lift energized: one at the pickup or station, one with e-stop reach watching KITT LINK; live test start and end announced | CLAUDE.md:56-57; docs/SAFETY.md:61-62; docs/full-size-layout.md:420-422 |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1); remote sessions view only (D-497) |
| Start a run | The checklist, ON and GO at the run's terminal, answered by a person (Enter defaults allowed, CHECKED typed) | D-498; CLAUDE.md:56-58 |
| Unloading | Types TAKEN at the run's terminal until the unloader is commissioned | D-511 (1); BDR:259-264 |
| Make the unloading siding dead before reaching in | Turns the pickup key switch to PICKUP, if PQ-301 (a) is chosen (proposed, UNVERIFIED) | PQ-301; BC-307 |
| Retry after NOBEER | A person decides | D-517 DR5 |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | BDR:249-250; P5-102 item 3 |
| Restore track power after a trip | A person; no auto-retry | D-441 |
| Clear a "needs attention" order; release a train mid-order | A person, typed CONFIRM for a release | BDR:281, :285 |
| Restock count | Open | docs/fridge-research.md:142 |

### Pinch and fall hazards

| Id | Hazard | Figures (source) | Covered by | Open |
|---|---|---|---|---|
| H-1 | Unloader plates close on a hand | Up to about 48 N for up to about 2.5 s; about 3.3 N left on power cut, freed by hand at about 3.7 N; cover on the top and room face, portals and wall side open (#173 7937913418 item A; riley316 model estimates) | D-482, D-511, D-535, D-540 | Release links left off for testing (D-535) |
| H-2 | Wall lift basket crushes a hand at the pickup opening | Lead screw force before efficiency up to about 460 N at 0.59 N.m (P5-303) | Nothing decided for the lift; D-510 (3) for debug modes; the D-540 power-off hold can keep a hand trapped (D-482's case) | P5-303, PQ-304 |
| H-3 | Elevator cart, belt and ramp | 150 mm/s mid-shaft (main.py:98); shaft guarding not stated | D-510 (2) | Guarding UNVERIFIED; homing at power-up (PA-5) |
| H-4 | Fridge barrel | Inside the box; motor and switches on the warm side (#172 7896115574) | D-437 door interlock | Door interlock not designed |
| H-5 | Fingers between the train and station parts | 2.5 mm to the gondola and 3.3 mm to the tower legs at 193 mm track offset (#173 7931187866) | None | P5-315, PQ-301 |
| H-6 | Hatch slab on a hand or a train | Slab of 356 g (7936992884 item 5); about 2.4 N on a train (7939025114 item 4) | None | R-wall-hatch (D-502) |
| F-1 | Can falls at the elevator top transfer with no car present | Rail at about 2.30 m (D-523); can about 0.37 to 0.39 kg (docs/fridge-research.md:74; #172 body) | Pi arrival check only | P5-302, PQ-303 |
| F-2 | Can released at the fridge outlet with the cart off the bottom | Outlet height not recorded | Pi sequence only (I-9) | P5-311 |
| F-3 | Can thrown from the car at a stop with no ramp, or on a curve over people | MOMENTUM(ACCEL_MS, 0) (myAutomation.ino:97-99) | L22 containment, required over desks, kitchen island, lounge and pool table (D-531, D-532) | Can retention on the car not designed (P5-302) |
| F-4 | Can rolls off the unloader with no gondola under it | | Pi only | PA-10 |
| F-5 | Gondola rises with a can or a hand in it when the empty beam fails clear | | None | PA-9 |
| F-6 | Person on a step reaching to the car at about 2.30 m at the first full-size runs | D-511 (1), D-519, D-524 | ES2 in reach (FS:701); two people (CLAUDE.md:56-57) | P5-315; a dead siding during the pickup needs the key switch of PQ-301 (a) |

### Physical checks added by this step (D-527)

| Id | Path | Ends and levels | Result | Evidence |
|---|---|---|---|---|
| BC-301 | Far and near stop beams to CSB1 inputs (D-517 DR3 (a)) | Siding node (a turnout Mega at 5 V, or a dedicated node) to a CSB1 header GPIO at 3.3 V, not 5 V tolerant; separate 0 V domains; 9 to 11 m at full size | Not possible as drawn: about 5 free header pins without the 8874 shield, none with it, against 4 stop-beam inputs on the oval (IR-NB-W, IR-NB-E, IR-SB-W, IR-SB-E), up to 2 more if the parking siding gets beams (UNVERIFIED), and up to 2 station holds (BC-302, BC-303): 6 to 8 inputs; no level shift or isolation | P-10; PAQ-2 (b) (system-review.md:1811-1819); PA-25, PA-26; PA-16; BDR:30-34, :74, :208 |
| BC-302 | Cart at bottom to a CSB1 input (D-510 (1), one candidate method) | The audit covers the elevator side: L-67 (the bottom limit cannot be reused; not possible) and L-94 with P-48 (the relay, unverified). New here: the CSB1 side, a third pole on the bottom switch or an auxiliary contact on the D-506 relay to a CSB1 input | Possible only if a CSB1 input is free after BC-301; L-67 stands. D-510 (1) leaves the method open, and the D-506 cut-out may itself be the method, needing no pin | L-67, L-94, P-48; D-510 (1) |
| BC-303 | Unloader not-home to a CSB1 input (D-511 (4)) | The audit covers the station side: L-72 (independent contact and free input, unverified). New here: the CSB1 side | Unverified, as L-72; it also needs a CSB1 input, so it is possible only if BC-301's pin count leaves one | L-72; PA-28; BC-301 |
| BC-304 | Car present at the elevator top as a permissive for the up trip | Sensor at the loading spot into the elevator board | Possible with a stated change: cut JP3 1-2 and bridge 2-3 so GP9 reads IN5, with the fan then always on, if the elevator needs no fan control (UNVERIFIED, U-319); otherwise a second board. Every input usable as made is taken | PR #160 a6d956c revH/README.md:22, :24; P-43; PA-8; L-68, L-73 (6 inputs with JP3 re-bridged) |
| BC-305 | Cart at bottom as a permissive for the fridge release | Bottom switch contact into the fridge board | Not possible on board 2 as allocated (5 of 5 inputs) unless an optional input is dropped or JP3 is re-bridged; a mechanical outlet stop is not designed | L-73 |
| BC-306 | D-506 cut-out relay | The audit covers it: L-94 and P-48 (coil domain, DC contact rating against 6 to 10 A and coil-to-contact insulation not set; unverified). New here: a welded or stuck contact leaves the siding live with the cart up, and nothing detects it | Unverified, as L-94. Add to the relay choice: a force-guided relay with a monitored auxiliary contact, or a contact read-back that the Pi checks before each GO (the read-back needs an input: BC-304's JP3 change or another board) | L-94, P-48; D-506 |
| BC-307 | Unloading siding cut-out (proposed, PQ-301 (a)) | Coil from the unloader's 24 V (supply held, D-426) through three contacts in series: the plates-open-and-clear contact (D-511 (3)), a pickup key switch (closed at RUN, open at PICKUP) and an ES2 relay contact (BC-309); relay contacts in the unloading siding feed; BD20 upstream. Until the unloader is installed a recorded link stands in for the plates contact, or the siding is always dead | UNVERIFIED: the plates sensor must be a contact, or drive the chain with an active healthy signal (PA-9); key switch part and rating at the coil current; relay part, contact rating and welded-contact detection as BC-306; the link must be removed at commissioning | D-511; PA-9; D-426; BC-306 |
| BC-308 | Unloading confirmation at the pickup | Pi keyboard only (D-544); a BOS-1 tap (PN532 already at ES2's position, FS:701); or a wired CONFIRM button into a pickup-corner board input | Wiring possible for the keyboard and BOS-1. The BOS-1 option makes BOS-1 input a train-release trigger, against P5-138's display-and-request-only action (PQ-306). The button needs a free input (the wall-lift table under P5-303, or the second Glacier Station board, BC-310) | BOS1_PROTOCOL.md:15-40; system-review.md:824 (P5-138); BDR:93-96 |
| BC-309 | ES2 relay contact in series with the unloading cut-out coil (design note with PQ-301 (a)) | One more isolated contact on the ES2 relay. PA-30 counts four for ES2 (J2 and J6 on the unloader and lift boards); a second Glacier Station board adds up to two (J6 always, J2 if it drives a motor); this adds one: up to seven | UNVERIFIED: a relay with that many isolated contacts, or a second relay on the same ES2 loop, is not chosen; J6 contacts must suit about 0.66 mA at 3.3 V (PA-30) | PA-30 |
| BC-310 | Rev H boards for the chain and what each added board needs | Elevator 1, fridge 1, unloader at least 2, wall lift 1, hatches 2: 7 boards. Each needs a J5 adapter on a hub port, its own 24 V on J1, and e-stop contacts on its station relay | Board count possible: 7 of the 10 approved (D-530; order not confirmed by riley316). UNVERIFIED until allocated: hub H1 takes one more adapter than L-5's 6 to 9 devices, so 7 to 10 (PA-15 counts 9 to 12 USB devices in all, before this board); the ES2 contact count (BC-309); the second Glacier Station board's 24 V source (held, D-426); and every input that gates the unloader motor locally (HOME, plate limits, S7) must be on the board that drives the motor, because inputs on the second board reach the motor only through the Pi | PA-28, L-77, L-5, L-10, PA-15, PA-30 |

### Findings

**P5-301 (SAFETY) The Pi-independent train holds meant for the command station have no physical path to it.**
What. Three holds are meant to work with the Pi offline. Two are decided as EX-RAIL checks: the far stop beam through a siding node (D-517 DR3 (a)) and the unloader's not-home hold at the CSB1 or the station node (D-511 (4)). The third, cart at bottom (DR8), is accepted in principle with the method still to be evaluated together with D-506's track cut-out (D-510 (1); questions.md:58); the cut-out may itself be the method and needs no CSB1 pin, so a CSB1 input for it is a candidate only. Q-155's option B adds one OPEN input per hatch. On the test oval the stop beams are 4 siding-end IRs, near and far at the loading and delivery sidings (IR-NB-W, IR-NB-E, IR-SB-W, IR-SB-E; BDR:30-34, :211-216). The parking siding is a placeholder with no beams defined (BDR:74), so it adds up to 2 more if it gets them (UNVERIFIED). With up to 2 station holds that is 6 to 8 inputs; up to 10 at full size with the hatches. The CSB1 has about ten free header pins without the 8874 shield, of which route c takes two and the district detectors three (PAQ-2 (b), Ron's reading; U-301), so about five remain; with the shield none remain (PA-25). The pins are 3.3 V and not 5 V tolerant (P-10). At full size the control enclosure in the print area is 9 to 11 m by route from the stations (PA-16). Each input wire would join a station or node 0 V to the CSB1 logic 0 V, which is the track supply domain; no isolation is designed. A "station node" hold does not reach EX-RAIL without the Pi: the CAN gateway is listen-only to the Pi (D-400 (2)), and route c cannot be fitted with the 8874 (PA-25).
Evidence. decisions.md:307 (D-510), :308 (D-511), :314 (D-517), :197 (D-400); questions.md:57 (Q-155), :58 (Q-154); system-review.md:1676 (PA-25), :1678 (PA-26), :1658 (PA-16), :1811-1819 (PAQ-2); BDR:30-34, :70-74, :187-216, :208 (which CSB1 pins or expander take these sensors is stated as not checked).
Recommendation. Write the CSB1 input list for the chain. Bring every station input to the CSB1 through one isolated input board at the CSB1: one optocoupler per input, field loops powered from the station side and wired so that an open loop reads "stop" or "not home", into direct pins or a 3.3 V I2C expander that EX-RAIL reads (expander support on the KITT build is UNVERIFIED, U-302). Use relay cut-outs (D-506 pattern) wherever a hold can be made in the track feed, because they need no CSB1 pin and also stop a hand-driven train. Owner question PQ-305. The pin count depends on Q-183 (PAQ-2, deferred to the report).
D-527. Not possible as drawn (BC-301); BC-302 and BC-303 depend on it.

**P5-302 (SAFETY) The can can fall from rail height at the elevator top transfer, and the catch under lift paths is not confirmed.**
What. The elevator sends the cart up when a can has sat on the cart for 1 s after GO (firmware/beer_elevator/main.py:604-621, :676-696). Nothing at the elevator sees whether the car is at the loading spot; only the Pi's arrival check does (BDR:101-116). Every elevator input usable as made is taken (PA-8), so a car-present input needs JP3 re-bridged to free IN5, with the fan then always on, or a second board (BC-304). In the firmware's "local" start mode a can on the cart alone starts the trip, with no Pi and no GO (main.py:10, :52, :688-689). riley316 has lengthened the top ramp to an 85.5 mm run to reach the car at 193 mm from the wall; the ramp is not designed (#173 7939025114 item 2). With the rail at about 2.30 m (D-523), a can of about 0.37 to 0.39 kg (docs/fridge-research.md:74; #172 body) leaving the ramp with no car falls to the floor of a room in use. Two more fall points: the can on the car at a stop with no ramp (delivery legs use MOMENTUM(ACCEL_MS, 0), kitt/ex-csb1/myAutomation.ino:97-99), whose retention on the car is not designed (#173 body risk 1 assumes 3 mm seat triangles); and the unloader roll-off with no gondola (PA-10). L22 asks for a catch below every lift path; it is proposed, and the owner has required containment only over the desks, kitchen island, lounge and pool table (FS:217; D-531, D-532).
Evidence. As cited; system-review.md:1642 (PA-8), :1646 (PA-10).
Recommendation. A hardwired car-present permissive at the elevator top: a mechanical stop at the ramp end that only the car in position opens, or a car-present contact that the up trip needs (input reallocation or a second board). Remove START_MODE "local" from the Rev H firmware (P5-304). Confirm L22's catch under every lift path and transfer point: elevator shaft and ramp, fridge outlet, unloader roll-off, gondola path. Design the can's retention on the car for a stop with no ramp. Owner question PQ-303.
D-527. Car-present input possible with a stated change (JP3 re-bridged, if the elevator needs no fan control, U-319) or a second board; mechanical stop not designed (UNVERIFIED, U-311).

**P5-303 (SAFETY) The wall lift can crush a hand at the pickup opening, and nothing decided covers it.**
What. The lift lowers the basket to about 1.06 m behind a clear guard with an opening for the hand (#173 body step 6). Its T8 lead screw (8 mm lead) turns motor torque into axial force F = 2 x pi x T x efficiency / lead. With the only NEMA 17 torque recorded in the project (0.59 N.m holding, #172 body), the ideal force is 2 x pi x 0.59 / 0.008, about 460 N, before screw efficiency, which is not recorded, and before the TMC2209 current setting (Vref, P-35). The lift motor's model is unknown (P-38). Hand clear S6 gating the descent is an open question to riley316 (DBOD:293; #173 owner-login 05:25 UTC 2026-12-21 point 4); the pickup beams fail "clear" on a broken wire (PA-9), so a broken lead lets the basket move with a hand in the path. D-482's release rule names only the unloader plates; D-510 (3) protects hand and pinch protections from debug modes but does not define them for the lift. #173 lists the pickup guard and pinch points as needing a safety review (body, risk 8).
D-540 and D-482 meet at the pickup. D-540 requires the wall lift to hold with power removed, by a brake, a self-locking stage or a counterweight (decisions.md:337). D-482 asks for release, not only a stop, because with power cut a hand can stay trapped (decisions.md:279). A basket that holds with power off while a hand is under it at the opening traps that hand. Both rules can be met by: (1) guard geometry that leaves no trap point under the basket at any position, so a held basket cannot close on anything a hand can reach (minimum gap UNVERIFIED); (2) a counterweight balanced so that a hand can lift the held basket (D-540 allows a counterweight); or (3) a release path, such as a hand brake release or a stage a hand can back-drive with the driver off. Each must still hold the basket with a can in it with 24 V removed (D-540).
Wall-lift board inputs (Rev H board 4). The board has six inputs; IN5 shares GP9 with the fan and reads only with JP3 cut 1-2 and bridged 2-3, the fan then always on (PR #160 a6d956c revH/README.md:22, :24). P-46 lists four sensors; PA-10 counts one spare. The pin numbers below are Ron's proposed allocation, not a riley316 design (UNVERIFIED, U-315).

| Input | As made | Use | Source |
|---|---|---|---|
| IN1 | Usable | Bottom switch | P-46 |
| IN2 | Usable | Top switch | P-46 |
| IN3 | Usable | Top beam (basket at top, empty or with a can) | P-46 |
| IN4 | Usable; sensor power pin, 3V3 or 5V by JP2 | Pickup beam (basket empty at the pickup). Whether this beam is also S6 hand clear is not stated | P-46; DBOD:182, :293 |
| IN6 | Usable | The one spare (PA-10). Wanted for: a separate S6 hand-clear sensor (this finding); an unloader input moved here (PA-28, L-68); a CONFIRM button (PQ-306 (c)); a local reset as on the elevator (P-43). Only one fits | PA-10; PA-28 |
| IN5 | Only with JP3 re-bridged; fan always on | A second spare, if the lift needs no fan control | revH/README.md:22, :24 |

Evidence. decisions.md:279 (D-482), :307 (D-510), :337 (D-540); system-review.md:1644 (PA-9), :1634 (PA-4), :1646 (PA-10), :1682 (PA-28).
Recommendation. Extend the R-unloader-pinch evaluation to the lift: measured force at the chosen current, a guard that leaves the basket path reachable only through the opening when the basket is at the bottom and stopped, a hand-clear sensor whose healthy clear state is an active level, motion only with hand clear proven and on the Pi's command, and a D-540 hold chosen from (1) to (3) above so that it cannot trap a hand. Settle the input table above with riley316 together with the Glacier Station allocation (P5-309). Owner question PQ-304.
D-527. Hand-clear wiring possible only if the spare (IN6) is not used for PA-28 or PQ-306 (c), or if JP3 is re-bridged to free IN5 (UNVERIFIED, U-315); force figures UNVERIFIED (U-305).

**P5-304 (SAFETY) The elevator firmware has three more paths to motion or to a disabled stop than P5-13 and PA-5 record.**
What. (1) The local reset button restarts the board after a STOPPED or FAULT (firmware/beer_elevator/main.py:381-385), and the restart homes the cart (main.py:390-395, :667-670) with no Pi confirmation of the train state, against D-510 (2). (2) START_MODE "local" starts an up trip on a can alone (main.py:52, :688-689). (3) STOP_WIRE_USED = False makes the firmware ignore the STOP input on J6 (main.py:50, :272-274), the local stop D-267 and D-287 require and the e-stop contact D-509 puts in J6 (PA-30). motor_stop() stops the step pulses but leaves the driver enabled (main.py:128, :456-459), which holds the cart while 24 V is present; that is correct for the belt until an e-stop opens J2 (PA-4).
Evidence. PR #189 681375a firmware/beer_elevator/main.py as cited; decisions.md:122 (D-267), :405 (D-287), :306 (D-509), :307 (D-510); system-review.md:212 (P5-13), :1636 (PA-5).
Recommendation. In the Rev H firmware for every station: no local start mode; no setting that ignores J6; the local reset clears the fault only, and the next motion waits for a Pi command sent after the train state is confirmed (D-510 (2)); name these in each link spec (D-545) and test them in each firmware PR.
D-527. Firmware only; possible.

**P5-305 (MAJOR) A cut-out section blinds its BD20, and no rule says what a dead section reads.**
What. The D-506 relay opens the loading siding feed whenever the cart is off the bottom. The BD20 sits upstream of the cut and reads clear while the section is dead (D-506; FS:708-715). The dispatcher's block rule and the arrival check read the BD20 (BDR:108, :169). EX-RAIL's reservation keeps the siding until the train leaves (BDR:131-134), but the Pi would see the siding EMPTY with the train in it. J-4 records the same effect for a dead frog.
Evidence. decisions.md:303 (D-506); system-review.md:2050 (J-4).
Recommendation. A rule in the dispatcher and the elevator link spec: while the elevator is not at BOTTOM, or its state is unknown, the loading siding is UNKNOWN (occupied); the arrival check for leg B is not repeated against the dead section's BD20. The same rule for any cut-out added under PQ-301. Read the relay state back if an input is found (BC-306).
D-527. A rule; relay read-back not designed.

**P5-306 (SAFETY) The unloader still has no defined "train stopped" source, and the track cut-out that would give one is open.**
What. D-511 records that "train stopped" still needs a defined source and that a D-506 style cut-out for the unloader was advised but not ticked. A BD20 shows occupancy, not motion, and a hand-driven train bypasses the Pi (P5-39, D-425). The not-home hold of D-511 (4) covers routes, not hand-throttle driving, and has no CSB1 pin (P5-301). A relay cut-out in the unloading siding feed, closed only while the plates are open and clear (D-511 (3)) and open on a broken wire, would make the siding dead from the moment the plates leave home: no train in it can be driven by any means while the plates grip, apart from a decoder's keep-alive coasting a short way (D-506 design points). That gives "train stopped" a physical source while the plates move. Before the plates leave home the source is the leg's end, speed 0 and the arrival check. The same contact keeps the siding live whenever the plates are open and clear, so on its own it does nothing for a person reaching in while the plates are open, which is the case at the first full-size runs (P5-315).
Evidence. decisions.md:308 (D-511), :303 (D-506), :222 (D-425); system-review.md:281 (P5-39).
Recommendation. Owner question PQ-301.
D-527. UNVERIFIED (BC-307).

**P5-307 (MAJOR) The operator's unloading confirmation is typed at the Pi's own keyboard, which at full size may be out of sight of the pickup, and BOS-1's DONE has a different meaning.**
What. TAKEN is typed at the run's terminal (BDR:93, :259-264; D-511 (1)). There is no SSH (D-544) and no screen-sharing server (D-553), and every remote session is view only (D-497), so the terminal is the Pi's own keyboard and screen. Its position follows the Pi (control enclosure in the print area, FS:427) and the KITT LINK screen and keyboard choices still open: the screen and enclosure positions wait for the report (Q-170, D-543), and the wired keyboard (PQ-118) is deferred to the report (D-544 (4)). From the print-area position the unloading station is about 10.9 m away by route (PA-16). TAKEN releases the next leg (BDR:93-96), so whatever confirms the pickup is a train-release trigger. The BOS-1 protocol defines DONE as delivered (BOS1_PROTOCOL.md:35); its example places DONE after the elevator's DONE without naming the pickup (:46-51); BODC MAJOR 13 reads this as loading, while the chain sends DONE after pickup (DBOD:74).
Evidence. decisions.md:294 (D-497), :341 (D-544), :350 (D-553), :340 (D-543); system-review.md:1658 (PA-16), :824 (P5-138).
Recommendation. Owner question PQ-306. Set DONE's meaning in the BOS-1 link spec (D-545).
D-527. BC-308.

**P5-308 (SAFETY) A station e-stop stops that station's motor but not the train; this is decided, and the residual exposure is a report item.**
What. D-509 says each station's e-stop removes that station's motor power and the master drops track and station power. Q-152 offered one e-stop loop dropping the boosters and every station motor (questions.md:60); the owner answered with D-509, and D-518 records that the one-loop point was settled by D-509 (decisions.md:315). It is not asked again here. Main's full-size text asks for one loop that drops every booster's track power and the lift and elevator (docs/full-size-layout.md:423-425); that text predates D-509, and its 'lift' is most likely the track lift that D-524 dropped (Ron's reading). The residual exposure: a person at the loading or unloading station is exposed to the train as well as the machine. The car stops between the unloader plates over the track, gaps to the gondola and tower legs are 2.5 and 3.3 mm (#173 7931187866), and at the first full-size runs a person reaches to the car (P5-315). Trains are stopped by the master at the control enclosure and by ES6 and ES7 for reach (FS:701-705), and every full-size live run has a second person with e-stop reach (CLAUDE.md:56-57). Q-181 (latching) is a separate question and is not asked again here.
Evidence. decisions.md:306 (D-509), :315 (D-518), :321 (D-524); questions.md:60 (Q-152); FS:699-706.
Recommendation. A report item under D-525 and D-533: the exposure at each station and how the master, the reach e-stops and the two-person rule cover it. Design note, with PQ-301 and not a re-ask of D-509: an ES2 relay contact in series with the unloading cut-out coil would also make the unloading siding dead when ES2 is pressed, without stopping trains elsewhere (BC-309); an ES1 contact could do the same in the D-506 loading coil (UNVERIFIED).
D-527. BC-309 (UNVERIFIED).

**P5-309 (MAJOR) Glacier Station cannot be wired to the one board its tower now holds, and the station position differs between #173 and the study.**
What. riley316's narrowed tower holds one Rev H board and asks whether one or two boards live at the station (#173 7939025114 item 1). The unloader needs 8 inputs against 5 (PA-28), plus the not-home contact (D-511 (4)), the gondola permissive (PA-10) and a plates-open-and-clear sensor with an active healthy signal (D-511 (3), PA-9). With the main about 1.4 ft from the east wall, the study has the fridge, elevator, unloader and wall lift stand on the room side of their sidings or reach across the main, and leaves the choice to the station designs (FS:588-591); #173 fixes the lift to the wall with the track at 193 mm from it (7931187866; 7939025114 item 2), and PA-36 records the wall fixing.
A second board is more than a board: it needs a J5 adapter on a hub port (H1 then takes 7 to 10 devices against L-5's 6 to 9; PA-15), up to two more ES2 relay contacts (PA-30 already counts four for ES2; BC-309), and a 24 V feed (the station supply is held, D-426). An input that gates the unloader motor locally (HOME, the plate limits, S7) only stops the motor without the Pi if it is on the board that drives the motor; on the second board it reaches the motor only through the Pi.
Evidence. system-review.md:1682 (PA-28), :1698 (PA-36), :1656 (PA-15), :1686 (PA-30), :1433 (L-5).
Recommendation. For riley316 through Ron: at least two boards at Glacier Station, or a remote box (the end bay he names), with an input-by-input allocation written together with the wall-lift table under P5-303, in which every input that gates the unloader motor (HOME, plate limits, S7) is on the board that drives the motor. With it: the hub port and adapter count with 7 Rev H boards, the ES2 contact count with three boards at the pickup corner, and the second board's 24 V source. The station position follows the owner's site measurements (D-536) and the floor-standing frames of the study.
D-527. Not possible on one board (PA-28); hub ports, ES2 contacts and the second board's supply UNVERIFIED until allocated (BC-310).

**P5-310 (MAJOR) The newest hatch concept closes by its own weight onto a train.**
What. The low-headroom hatch is a slab that goes up and over into the wall, closes by its own weight with about 2.4 N on a train at most, and holds open with power off (#173 7939025114 item 4). #190 requires that a hatch does not close on a train; DBOD 6.4 option 3 notes that a hatch closing by weight conflicts with that unless the close is prevented while a train is present (DBOD:262-268). The hatches sit inside the wellness reversing section (D-554). The wall door near the ceiling is acceptable once riley316 has reviewed it (D-536), and W1 is not rated (D-546 (5)).
Evidence. decisions.md:333 (D-536), :343 (D-546), :351 (D-554); questions.md:56 (Q-156).
Recommendation. Input to R-wall-hatch (D-502), not an owner question now: the evaluation states how a closing slab is kept off a train and a hand, and its state on power loss, before Q-155 and Q-156 return.
D-527. Not designed.

**P5-311 (MAJOR) The fridge has no hold at rest, no release permissive from the cart, and no stated e-stop behaviour for the compressor.**
What. riley316 plans the stepper off at rest (#172 7896115574), so at rest only the motor's detent holds the barrel; back-stroke torque with a full box is 0.92 N.m (about 0.4 with friction) against 0.59 N.m holding (same comment). Whether the stack can turn an unpowered barrel at HOME is UNVERIFIED (U-306); BODC MINOR 6 records the back-drive as an uncommanded release path. A release reaches the cart only by the Pi's sequence (PI_PROTOCOL.md:59-61), and the protocol's example code starts the fridge right after sending GO without waiting for STATE ARMED (PI_PROTOCOL.md:87-89), so a port owner copied from the example would release before the elevator is armed; the fridge board has no free input for cart at bottom (L-73, BC-305), so a release with the cart off the bottom drops the can at the outlet. D-509 lists the fridge among the stations; what ES1 and the master do to the compressor, and how the minimum off time applies after an e-stop, are not stated (D-437).
Evidence. decisions.md:234 (D-437), :337 (D-540); system-review.md:1700 (PA-37), :822 (P5-137).
Recommendation. For riley316 through Ron, on #172: a barrel hold proven with the driver off at rest and with 24 V removed (D-540); an outlet stop that lets a can out only with the cart at the bottom (mechanical, or a cart contact after input reallocation); and the compressor's behaviour on ES1, on the master and on power return. In the D-545 link spec for the fridge and the elevator: no fridge release before STATE ARMED, against the protocol's example code.
D-527. Not possible on board 2 as allocated (BC-305).

**P5-312 (MAJOR) No Pi code exists for any link in the chain.**
What. On main 8f52c19 services/pi_services has beer_orders.py, beer_signal.py, dispatcher.py and dispatch_map.py; none opens a station port. The BOS-1, elevator, fridge, unloader and lift owners, the run service and the dispatcher store are NEW (BDR:144-151; docs/dispatch-design.md section 10; P5-102). The leg routes and stop-beam aliases are not in the sketch (BDR:144-147).
Evidence. As cited; review/orders-beer.md:67.
Recommendation. Keep BDR's build order (BDR:307-325), with each station owner written to its D-545 link spec and off by default (CLAUDE.md, serial ports).
D-527. n/a.

**P5-313 (MINOR) Docs on main still offer Wi-Fi and the Pi header for the chain.**
What. docs/fridge-research.md:125 and docs/epicac.md:242 propose ESP32 nodes taking the order signal over MQTT; docs/fridge-research.md:15 describes the fridge ESP32 draft; docs/epicac.md:145-153 offers the Pi GPIO header (already finding 13 of review/orders-beer.md). D-344 (3), D-377 and D-553 bar wireless on these machines and every layout board; D-267 bars the header.
Recommendation. A docs fix PR naming J5 as the only link for the order-light row on a Rev H station.
D-527. n/a.

**P5-314 (MINOR) Timing appears in the chain only as timeouts; the link specs must keep it so.**
What. #173 gives "the train may leave about 7.5 s after it stopped" (body, step 4) and BDR uses timeouts (15 s after LOADED, 30 s ARM, 10 s ON_TRAIN) that end in HOLD (BDR:89-91). None of these releases a train or a machine. D-222 bars timing separation.
Recommendation. Each link spec (D-545) states that every release is a sensor or a person and that a timeout only holds or faults.
D-527. n/a.

**P5-315 (MAJOR) At the first full-size runs a person takes the can from the car at about 2.30 m beside a live siding.**
What. D-511 (1) has a person take the can and type TAKEN until the unloader is commissioned; the wall lift is not integrated until fully tested (D-519, D-524); the rail is at about 2.30 m (D-523). The person reaches up to the car, probably from a step, with the loco 2.5 to 3.3 mm from station parts (#173 7931187866), and with the train's siding live. A cut-out whose coil is fed only through the plates-open-and-clear contact does not change that: the plates are open, or not yet fitted, throughout this phase, so that contact is closed and the siding stays live. A dead siding during the pickup needs a separate means in series with the coil, operated by the person: a key switch at the pickup, open at PICKUP (PQ-301 (a); BC-307, UNVERIFIED). On the full layout every live test with the train or a lift energized needs two people and e-stop access: here one at the pickup and one with e-stop reach watching KITT LINK (CLAUDE.md:56-57; docs/SAFETY.md:61-62; docs/full-size-layout.md:420-422). BODC MAJOR 6 already records that the full-layout test order lacks this rule (review/delivery-bod-check-2026-12-22.md:23).
Evidence. decisions.md:308, :316, :320, :321.
Recommendation. Make the first full-size pickup position part of the commissioning report (D-534): a step or platform, ES2 in reach, two people as above, and the siding dead while the hand is in by the pickup key switch of PQ-301 (a).
D-527. Depends on PQ-301; key switch UNVERIFIED (BC-307).

### Owner questions

PQ-302 of the draft is withdrawn. It asked whether each station e-stop should also drop track power, which is the Q-152 one-loop option (questions.md:60) that the owner answered with D-509; D-518 records that the one-loop point was settled by D-509 (decisions.md:315). The residual exposure is a report item (P5-308), and the one new idea in it, a station relay also opening its own siding cut-out, is a design note inside PQ-301 (a). The remaining ids are kept so that references stay stable.

#### PQ-301 (SAFETY) Unloading siding track cut-out (P5-306, P5-315)

**Question.** Does the unloading siding get a D-506 style track cut-out, and if so, which contacts must be closed for its feed to be live?

**Background.** D-511 left the cut-out unticked and says "train stopped" still needs a defined source. D-511 (4)'s not-home hold covers routes only and has no CSB1 pin yet (P5-301). A coil fed only through the plates-open-and-clear contact (D-511 (3)) makes the siding dead while the plates grip, but keeps it live whenever the plates are open, which includes the manual pickup of the first full-size runs (D-511 (1); P5-315). Design note: an ES2 relay contact in the same coil chain would make this siding dead when ES2 is pressed. That adds a local track stop to D-509's station e-stop for this siding only; it does not change D-509 or D-518 for the rest of the layout (P5-308).

**Options.**
- (a) Cut-out with three contacts in series: plates open and clear, a pickup key switch, and an ES2 relay contact. How: a relay in the unloading siding feed, its coil fed from the unloader's 24 V through the plates-open-and-clear contact (D-511 (3)), a key switch at the pickup (closed at RUN, open at PICKUP) and one ES2 relay contact; open on a broken wire or a lost coil; the BD20 stays upstream; until the unloader is installed a recorded link stands in for the plates contact (BC-307, BC-309). Pros: no train in the siding can move by any means while the plates grip; "train stopped" gets a physical source; with the key at PICKUP the siding is dead while a person reaches in, at the first runs and after; an ES2 press also makes this siding dead; needs no CSB1 pin. Cons: a relay, a gap set, a key switch and one more ES2 contact (up to seven, BC-309); the BD20 is blind while the section is dead (P5-305); keep-alive coasting to be checked (U-312); a welded contact fails unsafe unless the relay is force-guided and monitored or read back (BC-306); the person must turn the key before reaching in; the link must be removed at commissioning. Effect on the rest: dispatcher rule P5-305; the plates sensor must be a contact or give an active healthy signal (PA-9); ES2 relay choice; the commissioning report states the key procedure (D-534). All parts UNVERIFIED.
- (b) Cut-out on the plates contact only. How: as (a) without the key switch and the ES2 contact. Pros: fewer parts; "train stopped" gets a physical source while the plates grip. Cons: the siding is live whenever the plates are open, so during every manual pickup and at the first full-size runs; an ES2 press does not stop a train in this siding. Effect: dispatcher rule P5-305; P5-315 stays open.
- (c) No cut-out; D-511 (4) alone. How: the not-home hold at the CSB1 once an input exists. Pros: no track change. Cons: hand-throttle driving not covered; depends on PQ-305; the siding is live during the pickup. Effect: "train stopped" stays undefined.
- (d) Wait for stakeholder report. How: deferred to the D-525 report as an open item (D-526, D-533). Pros: discussed with the stakeholders. Cons: the unloader design and the first full-size runs wait on it. Effect: D-481 keeps live runs with the unloader refused meanwhile.

**Ron's advice.** (a), because it is the only option that covers every way of driving a train, makes the siding dead while a hand is in it once the key is at PICKUP, and needs no new CSB1 input; every part of it still needs the D-527 check of BC-307 and BC-309.

#### PQ-303 (SAFETY) Can fall protection at the transfer points (P5-302)

**Question.** Must every can transfer point have a catch below it and a hardwired check that the receiving car or cart is in place?

**Background.** The rail is at about 2.30 m. Only the Pi checks that the car is under the elevator ramp and that the gondola is under the unloader. L22's station catch is proposed, not confirmed.

**Options.**
- (a) Catch and hardwired permissive. How: confirm L22's catch under the elevator shaft and ramp, fridge outlet, unloader roll-off and gondola path; a mechanical stop at the elevator ramp end and at the unloader roll-off that only the car or gondola in place opens, or contacts the station boards read (JP3 re-bridge or a second board, BC-304; PA-10). Pros: a Pi fault or a wrong port cannot drop a can on a person. Cons: mechanical design on #173; inputs are short. Effect: #173 ramp and roll-off designs; L22 for stations confirmed.
- (b) Catch only. How: L22 at the stations; permissives through the Pi. Pros: no mechanism change. Cons: a dropped can still leaves the station, only the catch stops it. Effect: L22 confirmed for stations.
- (c) Pi checks only. How: the arrival check and the Pi's permissives. Pros: nothing new. Cons: depends on software and the right port (P5-101). Effect: none.
- (d) Wait for stakeholder report. How: deferred to the D-525 report as an open item (D-526, D-533). Pros: the catch and the mechanisms are discussed with the stakeholders. Cons: the #173 ramp and roll-off designs go on without the rule. Effect: no can is lifted on the layout before power returns anyway (D-215, D-451).

**Ron's advice.** (a), because the Pi check alone depends on software and the right port (P5-101), and a can of about 0.37 to 0.39 kg falling from about 2.30 m lands in a room in use.

#### PQ-304 (SAFETY) Pinch protection at the pickup (P5-303)

**Question.** Does D-482's rule (detect a hand and release, not only stop) also apply to the wall lift at the pickup opening?

**Background.** The lead screw can produce hundreds of newtons before efficiency losses; the hand-clear sensor is open and the beams fail "clear" on a broken wire (PA-9). D-540 requires the lift to hold with power removed by a brake, self-locking stage or counterweight (decisions.md:337). D-482's reason for release is that a power-cut stop leaves a hand trapped (decisions.md:279), and a basket held with power off does exactly that to a hand under it. The hand-clear sensor competes for the wall-lift board's one spare input (input table under P5-303).

**Options.**
- (a) Yes: extend R-unloader-pinch to the lift. How: measured force at the chosen motor current; a guard that leaves the basket path reachable only at the bottom and stopped; a hand-clear sensor with an active healthy signal; motion only with hand clear proven; and a D-540 hold that cannot trap a hand: guard geometry with no trap point under the held basket, a counterweight balanced so a hand can lift the basket, or a release path (hand brake release or a back-drivable stage). Pros: same rule at both places a hand meets a machine; D-482 and D-540 both met. Cons: lift design work; one input for hand clear (or JP3 re-bridged). Effect: #173 lift and towers; D-540's hold for the lift narrows to the methods that do not trap; the wall-lift input table.
- (b) Guard and hand-clear sensor only. How: as (a) without the force evaluation and with any D-540 hold method. Pros: less work. Cons: force unknown; a brake or self-locking stage can hold a trapped hand. Effect: as (a), partly; D-540 unchanged.
- (c) Wait for stakeholder report. How: deferred (D-526, D-533). Pros: discussion first. Cons: the lift and tower design goes on without the rule, and the hold method may be chosen before it. Effect: the lift stays not integrated until fully tested (D-519, D-524).

**Ron's advice.** (a), because the lift's power-off hold is the case D-482 names, a stop that leaves a hand trapped, and a counterweight or a no-trap guard meets D-540 and D-482 together.

#### PQ-305 (SAFETY) How station holds and stop beams reach the CSB1 (P5-301)

**Question.** How should the stop beams and the station holds (the unloader's not-home hold, and cart at bottom if a CSB1 input is the chosen method) reach EX-RAIL on the CSB1?

**Background.** 4 stop-beam inputs on the oval (BDR:30-34), up to 2 more if the parking siding gets beams (BDR:74, UNVERIFIED), and up to 2 station holds: 6 to 8 inputs against about 5 free pins without the 8874, none with it; 3.3 V; 9 to 11 m at full size; no isolation designed. Cart at bottom is accepted in principle with the method open (D-510 (1)); the D-506 cut-out is one candidate method and needs no pin. Q-183 (PAQ-2) and Q-163 (PQ-115, block occupancy to EX-RAIL) are related and deferred; this question does not re-ask them.

**Options.**
- (a) One isolated input board at the CSB1. How: an optocoupler per input, field loops powered from the station side, open loop reads stop or not home, into direct pins or a 3.3 V I2C expander EX-RAIL reads. Pros: Pi-independent as decided; one barrier point; could also take BD20 outputs if PQ-115 picks the CSB1. Cons: a new board and cable runs; expander support on the KITT build UNVERIFIED (U-302). Effect: CSB1 pin plan; PAQ-2's 8874 choice sets direct or expander.
- (b) Relay cut-outs instead of CSB1 inputs where possible. How: D-506 pattern at each station siding (PQ-301); only the stop beams need CSB1 inputs. Pros: fewer inputs (4 on the oval, up to 6 with parking beams); covers hand throttles. Cons: the not-home hold of D-511 (4) is placed "at the CSB1 or the station node", so replacing it with a cut-out amends D-511 (4) unless the cut-out is accepted as the station-node hold; the beams still need (a). Effect: as (a), smaller. For cart at bottom, choosing the D-506 cut-out stays within D-510 (1).
- (c) Through the Pi until a CSB1 bridge exists. How: holds read by station boards and enforced by the Pi. Pros: no new hardware. Cons: not Pi-independent, against D-511 (4) and D-517 DR3 (a), and against the purpose of D-510 (1). Effect: those decisions amended.
- (d) Wait for stakeholder report. How: deferred (D-526, D-533), with Q-183. Pros: decided together with the 8874 and route c choices. Cons: the CSB1 pin plan and the leg sketch wait. Effect: no automated leg runs before these inputs exist (D-517, D-510).

**Ron's advice.** (b) with (a) for the remaining inputs, because cut-outs need no pin and also stop a hand-driven train, and the 4 to 6 beam inputs still need isolation over 9 to 11 m.

#### PQ-306 (MAJOR) Where unloading is confirmed at full size (P5-307)

**Question.** At full size, how does the person who took the can confirm it, so that the next leg may start?

**Background.** TAKEN is typed at the Pi's own keyboard (D-511 (1)); remote sessions are view only. The keyboard's position follows the Pi (control enclosure, FS:427) and choices that are already open and not asked again here: the KITT LINK screen and enclosure positions (Q-170, D-543) and the wired keyboard (PQ-118, deferred to the report, D-544 (4)). TAKEN releases the next leg (BDR:93-96), so the confirmation is a train-release trigger and needs its own message class and allowlist in a D-545 link spec. P5-138's action records BOS-1 as display and request only (system-review.md:824). At full size two people attend every live run (CLAUDE.md:56-57).

**Options.**
- (a) At the Pi keyboard, placed within sight of the pickup. How: follows Q-170 and PQ-118. Pros: no new hardware; no new trigger. Cons: ties the enclosure or keyboard position to the pickup. Effect: Q-170 and PQ-118 options, decided in the report.
- (b) A card tap at BOS-1 by the person taking the can. How: BOS-1 stands at the pickup (FS:701); the Pi accepts a tap while that order is at the pickup as TAKEN, logged with the card. Pros: existing hardware; identifies who took it. Cons: makes BOS-1 input a train-release trigger, against P5-138's display-and-request-only action; any card at the reader, including a new order tap or a copied UID (P5-138), could start a train while a hand is at the car or gondola; needs its own D-545 message class, a confirm gesture distinct from an order tap, and protocol changes. Effect: amends D-511 (1) for full size; changes the BOS-1 link spec and P5-138's action.
- (c) A wired CONFIRM button at the pickup. How: one input on a pickup-corner board (the wall-lift spare, IN5 with JP3 re-bridged, or the second Glacier Station board, P5-303 and P5-309), sent to the Pi as its own message class. Pros: a dedicated gesture at the pickup that cannot be confused with an order. Cons: competes for the wall-lift board's one spare input with hand clear and the unloader (P5-303); still a train-release trigger, so it needs its D-545 class. Effect: input allocation; the lift or Glacier Station link spec.
- (d) Wait for stakeholder report. How: deferred (D-526, D-533), with Q-170 and PQ-118. Pros: decided with the enclosure and keyboard positions. Cons: the station link specs wait for the answer. Effect: the typed TAKEN of D-511 (1) applies meanwhile.

**Ron's advice.** (c) for full size if the input allocation leaves an input free, otherwise (d) with Q-170, because a dedicated button at the pickup cannot be mistaken for an order, while (b) would turn the order station into a train-release trigger. The typed TAKEN stays the fallback, and the test oval stays typed.

### Unverified items

| Id | Item | What must be checked |
|---|---|---|
| U-301 | Free CSB1 header pins without the 8874 shield | Count against csb1-pins.svg and the EX-CSB1 pad nets: PAQ-2 gives about ten, PA-26 lists four usable for detectors |
| U-302 | EX-RAIL reading an I2C expander on the KITT CommandStation-EX 5.6.6 CSB1 build | Build and bench read, including read rate for the stop beams |
| U-303 | Fridge outlet height, cart bottom height | Measure on the build |
| U-304 | Can mass | Weigh the owner's can (0.39 kg assumed in #172; about 370 g in docs/fridge-research.md:74) |
| U-305 | Lift motor model, torque, screw efficiency, TMC2209 current | Read the motor label; measure force at the pickup |
| U-306 | Whether the can stack turns an unpowered fridge barrel at HOME | Bench test with 1, 2 and 3 cans, driver off |
| U-307 | Can retention on the car at a stop with no ramp and on curves | Bench test on the can car |
| U-308 | Cut-out relay part, coil supply, contact rating for DCC at 6 to 10 A, second and third poles on the bottom switch; welded-contact detection (force-guided relay with a monitored auxiliary contact, or read-back before GO) | Datasheets; switch part; L-94 |
| U-309 | BOS-1 Wi-Fi inactive in the flashed MicroPython build | Radio scan at commissioning (D-553) |
| U-310 | Station positions at full size | joe-braun-FLOW's site measurements (D-536); room side or wall |
| U-311 | Elevator top ramp (85.5 mm run): can speed at the car, alignment tolerance | Design and bench test (BDR:236) |
| U-312 | Keep-alive coasting into a dead section | Bench, per loco |
| U-313 | Elevator shaft guarding | #173 or the elevator drawings |
| U-314 | Hatch force on a train (about 2.4 N) and power-off states | R-wall-hatch |
| U-315 | Wall-lift board input allocation; whether the pickup beam is also S6 hand clear | riley316's input table for boards 3, 4 and the second Glacier Station board (P5-303, P5-309) |
| U-316 | Pickup key switch for PQ-301 (a): part, contact rating at the coil current, key procedure | Datasheet; commissioning report (D-534) |
| U-317 | ES2 relay with up to seven isolated contacts, or a second relay on the ES2 loop; J6 contacts at about 0.66 mA | Relay choice (PA-30, BC-309) |
| U-318 | Hub H1 port count with 7 Rev H boards (7 to 10 devices) and its supply | Hub choice (L-5, PA-15) |
| U-319 | Whether the elevator needs fan control (JP3 re-bridge frees IN5 with the fan always on) | Elevator design (#173); revH/README.md:24 |
| U-320 | Gap set, cut-out section and IR positions on the unloading siding (two turnouts, both rails gapped at both ends) | Layout study and track design (FS:708-711 pattern) |

### For the stakeholder report (D-525)

The report must explain, for everyone:
1. The beer chain in plain words, with step3-beer-chain-sequence.svg: who orders, what each station does, which steps the CSB1 commands (train motion only), which the Pi sequences, and which a person confirms.
2. The fail-safes, with step3-beer-chain-safety.svg: every interlock in I-1 to I-24, which ones work with the Pi offline, and which also stop a train driven by hand; the D-540 passive safe states; the D-509 e-stops and the open latch question (Q-181); the two-person rule for every full-size live run (CLAUDE.md:56-57; docs/SAFETY.md:61-62).
3. That no step keeps a train and a machine apart by timing (D-222).
4. The physical gaps found here and how each option would close them: the CSB1 inputs (PQ-305), the station board count and what each added board needs (P5-309, BC-310), the wall-lift input table (P5-303), the car-present and gondola permissives (PQ-303).
5. The open owner choices with their options, pros, cons and effects: PQ-301 and PQ-303 to PQ-306 (PQ-302 withdrawn, see P5-308), and the deferred cards that bear on the chain (Q-155, Q-156 through R-wall-hatch; Q-170 enclosure; Q-181 latch; Q-183 CSB1 pins; Q-184 machine links; PQ-118 keyboard, D-544 (4)).
6. The pinch and fall hazards (H-1 to H-6, F-1 to F-6), with figures marked as estimates, and what the first full-size runs need before a person reaches the car at about 2.30 m (P5-315).
7. What exists today (designs and two firmware files) and the build order (BDR:307-325), so readers do not take the chain as built.
8. That a station e-stop stops its own station and not the train, as decided (D-509; D-518 settled the Q-152 one-loop option), the exposure of a person at a station to the train, and how the master, the reach e-stops (ES6, ES7) and the second person cover it (P5-308).

## The full-size layout (Phase 5, step 4)

Final, 2026-12-22, for Ron XVIII. Drafted 19:45 UTC (12:45 Vancouver, UTC-7); final revised 20:35 UTC (13:35 Vancouver, UTC-7) after an adversarial check of the draft, whose 29 points and their outcome are listed in step4-corrections.md. Desk review only: nothing was bought, built, wired, flashed or powered (D-215 as amended by D-451). Method: the test-oval design of step 1, step 2, the physical connections audit (PA-, L-, P- ids) and item J (J-, JQ- ids) is scaled to the combined route revision 2 at its 14-turnout maximum build-out (D-554), with the kitchen and wellness room part (phase 1) worked first. Every link and power path added here is checked under D-527 against the part data already cited in the audit and item J; only what they do not cover is added. The reversing section and the boot modes were checked against the DCC-EX CommandStation-EX v5.6.6-Prod source (version.h:6, copy read 2026-12-22: MotorDriver.h:36-52, :287-303, :372-384; MotorDriver.cpp:555-670; TrackManager.cpp:114-120, :390-395, :407-432, :506-518; EXRAILMacros.h:531, :719). Sources: review/full-size-layout-study-2026-12-22.md (FS below) sections 3, 6.3b, 6.3c, 6.6, 6.7, 8, 10 and Appendix A, with Figures 8 and 9; review/full-size-layout-study/site-visit-sheet.pdf; main at 8f52c19: docs/full-size-layout.md (FSL below), docs/inventory.md, docs/block-lights.md, docs/hardware-reference.md, docs/SAFETY.md, hardware/parts and hardware/wiring; PR #122 at 1c1482b (docs/full-layout-block-control.md, hardware/3d/block-hut/README.md) and PR #133 at 7074bc9; review/turnout-interlock-2026-12-21.md part B (TI below); handoff/ron.md, entry 00:03 UTC 2026-12-21 (17:03 Vancouver 2026-12-20, UTC-7); decisions.md and questions.md on the coordination branch (local 7b4a9ae; origin 91494a0 read for D-566 and the Q-190 status). joe-braun-FLOW's site material has not arrived; items that depend on it are marked PENDING SITE.

Diagrams (D-525): review/phase5-steps-3-5/step4-districts-and-buses.svg (figure a: power districts, boosters, district buses and control buses on the combined route at full build-out, schematic, not to scale) and review/phase5-steps-3-5/step4-phase1-wiring.svg (figure b: phase 1 wiring with the reversing section).

Names used here that are not in any record and are this review's proposals: power districts PD-1 to PD-5; blocks NS1, NS2, SM1, LDS, UNS, SG1, SG2, IW1, WR1, WR2, NW1, NW2, PNM, PNS, UT1, AL1, SG3, SS1, PSM, PSS; turnouts T-LD1, T-LD2 (loading siding), T-UN1, T-UN2 (unloading siding), T-PN1, T-PN2 (north passing siding), T-PS1, T-PS2 (south passing siding); monitor nodes M-PD2 and M-PD1; enclosure terminal blocks TB-1 to TB-3 in phase 1 and TB-1 to TB-5 at full build-out; 12 V zones Z1 to Z5 in phase 1. No district or block name equals a block, district, wall, rule, seismic category or site item already in the record (J-7, PQ-123): the draft's N1, S2 and W1 were changed because N1 and S2 are the study's seismic restraint categories (FS:217-220, D-528, D-532) and W1 is the wellness room wall (FS Appendix A). T-A, T-W, T-L, T-E, T-S and T-J are the study's names (FS:579).

### Summary

1. The route basis is the combined route revision 2: about 255 ft of main, about 35 ft of passing sidings and the two station sidings, 14 turnouts at maximum build-out (FS:576-580, D-554). Phase 1 is the inner loop and the wellness route, about 121 ft of main with 6 or 8 turnouts (FS:511-528). Q-190 (6 or 8) is still open: the owner's board row (20:14:24 UTC) chose (b) 8 turnouts, and the owner then typed 'actually, wait until the stakeholder report' in Bassam II's session; Ron holds the card open until the owner confirms which stands (handoff/ron.md, 20:1x UTC).
2. The test oval's arrangement (one command station CSB1 and one booster CSB1, D-440) scales to five power districts: three in phase 1 (PD-1 inner loop, PD-2 wellness reversing section, PD-3 station district) and two more at full build-out (PD-4 north straight and U-turn, PD-5 arrival leg and south straight). Phase 1 needs 2 CSB1; full build-out needs 3. Each booster output is limited to 2.25 A by the 5 A barrel jack (PA-2).
3. Every turnout in this plan is on a booster output. Item J's J-7 action forbids turnout blocks on a booster district until P5-110 is fixed (booster trip latched, reported and restored), because the DRV8874 retries a frog short every 2 ms with no end. The JQ-8 advice on Q-188 (turnout blocks on the main district) can be followed for at most one district with one command station. The P5-110 fix is therefore a gate before any turnout block is powered (P5-406).
4. A DCC-EX CSB1 output can reverse polarity by itself: CommandStation-EX 5.6.6 has MAIN_AUTO and BOOST_AUTO modes that invert the output on an over-current. The whole output inverts, so the reversing section must have an output of its own, and the RailSync feed must never come from an auto-reversing output. The firmware boots track A as MAIN and track B as PROG, so the KITT build must set the modes at boot, read them back, and refuse mode changes in service (P5-401).
5. The reversal must win a race: the neighbouring district goes to OVERLOAD after about 5 ms of fault plus over-current. With D-441's latch, a lost race latches PD-1 off; on a booster there is no restore path yet (P5-110). PD-1 and PD-3 share booster 1's jack and supply, so a short on one may drop both (UNVERIFIED). This is a bench gate before any train enters the wellness route.
6. The reversing section has no turnout node, so nothing proves PD-2 is live; when PD-2 is dead its BD20s read clear with a train standing in a hatch opening. A monitor node (M-PD2) with its DCC tap at the single far end of an unbranched PD-2 bus is advised. The same rule applies to every district: one unbranched bus with every tap at its far end, because on a branched bus a dead branch is not seen by a tap on another branch.
7. The section is about 34 ft (10.4 m) between gaps. No train length is recorded, so whether every train fits is UNVERIFIED; a train that bridges both gaps trips PD-2. Gap G1 does not fit south of the north duct band on Figure 8's geometry; its position is UNVERIFIED.
8. Detection scales to 10 BD20 in phase 1 and about 20 at full build-out. If Q-190 is answered 6, three phase 1 BD20s have no reading node and need a monitor node (M-PD1). A BD20 read by a node tapped on another district counts clear only while the block's own district is proven live. Readers range from 5 to 20 in phase 1 and 10 to 40 at full build-out, depending on JQ-10 and the D-409 pattern (deferred, D-547).
9. Nodes: 8 to 11 in phase 1 and 17 to 22 at full build-out. Treated as constant-power loads (they draw through bucks), two worst-case nodes per GST60A12 on a shared 14 AWG zone run is the limit beyond about 15 m. Phase 1 needs 4 GST60A12, or 5 with the hut fans that the PR #122 README records as an owner decision; full build-out needs 7, or 8 to 9 with fans. 18 AWG to three worst-case nodes over 20 m or more has no operating point.
10. Cable lengths fit every bus: CAN about 28 m installed in phase 1 and about 64 to 71 m at full build-out against 168 m or more allowed; district buses 12 to 31 m on 14 AWG with a wide coin-test margin. USB to the stations (7.7 to 10.9 m) does not fit one segment; that choice is open on Q-184.
11. The north passing siding's two turnouts, and the fixings along the north straight, sit over the south desk row, against L11. Moving the west turnout to open floor does not fit Figure 8's geometry without moving the U-turn over pod 1. This goes to the owner (PQ-405).
12. Block occupancy lights (five per block, owner 2026-12-12) have no data path for lights 2 to 4 at full size: they are driven from Pi data, and the Pi cannot transmit on the CAN chain (D-400 (2)). This goes to the owner (PQ-408).
13. The PD-2 bus, its feeders and the WR2 block sense lead add to the cables that must reach into the wellness room (PA-38, PAQ-8).
14. joe-braun-FLOW's site material must settle the heights, duct bands, sprinkler heads, beams, coffers, walls and floor; it cannot settle the receptacles, and photographs cannot settle the hazardous materials question on the coffer finish (D-546 (1)), which must be answered before any hanger is drilled.
15. Huts are bought only after all phases (D-246). The PR #122 hut is sized for a Mega with a PCA9685 bay, not for the D-408 node with item J's changes; its fit is UNVERIFIED.

### What changes from the test oval

| Item | Test oval (today's design) | Phase 1, kitchen and wellness (D-554) | Full build-out (D-554) | Basis |
|---|---|---|---|---|
| Main track | 4 ft by 8 ft oval, 22 in radius | about 121 ft (36.9 m) | about 255 ft (77.7 m), plus passing sidings about 35 ft | main kitt/layouts/oval-4x8/README.md:30; FS:511-528, :576-578 |
| Station sidings | none | loading about 5 ft, unloading about 4 ft (C2 coordinates) | same | FS Appendix A (C2 sidings) |
| Turnouts | 4 | 6, or 8 with T-W and T-S laid (Q-190, open) | 14 maximum | D-405, Q-190, D-554 |
| Reversing sections | none | 1 (wellness route) | 1 | main kitt/layouts/oval-4x8/occupancy.toml:94; D-554 |
| Power districts | 3 plus PROG (B2, A1, A2; B1 PROG) | 3 (PD-1, PD-2, PD-3); PROG by changeover | 5; PROG by changeover | D-440; this review |
| CSB1 boards | 2 (command station, booster) | 2 | 3 | D-440; P5-406 |
| Turnouts on booster outputs | all 4 (A1, A2), gated by P5-110 (J-7) | all 6 or 8 | all 14 | J-7; P5-406 |
| Blocks and BD20 | 6 | 10 | 20 | D-213; block table |
| Block occupancy lights | 6 fixtures, lights 2 to 5 on hut 0's PCA9685 0x46 over USB | 10 fixtures, 50 LEDs; data path for lights 2 to 4 missing | 20 fixtures, 100 LEDs | docs/block-lights.md:1-45; P5-420, PQ-408 |
| RFID readers | 12 (2 per block) | 5 to 20 | 10 to 40 | D-409; JQ-10 (deferred, D-547) |
| Turnout nodes | 4 Megas on CAN | 6 or 8 | 14 | D-387, D-408 |
| Other CAN nodes | none | 1 to 3 with 8 turnouts (M-PD2, reader nodes); 2 to 4 with 6 turnouts (adds M-PD1) | 3 to 8 | P5-403, J-16, block table |
| CAN nodes in all | 4 | 8 to 11 | 17 to 22 | this table |
| CAN chain | 5 to 7 m | about 28 m installed | about 64 to 71 m installed | L-114, L-117, P5-410 |
| 12 V node load, worst (nodes only) | about 58.7 W | about 99 to 133 W | about 221 to 247 W | J-10, P5-409 |
| E-stops | none required on the oval | ES1 to ES5 and the master | ES1 to ES7 or more and the master | SAFETY.md:63; FS:697-705; D-509, D-518 |
| GFCI | not required before first power | required | required | D-451 |
| Pi to machines | within about 2 m | 7.7 to 10.9 m by route | same | L-20, PA-16 |
| Enclosures at the track | track boxes beside each turnout | huts, one per node | huts | D-456; D-250, D-246 |
| Supervision | one person, no e-stop needed | two people, e-stop access, announced live tests | same | SAFETY.md:61-63; FSL:420-425 |

### Route basis and build phases

| Phase | Track | Turnouts | Districts | Stations and devices | Basis |
|---|---|---|---|---|---|
| Phase 1 | Inner loop (north straight from the inner west leg to the east wall, east leg, south leg, inner west leg), about 76 ft; wellness route through both hatches, about 46 ft; loading and unloading sidings | T-L, T-E, T-LD1, T-LD2, T-UN1, T-UN2; plus T-W and T-S laid with the later route stopped (Q-190, open; Ron's advice) | PD-1, PD-2, PD-3 | Loading (fridge, elevator), unloading (unloader, #173 wall lift not integrated until fully tested, pickup, BOS-1), hatch 1, hatch 2, ES1 to ES5, master e-stop | FS:511-528; D-524; D-554 |
| Later stage A | North straight west of T-W to the U-turn, north passing siding, T-A | T-A, T-PN1, T-PN2 | PD-4 | ES at the U-turn end (FS:703-704 by analogy) | FS:552-560 |
| Later stage B | Arrival leg, W2 opening, south leg west of T-S, T-J, south straight, south passing siding | T-J, T-PS1, T-PS2 | PD-5 | ES at the arrival leg; W2 opening and cabinet notch at design (D-554) | FS:552-560, :584-587; D-554 |

The order of stages A and B after phase 1 is not recorded; the owner decided only that the kitchen and wellness room part is first (D-554). Stage B depends on the W2 opening, which is settled at the design stage (D-554 (2)).

### Power districts and boosters

Proposal (first pass). Every district boundary is gapped in both rails (D-214, FSL:73-76) and lies outside any turnout, so each turnout, its frog and its guard rails stay inside one district (TI:89). Every district bus is one unbranched run from its terminal block to a single far end, with every DCC tap of that district taken at the far end (D-412; P5-403).

| District | Output | Extent | Main length | Blocks | Nodes that tap it (D-412) | Bus run from E1 to the far end, 14 AWG twisted | Phase |
|---|---|---|---|---|---|---|---|
| PD-1 | Booster 1, A (BOOST) | Inner loop except the station segment; T-L stub to gap G1; T-E stub from gap G2 | about 78 ft | NS1, NS2, SG1, SG2, IW1 | T-W, T-L, T-E, T-S (T-L, T-E and M-PD1 if Q-190 is 6) | about 31 m: one run along the north straight, down the east leg beside PD-3 without feeding it, along the south leg and up the inner west leg, far end near T-W | 1 |
| PD-2 | Command station, B (MAIN_AUTO) | Wellness route between gaps G1 and G2 | about 34 ft | WR1, WR2 | none: M-PD2 proposed (P5-403) | about 24 m: one run up the lounge leg past the WR1 feeders and back, east along the north straight outside the room, far end at the WR2 south end | 1 |
| PD-3 | Booster 1, B (BOOST) | East leg from just north of T-LD1 to just south of T-UN2, with both station sidings and the D-506 cut-out | about 10 ft main, about 9 ft sidings | SM1, LDS, UNS | T-LD1, T-LD2, T-UN1, T-UN2 | about 12 m | 1 |
| PD-4 | Booster 2, A (BOOST) | North straight west of T-W, T-A, north passing siding, U-turn | about 55 ft, siding about 17 ft | NW1, NW2, PNM, PNS, UT1 | T-A, T-PN1, T-PN2 | about 17 m | A |
| PD-5 | Booster 2, B (BOOST) | Arrival leg from T-A's fouling point, loop, south straight, south passing siding, south leg west of T-S through W2 | about 70 ft, siding about 17 ft | AL1, SG3, SS1, PSM, PSS | T-J, T-PS1, T-PS2 | about 22 m | B |
| (RailSync) | Command station, A (MAIN, no track) | Feed to every booster J110 inside the enclosure | none | none | none | under 0.5 m (L-25) | 1 |
| (PROG) | Command station B by changeover | Programming track at the enclosure | short | none | none | inside the enclosure | 1 |

Physical checks of the plan (D-527):

1. Outputs and boards. The CSB1 has two outputs, J101 (A) and J103 (B) (P-10). Phase 1 uses all four outputs of two boards; full build-out uses all six of three boards. D-501 growth needs a fourth CSB1 or an 8874 shield (PQ-402). The test oval's B1/B2/A1/A2 names stay with the oval (P5-144, PQ-123 on Q-164).
2. Current. MAX_CURRENT 2250 mA or less per output keeps each board's two outputs plus logic under the 5 A jack (PA-2, L-22). TI section 1 estimates about 4.6 A steady (5.2 A at 0.6 A per sound loco) for 6 locos and 30 to 36 cars on a 100 ft layout (TI:13, :43; assumptions, not measurements). D-501 growth on the 255 ft route is not estimated. A district with several sound locos and lit cars in it at once may exceed 2.25 A. Measured draw per loco is still required (FSL:60-64). UNVERIFIED.
3. Coin test. 14 AWG is 8.28 milliohm per metre per conductor (PR #122 docs/full-layout-block-control.md:324). Loop resistance for 12 to 31 m is about 0.20 to 0.51 ohm, giving 23 to 60 A short current at 12 V on wire alone against the 4.5 A (twice 2.25 A) the quarter test needs (FSL:79-82, :89-91). About 2.2 ohm or more remain for rail, feeders and joints at 12 V. L-119 and FS:640 give about 41 m from E1 to the oval's far end by a single run; this plan splits the oval into PD-4 and PD-5 fed separately, so each of those runs is 17 to 22 m; at 41 m the loop is 0.68 ohm and still passes at 4.5 A. Rail resistance is not assumed (main hardware/parts/track-section.toml:4). Possible on wire; rail UNVERIFIED.
4. Terminals. The CSB1 track plugs take 16 to 28 AWG; each output needs a pigtail to a terminal block (PA-23, L-23).
5. RailSync. One command-station output feeds every booster's J110 in parallel; with the external series resistor of PA-24 each opto input takes about 4.8 mA, so two boosters add about 10 mA to an output whose trip is amps. A dedicated RailSync output meets D-412 as recorded; whether it stays dedicated is open (PQ-111 on Q-164, PAQ-2 deferred on Q-183). If PAQ-2 (b) is chosen instead, CS A can feed PD-1 and RailSync together and booster 1 B is freed, at the cost that a PD-1 short drops every booster district after 100 ms (PA-23, P5-127).
6. BD20. Every output is 5 A or less, so the BD20 keeps up to 4 turns (TI:27). A booster above 5 A limits it to 2 turns (P5-407).
7. Latch, restore and turnout blocks. Booster districts PD-1, PD-3, PD-4 and PD-5 inherit P5-110: nothing yet latches, reports or restores a booster trip (PQ-104 on Q-164). Every turnout in this plan is on a booster output. Under J-7 no turnout block may be laid live in a booster district until P5-110 is fixed, because the DRV8874 retries a frog short every 2 ms (system-review.md:2068-2072). This conflicts with the JQ-8 advice on Q-188 (turnout blocks on the main district), which cannot be followed at full size with one command station: CS B is PD-2, which has no turnout, and CS A is the RailSync feed. With PAQ-2 (b) one district (PD-1 or PD-3) could move to CS A, at the P5-127 cost above, and the rest stay on boosters. The P5-110 fix is therefore a gate (Build order steps 1 and 6). PD-2 on the command station is where EX-RAIL sees trips (D-440).
8. Shared booster supply. PD-1 and PD-3 are both on booster 1, which has one 5 A jack and one supply (PA-2, P-13). During a short the DRV8874 chops at 6 A minimum, 10 A typical, and retries every 2 ms in hardware for the whole 5 ms to 100 ms firmware window (J-7). Whether the shared supply holds PD-1 up during a PD-3 short (or the reverse) depends on the supply's overload behaviour, which is not chosen (P-13). UNVERIFIED; bench with the chosen supply (U-420). The same applies to PD-4 and PD-5 on booster 2.

### The reversing section under D-527 (D-554)

| Check asked by D-554 | Finding | Status | Evidence |
|---|---|---|---|
| Insulated gaps at both ends | G1: the study text puts it on the lounge leg just north of T-L, south of the north duct band (FS:566-568), but on Figure 8 the T-L diverging curve occupies Y 14.2 to 16 (fig8-combined.svg:80, svg y 296 to 275.9 at 11 px per ft from y 120) and the duct band is Y 12.2 to 14.6 (FS Appendix A), so G1 sits under the north duct band, at about Y 13.2 to 13.5, as Figures 8 and (a) draw it (fig8-combined.svg:109-110). Possible only with the gap under the band, reachable from a stepladder on open floor (L11) and clear of sprinkler heads (L14), or with T-L moved. G2 on the wellness route just south of hatch 2, between the hatch and T-E. Both rails at both gaps, clear of the fouling points of T-L and T-E, so both turnouts stay in PD-1 | G1 UNVERIFIED (site items M6, P4; U-422); G2 possible, position PENDING SITE (hatch frame, sprinkler heads) | FS:566-575; FS Appendix A; Figure 8; TI:89 |
| Section longer than the longest train | About 34 ft between gaps (FS:568-569; 34 ft is 10.4 m, the study writes 10.5 m). No train length is recorded (FS:570-571; FSL:111-113). On the oval the isolated straights are about 22 in (main kitt/layouts/oval-4x8/README.md:36-37), so every train run there today is short, but beer trains with momentum and the longest freight with 645 and 688 are not measured | UNVERIFIED | P5-404 |
| Can a DCC-EX output reverse polarity itself | Yes in CommandStation-EX 5.6.6: modes MAIN_AUTO (any platform) and BOOST_AUTO (ESP32 only) set TRACK_MODIFIER_AUTO (MotorDriver.h:39-52); on the first over-current or fault sample in the ON state the output goes to ALERT and, with AUTO set, inverts its own signal (MotorDriver.cpp:578-583), by the GPIO output-inversion bit on the ESP32 (MotorDriver.h:287-303). Set by `<= B MAIN_AUTO>` or `<= B AUTO>` (TrackManager.cpp:407-432) or by EX-RAIL SET_TRACK (EXRAILMacros.h:719). At boot the firmware sets track A to MAIN and track B to PROG (TrackManager.cpp:114-120), so the mode must be set by the KITT build at every boot. On the EX-CSB1 the two outputs have separate signal pins (MotorDrivers.h:109-111), so inverting B does not touch A. The whole output inverts, so the section needs an output to itself. A separate auto-reverser board is not required. The firmware on the replacement CSB1 is not known (U-8) | Possible with a stated change (dedicated output, modes set at boot and locked, firmware version confirmed) | P5-401 |
| Trip behaviour against the district trips | The neighbour (PD-1) also sees the gap short. In ALERT with fault and over-current it goes to OVERLOAD after 5 ms; with over-current alone after 100 ms (MotorDriver.cpp:593-631, MotorDriver.h:380-382). The AUTO side inverts only when its own track is sampled, one track per loop pass (TrackManager.cpp:506-518). The DRV8874 chops at 6 A minimum within about 3 us and retries every 2 ms in hardware (J-7). If the inversion comes later than 5 ms, PD-1 trips, and under D-441 it stays latched; on a booster it cannot yet be restored (P5-110). PD-1 shares booster 1's supply with PD-3 (check 8 above) | UNVERIFIED (bench) | P5-402 |
| BD20 on the section | BD20 is a current transformer and works with either polarity; WR1 and WR2 each get one (D-213). When PD-2 is dead they read clear (TI:91) | Possible; proof of live PD-2 missing | P5-403 |
| Hatches inside the section | Both hatches are inside PD-2. The polarity swap at G2 happens while the rest of the train is in hatch 2's opening; electrically harmless, but a failed reversal stops the train with cars in the opening, and a hatch must then not close (D-502, R-wall-hatch) | Possible with P5-403 | P5-403, P5-404 |
| RailSync | An inverted output must never feed a booster: CS A (MAIN, never AUTO or INV) is the RailSync source | Possible with P5-401's mode lock | P5-401 |

### Detection: blocks and BD20s (first pass)

One BD20 per block on the red feeder (D-213), double gaps at every block boundary (D-214). A turnout's main and siding are separate blocks (FSL:114-116). Lengths are approximate, from Figure 8 coordinates.

| Block | District | Extent | Length | BD20 read by (D-541 (6) deferred) | Phase |
|---|---|---|---|---|---|
| NS1 | PD-1 | North straight, T-W to T-L | about 12 ft | T-W node (M-PD1 if Q-190 is 6) | 1 |
| NS2 | PD-1 | T-L to the east corner and T-E, with the T-L and T-E stubs | about 16 ft | T-L node | 1 |
| SM1 | PD-3 | East leg main through the station segment | about 10 ft | T-LD2 node | 1 |
| LDS | PD-3 | Loading siding, with the D-506 cut-out section under the elevator | about 5 ft | T-LD1 node | 1 |
| UNS | PD-3 | Unloading siding | about 4 ft | T-UN1 node | 1 |
| SG1 | PD-1 | East leg south of T-UN2, corner, south leg to about X 66 | about 14 ft | T-UN2 node (tapped on PD-3) | 1 |
| SG2 | PD-1 | South leg, X 66 to T-S | about 12 ft | T-S node (M-PD1 if Q-190 is 6) | 1 |
| IW1 | PD-1 | Inner west leg, T-S to T-W | about 17 ft | T-S node (M-PD1 if Q-190 is 6) | 1 |
| WR1 | PD-2 | G1 to hatch 1 (lounge leg) | about 14 ft | T-L node (tapped on PD-1; BD20 on the WR1 feeders outside the room) | 1 |
| WR2 | PD-2 | Hatch 1 to G2 (inside the wellness room) | about 20 ft | M-PD2 | 1 |
| NW1, NW2 | PD-4 | T-W to T-A; T-A to T-PN2 | about 10 and 13 ft | T-A node | A |
| PNM, PNS | PD-4 | North passing siding main and siding | about 17 ft each | T-PN1, T-PN2 nodes | A |
| UT1 | PD-4 | T-PN1 round the U-turn to the PD-5 gap | about 19 ft | T-PN1 node or a reader node | A |
| AL1 | PD-5 | Arrival leg, T-A fouling point to T-J | about 17 ft | T-J node | B |
| SG3 | PD-5 | South leg west of T-S through W2 to T-J | about 6 ft | T-J node | B |
| SS1 | PD-5 | T-J round the arrival loop to T-PS2 | about 28 ft | T-PS2 node or a reader node | B |
| PSM, PSS | PD-5 | South passing siding main and siding | about 17 ft each | T-PS1, T-PS2 nodes | B |

Totals: 10 blocks and 10 BD20 in phase 1, 20 at full build-out, in line with FSL:250's planning guess of 20-plus boards. BD20 sub-bus and desensitising resistor for long blocks per L-121 and FSL:109-110. Unknown counts as occupied; a dead district marks all its blocks occupied (D-395). Block lengths against the longest train that must stop in a block are UNVERIFIED (FSL:111-113).

Rules added by this review:

1. A BD20 read by a node tapped on another district counts clear only while the block's own district is proven live, not the reading node's district (D-395, D-412): SG1 (PD-1, read by the T-UN2 node on PD-3) and WR1 (PD-2, read by the T-L node on PD-1).
2. If Q-190 is answered 6, T-W and T-S are not fitted, so the NS1, SG2 and IW1 BD20s have no reading node, and PD-1's taps are only those of T-L and T-E. A monitor node M-PD1 of the M-PD2 design near the inner west leg reads those three BD20s and also taps PD-1 at its far end. The LOGIC lead lengths (open collector, 10 kohm pull-up, 0.47 uF, nce-bd20.toml:44-45) to M-PD1, up to about 6 m, are UNVERIFIED (U-426). Node count in that case: 6 turnout nodes, M-PD2, M-PD1 and 0 to 2 reader nodes, 8 to 10 in all.
3. Thermal expansion. Rail joints are soldered (D-541 (5)). With gaps at every block and district boundary, the longest soldered run is the longest block (SS1, about 28 ft, 8.5 m): about 2.2 mm at 15 degrees C, on Ron's handbook figure of about 17 millionths per degree C for nickel silver (decisions.md:338; UNVERIFIED for the rail alloy, U-424). The reversing gaps G1 and G2 must stay open under expansion; a closed gap there is a short at every crossing.

### RFID readers

Readers are the PN532 V3 at 13.56 MHz on the full layout (D-446), on HSU at most three per Mega with a pull-up on each Mega RX (J-15), with an estimated TTL HSU reach of about 1 m (system-review.md:2580, UNVERIFIED). FSL:134-137 asks for at least one direction pair on a straight that is not a reversing section, and readers at the loading spot, the parking siding and the siding entries.

| Case | Phase 1 | Full build-out | Where they connect |
|---|---|---|---|
| Minimum | 5: LDS, UNS, a direction pair on the south leg (SG1 or SG2), identity on the T-L stub before PD-2 | 10: add PNS, PSS, a direction pair on NW2, AL1 | Station readers on the station turnout nodes if within about 1 m (U-409); south leg pair on the T-S node (M-PD1 if Q-190 is 6); T-L stub reader on the T-L node; others on reader nodes |
| D-409 pattern (2 per block) | 20 | 40 | Needs reader nodes for every block without a turnout node within about 1 m (J-16) |

The board for reader nodes and the count wait for the D-525 report (PQ-112, D-547; JQ-10 advice (a), reader nodes of the turnout-node design). The bench lot comes first (D-547).

### Block occupancy lights at full size

The owner asked for five status lights per block on 2026-12-12 and approved their meanings, colours and mount (main docs/block-lights.md:1-45). Light 1 is driven by the block's BD20 from its terminal 3 lamp driver; lights 2 (sensor), 3 (logic) and 4 (Pi lost) are driven from Pi data through a PCA9685 channel; light 5 (Mega lost) is a self-flashing LED that lights when the Mega lets go of the board (block-lights.md:38-45, :84-98). On the oval, hut 0's PCA9685 at 0x46 drives lights 2 to 5 for six blocks, with the data sent from the Pi over USB (block-lights.md:111-118); hut 0 stays on USB at the oval (inventory.md:177-178). The record already plans a full-size hut with its own PCA9685 at 0x46, channels 0 to 3 for lights 2 to 5 (block-lights.md:261-275), but for a hut Mega that talks to the Pi, which the D-408 turnout node on a listen-only CAN chain does not.

At full size this is 10 fixtures and 50 LEDs in phase 1 (30 white, 20 red, 10 of them self-flashing) and 20 fixtures and 100 LEDs at full build-out. D-527 checks:

1. Light 1. Possible at any node that reads the BD20: the BD20 V_POS takes 5 to 12 V (nce-bd20.toml:60-64; block-lights.md:148) and terminal 3 takes up to 150 mA (nce-bd20.toml:51-54); the LED runs at about 4 mA with R1 of 2.2 kohm from 12 V (block-lights.md:170-173). Supply from the reading node's 12 V, whose 0 V the LOGIC lead already joins to the BD20 GND. Load about 0.05 W per block.
2. Lights 2 to 4. Not possible as designed: their data comes from the Pi, and at full size the nodes are on CAN with a listen-only gateway and no Pi transmit socket (D-400 (2); J-6 action, system-review.md:2066). PQ-408.
3. Light 5 on a node. Possible in principle with hut 0's sunk wiring on a channel that is LOW whenever the node's Mega is not running the board (block-lights.md:84-98, :271); the board, its I2C address on the D-408 node and free pins are UNVERIFIED against item J's pin map (U-423).
4. Load. At about 4 mA per LED, all five lit is about 20 mA per block, about 0.1 W at 5 V, about 2 W at full build-out, plus each PCA9685's own supply current (not read). Small against the node budget; UNVERIFIED until the LED kit's data is read (block-lights.md:6-8).

### Turnout nodes, monitor nodes and huts at full scale

| Node | Phase 1 | Full build-out | Design | Supply zone (proposal, shared 14 AWG zone runs) |
|---|---|---|---|---|
| Turnout nodes | 6 (T-L, T-E, T-LD1, T-LD2, T-UN1, T-UN2) or 8 (with T-W, T-S) | 14 | D-408 working assumption with item J's changes; one per turnout (D-387) | Z1: T-S, T-W; Z2: T-L, T-E (and M-PD2 without hut fans); Z3: T-LD1, T-LD2; Z4: T-UN1, T-UN2 |
| M-PD2 monitor node | 1 | 1 | Turnout-node parts without the turnout: Mega, MCP2515, ISO1042, R1SX, 6N137 tap at the PD-2 bus far end, BD20 WR2 input, readers on HSU | Z2, or Z5 with hut fans |
| M-PD1 monitor node | 1 if Q-190 is 6, else 0 | 0 | As M-PD2; 6N137 tap at the PD-1 far end; BD20 inputs NS1, SG2, IW1 | Z1 |
| Reader nodes | 0 to 2 | 2 to 7 | J-16 (JQ-10 deferred) | Z1, Z3 or Z4 without fans; Z5 with fans |

Per node at 12 V (J current budget, system-review.md:2009): worst 14.7 W (1.22 A at 12 V), typical about 5 W; reader or monitor node about 5.2 W worst (system-review.md:2024). These budgets are drawn through bucks at an assumed 85 % efficiency, so each node is a constant-power load: when the voltage at the node falls, its current rises. Node totals, worst: phase 1 with 8 turnouts 8 x 14.7 + 1 to 3 x 5.2 = about 123 to 133 W; with 6 turnouts 6 x 14.7 + 2 to 4 x 5.2 = about 99 to 109 W; full build-out 14 x 14.7 + 3 to 8 x 5.2 = about 221 to 247 W. Typical about 45 W in phase 1 and about 85 to 90 W at full build-out.

Supply count on shared 14 AWG zone runs (constant-power load lumped at the run's end, 8.28 milliohm per metre per conductor; computed in review-work/fin4/v12.py). At 80 % loading a GST60A12 delivers 48 W and a GST40A12 32 W (J-10). With the drop on the run, a GST60A12 at 48 W can supply about 44.0 W at the nodes on a 15 m run, 42.7 W at 20 m and 41.4 W at 25 m. Three worst-case turnout nodes (44.1 W) at 25 m see about 10.2 V and the supply delivers about 51.8 W (4.3 A); at 15 m it delivers about 48.1 W. So three worst-case nodes per GST60A12 exceed the 80 % rule beyond about 15 m, and two worst-case nodes plus one 5.2 W node (34.6 W) is the working limit. A GST40A12 at 32 W supplies about 29.6 W at 20 m against 29.4 W for two worst-case nodes, with no margin; it is not advised at these run lengths.

| Case | Without hut fans | With hut fans (three CJY 12 V 0.12 A per hut, about 4.3 W per hut) |
|---|---|---|
| Phase 1, 8 turnouts | 4 GST60A12 (Z1 to Z4) | 5 GST60A12 (two turnout huts per zone, about 38 W; M-PD2 and reader nodes on Z5) |
| Phase 1, 6 turnouts | 4 GST60A12 | 4 GST60A12 |
| Full build-out | 7 GST60A12 (two turnout nodes per zone, up to two 5.2 W nodes added) | 8 to 9 GST60A12 |

The hut fans are recorded as an owner decision of 2026-12-12 in the PR #122 README (hardware/3d/block-hut/README.md:6, :22-26: three 12 V fans per hut, CJY 12 V 0.12 A), in an unmerged PR; they are counted here as worst case with all fans on. With a radial pair per node from the supply instead of a shared zone run (the JQ-1 (b) arrangement), the drop per pair is small and three worst-case nodes per GST60A12 come to about 45 W with wire losses, at about three times the cable. The supply grouping follows the rule chosen on Q-132 and Q-187 (JQ-1); where the supplies sit is PQ-406.

Huts: every turnout controller is in its own hut (D-250), bought only after all of Ron's phases, with a confidence level per item (D-246). The PR #122 hut is 171 x 93 mm outside, 166 x 88.3 mm inside, laid out for a Mega with a PCA9685 driver bay, an RS-485 module and two RJ45 jacks (hardware/3d/block-hut/README.md:46, :80-90). The D-408 node adds a stacked KS0006, MCP2515, ISO1042 on an adapter, R1SX, three bucks, three relays, two TBD62083APG, a 6N137, fuses, RJ45 breakouts and up to three reader leads (item J pin map and G7). The BD20 size is not known (README:17).

### Control buses and cable routes against their limits

Lengths are by route from enclosure position E1 (print area, FS:640) with a 20 % allowance and a drop of about 2.3 m from the enclosure to rail height at one end (the enclosure height is not set). E2 and E3 change these as FS:641-644 states; the position waits for the report (D-543, Q-184).

| Link | Medium and limit | Phase 1 | Full build-out | Verdict (D-527) | Evidence |
|---|---|---|---|---|---|
| CAN turnout chain | Cat5e, 125 kbit/s, 300 m less 6 m per node (S-9.7.1.1, TN-9.7.1.1) | about 28 m installed, 8 to 11 nodes: 234 to 252 m allowed | about 64 to 71 m installed, 17 to 22 nodes: 168 to 198 m allowed | Possible | L-117, P5-139, P5-410 |
| CAN termination | 120 ohm at each physical end only | gateway breakout in E1 (fixed) and T-S | gateway breakout in E1 and T-A (stage B first) or T-J (stage A first) | Possible with a stated change (fixed breakout; far terminator moves to the new last node at each stage) | P5-139, PA-52, J-43, P5-410 |
| District buses | 14 AWG twisted pair, one unbranched run each; coin test at twice the trip | 12 to 31 m | up to about 31 m | Possible on wire; rail UNVERIFIED | P5-406, L-119 |
| Feeders | 20 AWG or heavier (D-566, Q-191 answered 20:13 UTC: 20 AWG accepted where the check shows WARN, rating UNVERIFIED); under 1 m each | 3 to 7 per block (L-121) | same | Possible with a stated change (the cable's real rating from the maker's datasheet, D-566) | L-115, L-121, D-566 |
| DCC taps to nodes | 22 AWG twisted pair from the district bus far end, resistor or fuse at the tap end | up to about 20 m (T-E's tap from the PD-1 far end) | up to about 20 m | Possible with a stated change | D-412, L-120, P5-417 |
| RailSync | twisted pair under 0.5 m, inside the enclosure | CS A to booster 1 | CS A to boosters 1 and 2 | Possible with a stated change (series resistor) | L-25, PA-24 |
| 12 V zone runs | 14 AWG pair, shared by two worst-case nodes (plus one 5.2 W node), 2 A fast-blow at each node's tee (J-13), run protected by the supply's 5 A limit; OKI input 7 V minimum (P-30) | Z1 about 10 m, Z2 about 20 m, Z3 about 22 m, Z4 about 25 m (Z5 about 20 m with fans): about 1.1 to 1.5 V drop | 7 zones (8 to 9 with fans) | Possible with 14 AWG and two worst-case nodes per run; 18 AWG to three worst-case nodes over 20 m or more is not possible (no operating point) | P5-409, L-118 |
| USB to stations and hatches | one passive full-speed segment about 5 m (U-18) | 7.7 to 10.9 m | same | Not possible as one segment; Q-184 options | L-20, PA-16 |
| Station bus (if chosen) | RS-485 1200 m at 100 kbit/s, or a second CAN segment | about 11 m | about 11 m plus BOS stations (D-501) | Possible with a stated change (pinout that cannot mate with CAN) | PA-46, P5-134 |
| E-stop loop | hardwired, isolated contacts per board through station relays (PA-30) | about 30 m (ES1 to ES5) | about 56 m of cable, 112 m of conductor (L-93) | Possible with a stated change (route into the wellness room) | L-93, PA-30, PA-38 |
| HDMI to the KITT LINK TV | passive about 5 m; active cable or extender beyond | T1 3 to 5 m, T3 9 to 12 m from E1 | same | Depends on the screen position (D-543) | FS:629-632; U-40 |
| Into the wellness room | no route other than the hatch frames (L19) | ES5, both hatch devices, WR2 feeders and BD20 sense | same | Not designed: PAQ-8 (Q-184 deferred) | PA-38, P5-405 |
| Block light data (lights 2 to 4) | none at full size: CAN is listen-only from the Pi | 10 blocks | 20 blocks | Not possible as designed: PQ-408 | D-400 (2), P5-420 |

### Hardware added at full size, not covered by the physical audit or item J

| Part | Power input | Data ports | Status | Source |
|---|---|---|---|---|
| Third EX-CSB1 (booster 2) | As P-11: J201 5 A jack, 24 V maximum; one floating supply (P-13) | J110 RailSync in (opto, 3750 Vrms), J114 for flashing only | As P-11; MAX_CURRENT 2250 mA or less (PA-2) | P-11; TI:14 |
| CS output B in MAIN_AUTO (reverser) | Within P-10 | None | Firmware function; set at every boot by the KITT build (boots as PROG, TrackManager.cpp:114-120); version on the board UNVERIFIED (U-401) | CommandStation-EX 5.6.6 MotorDriver.cpp:578-583 |
| Separate auto-reverser board (fallback only) | Track input from a district output | None, or a status output | No part chosen: rating, sense current and response time UNVERIFIED (U-404) | FSL:77-78; P5-50 |
| M-PD2 and M-PD1 monitor nodes | 12 V to node bucks as P-30 | CAN as P-17, P-18, P-19, P-20; 6N137 tap as P-24; BD20 inputs as P-25; HSU readers as P-21 | Turnout-node parts; possible with item J's changes | J-15, J-16 |
| MEAN WELL GST60A12-P1J | IEC C14, 90 to 264 V AC | Output 12 V 5 A 60 W on P1J plug | Datasheet read in item J; derating at 120 V AC not read | J-10 |
| PROG changeover switch | Track power from CS B | None | No part chosen; DC rating above the 5 A output, break-before-make UNVERIFIED (U-417) | P5-413 |
| Hut fans | 12 V, 0.12 A each, three per hut | None | Owner decision recorded in the unmerged PR #122 README (2026-12-12) | PR #122 hardware/3d/block-hut/README.md:6, :22-26 |
| Block light fixture per block | Light 1 from the BD20 V_POS supply, 5 to 12 V; lights 2 to 5 from a PCA9685 on 5 V | I2C to the PCA9685 (address on the node UNVERIFIED) | Data path for lights 2 to 4 missing (PQ-408) | docs/block-lights.md:145-173, :261-275; nce-bd20.toml:51-64 |
| Active USB repeater and station hub H2 | Self-powered hub supply | USB 2.0 | Parts not chosen (Q-184) | PA-16 |

### Control enclosure and huts

The enclosure at full build-out contains the Pi and its 27 W supply, isolators #1 to #3, hub H1, the SH-C30G gateway with its fixed breakout and terminator, three CSB1 boards with three floating supplies, the master e-stop latching relay with a DC-rated contact in each CSB1 J201 lead (PA-1, Q-181 deferred), terminal blocks TB-1 to TB-5 for the district buses (PA-23; TB-1 to TB-3 in phase 1), the RailSync pairs under 0.5 m (L-25), the PROG changeover, the 12 V node supplies if PQ-406 (a) is chosen, the GFCI devices (D-451, Q-129) and a UPS for the Pi if chosen (FSL:353-354). Heat, ventilation and front access are open (FSL:393-394; FS:663-664). The gateway's fixed 1 m USB lead puts it within 1 m of isolator #2 (PA-44). No receptacle is confirmed at E1 (P5-415).

Huts sit trackside on the shelf at rail height (D-250; FS 4.1 shelf depth about 200 to 300 mm), reached from a stepladder on open floor (L11). Over the desk row that is not possible (P5-408).

### Build order

D-554 sets the kitchen and wellness room part first and 14 turnouts as the maximum. Within that, the order proposed is:

1. Gates before anything is ordered for the full layout: the D-525 report and the owner's answers on it (D-550); joe-braun-FLOW's site material and the base-building sprinkler drawing (D-546); the hazardous materials question on the coffer finish (D-546 (1), deferred to the D-525 report) answered before any hanger is drilled into a coffer or beam; the D-552 written calculation for hangers, bracing and station frames per FS 4.6, reviewed by a second engineer; the test oval's D-395 bench checks and first power-on under D-451; Q-190 (phase 1 turnout count); the P5-110 fix designed (booster trip latched, reported and restored; PQ-104 on Q-164), because every turnout is on a booster output (J-7); the boot-mode and mode-lock change of P5-401 in the KITT build; the RFID bench lot (D-547).
2. Phase 1 structure: hangers and shelves for the inner loop and wellness route, the L22 catch over the kitchen and lounge (D-532), station frames on the floor (FS 4.4), the two hatch frames with their cable route (PAQ-8).
3. Phase 1 enclosure and protection: enclosure, GFCI, master e-stop relay, the two CSB1 with supplies and MAX_CURRENT set, terminal blocks, ES1 to ES5 and station relays (D-509, D-518, PA-30).
4. Phase 1 track: inner loop with T-W and T-S laid fixed and dead (Q-190 advice), PD-1 gaps; PD-3 station segment with the D-506 cut-out; PD-2 with gaps G1 and G2 and both BD20. Unpowered meter checks per turnout (J-3, J-26). No turnout block is powered in this step.
5. Phase 1 nodes: turnout nodes, M-PD2 (and M-PD1 if Q-190 is 6) on CAN, BD20s, readers per the bench lot result; huts only once D-246 allows (temporary boxes as on the oval, D-456, until then).
6. Phase 1 commissioning: two people, e-stop access (SAFETY.md:61-62); the P5-110 fix proved on the bench before any turnout block on a booster is powered; boot modes read back after a VBUS-open reboot (U-419); coin test per block; the bus break test per district (U-421); the shared booster supply test (U-420); the reversal bench gate (P5-402) on the layout with PD-1 never reaching OVERLOAD; PD-2 presence proof; hatch interlock; the commissioning report for the full layout (D-534).
7. Stage A (PD-4, T-A, north passing siding) after PQ-405; booster 2 added here if stage A comes first.
8. Stage B (PD-5, W2 opening, T-J, south straight, south passing siding) after the W2 design (D-554 (2)).
9. Huts and the final shopping list with confidence levels after all phases (D-246).

### First-pass bill of quantities

Confidence: High, needed in this quantity whatever the open answers; Medium, needed, quantity depends on an open answer or site; Low, depends on a deferred option or the first-pass block plan. Prices only where already recorded; nothing is to be bought from this list (D-215, D-246).

| Item | Phase 1 | Full build-out | Basis | Confidence | Gate |
|---|---|---|---|---|---|
| EX-CSB1, command station | 1 | 1 | D-440; P5-406 | High (reuse of the oval's board: PQ-407) | report, PQ-407 |
| EX-CSB1, booster | 1 | 2 | P5-406, PQ-402 | Medium | PQ-402, P5-110 fix |
| CSB1 floating DC supply, 24 V maximum, rated above both outputs | 2 | 3 | PA-2, P5-19 | High per board | Q-012 rest, U-420 |
| RailSync series resistor, about 1.8 k 0.25 W | 1 | 2 | PA-24 | High | none |
| Master e-stop relay or contactor, latching, DC contact per CSB1 lead, manual reset | 1 (2 contacts) | 1 (3 contacts) | PA-1; Q-181 deferred | Medium | Q-181 |
| Auto-reverser board | 0 | 0 | PQ-401 (a) | Low (1 if PQ-401 (c)) | PQ-401, bench |
| PROG changeover switch | 1 | 1 | P5-413 | Medium | none |
| Turnout nodes (D-408 design with item J changes), about $237.64 CAD each: D-408's $922.34 plus $28.20 for four nodes (decisions.md:205), before item J's additions | 6 or 8 | 14 | D-387, D-408, D-554 | High count; board type deferred (Q-183) | Q-190, report |
| Monitor and reader nodes (M-PD2, M-PD1 if Q-190 is 6, reader nodes), about $94.66 CAD each (Mega design, system-review.md:2383) | 1 to 3 (8 turnouts) or 2 to 4 (6 turnouts) | 3 to 8 | P5-403, J-16 | Low | PQ-403, JQ-10, Q-190 |
| Peco SL-E88 and SL-E89 turnouts, plus spares | 6 or 8 | 14 | D-541 (4) | High; hands per design | Q-190 |
| Track, code 100 (J-39); brand not recorded (FSL:43-44) | about 130 ft | about 300 ft | FS:511-528, :576-578 | Medium | PENDING SITE |
| Insulated joiners, code 100 | about 45 | about 80, plus spares | J-39 (4 per turnout) plus district, block, G1, G2 and D-506 gaps | Low | block plan |
| NCE BD20 with 10 k pull-up and 0.47 uF | 10 | 20 | D-213, L-50 | Medium | PQ-115 on Q-163 |
| Block light fixtures, five LEDs each (three white, two red, one of them self-flashing) | 10 fixtures, 50 LEDs | 20 fixtures, 100 LEDs | docs/block-lights.md | Low (driver and data path open) | PQ-408 |
| PN532 V3 readers | 5 to 20 | 10 to 40 | D-446, D-409 | Low | D-547 bench lot, JQ-10 |
| 6N137 DCC tap set per node (1 k 1 W, 1N4148, 0.1 uF, pull-up) | 8 to 11 | 17 to 22 | D-412, PA-21 | High per node | none |
| 14 AWG twisted district bus | about 70 m of pair | about 110 m of pair | P5-406 | Medium | PENDING SITE |
| Feeders, 20 AWG or heavier | 30 to 70 | 60 to 140 | L-121; D-566 | Medium | datasheet rating (D-566) |
| Pigtails and terminal blocks at CSB1 outputs | 4 | 6 | PA-23 | High | none |
| Cat5e with RJ45 breakouts (2 per node) and patch leads | about 30 m | about 65 to 75 m | L-117, PA-21 | Medium | PENDING SITE |
| CAN terminators, 120 ohm | 2 | 2 | P5-139 | High | none |
| SH-C30G gateway | 1 (from the oval order) | 1 | D-400 | High | none |
| 12 V node supplies with C13 cords | 4 x GST60A12 (5 with hut fans and 8 turnouts) | 7 x GST60A12 (8 to 9 with hut fans) | J-10, P5-409 | Medium | Q-187, Q-132, PQ-406 |
| 2 A fast-blow fuse and holder per node | 8 to 11 | 17 to 22 | J-13 | High per node | none |
| 14 AWG 12 V zone runs | about 80 m of pair (about 100 m with Z5) | about 150 to 180 m of pair | P5-409 | Medium | PQ-406, PENDING SITE |
| GFCI devices | per Q-129 | per Q-129 | D-451 | High that at least one is needed | Q-129 |
| E-stop heads with loop contacts sized for the station relay scheme (PA-30); ES2 needs four contacts if wired to the boards directly | 6 (ES1 to ES5, master), plus ES-K if adopted | 8 or more | D-509, D-518, PA-30, P5-414 | High for phase 1 | none |
| E-stop loop cable | about 30 m | about 56 m | L-93 | Medium | PENDING SITE |
| Station relays, de-energised = stop | 6 | 6 | PA-30 | High | none |
| D-506 cut-out relay, contacts above the district short | 1 | 1 | PA-8, L-94 | High | none |
| Rev H boards (elevator, fridge, unloader, wall lift, hatch 1, hatch 2) | 6 of the 10 ordered | same | D-530, PA-34 | High (unloader inputs: PA-28) | PA-28 |
| Rev H 24 V supplies | 6 | 6 | P-37 | High count, rating open | motor choice |
| J5 adapters with serial numbers | 6 | 6 | D-545 | High | none |
| Hub H2 and active USB repeater | 1 each if PAQ-6 (a) | same | PA-16 | Low | Q-184 |
| Real-time clock per turnout node | 6 or 8 | 14 | D-555 | Medium; module UNVERIFIED | item J re-base |
| Huts | 8 to 11 | 17 to 22 | D-250 | Low; fit UNVERIFIED (P5-412) | D-246 |
| Control enclosure | 1 | 1 | FSL section 10 | High | D-543 |
| Hangers, strut, anchors, shelves (timber or MDF, D-523), L22 catch | phase 1 lengths | full lengths | FS 4, 4.6; D-531, D-532, D-552 | PENDING SITE | site, D-552, D-546 (1) |

### Site material from joe-braun-FLOW: what it must settle

The site sheet (review/full-size-layout-study/site-visit-sheet.pdf, items M1 to M15 and P1 to P14) and FS section 10 list the measurements. Mapped to step 4:

| Must settle | Site items | Step 4 items that are PENDING SITE until then |
|---|---|---|
| Heights: beam and enclosure soffits, coffer ceiling, rail at about 2.30 m, hatch 1 under the grid 8 beam (220 mm needed); north and south duct band height, width and position | M1, M2, M3 to M5, M6, M7, M14; FS item 19 | Rail height; hatch 1 fit (L-87, PA-35); hut height over the rail; reversing gap G1 under or beside the north duct band (M6); south straight against the south duct band (M7) |
| Structure: beam positions against wall W1 and W2, coffers lined or open, coffer finish (photograph only); north windows, heater cabinet and pier at grid 8 | M1, M2, M3, M8, P6, P11; FS items 15, 17 | Hanger points, hence hut, node and feeder positions; D-552 calculation inputs; hatch 1 near the north windows (M8, P6) |
| Sprinkler heads in every bay and under both duct bands, base-building drawing | M15, P4, P5; D-546 | Track, hanger and hut positions (L14); duct band crossings; G1 under the north band; CAN, bus and 12 V raceway route |
| Walls: demising wall and corridor wall construction, door DE01 | M9, M10, P7, P8 | Station frames, ES1, ES2, ES4 mounting; E2 enclosure option |
| Floor: walkerduct covers and trenches in the station area | P12; FS item 11 | Station frame anchors |
| Routes and lengths: overall dimensions, a continuous video of the planned track; west wall doors and duct dampers at grid 1 | M11, M12, P14, P1 to P3, P10 | Every length in the bus table, the BoQ track, cable and Cat5e lengths; stage A routes at the west wall (P10) |
| Exit signs, emergency lights, pendants, existing conduit | M13, P9, P13 | Raceway route; L9 checks at T-J and the arrival leg |

What the site material cannot settle:

1. The receptacles. The shell is before construction (FS:76) and the new receptacles are on E3.0 only (FS:145-152); the site sheet has no outlet or circuit item. The N17 breaker, whether any K receptacle is GFCI, and any receptacle at E1 come from the panel schedule and the electrician (U-34, U-410). See P5-419.
2. Cable routes into the wellness room. A design item (PAQ-8), not a measurement.
3. The hazardous materials question on the sprayed coffer finish. The site sheet asks for photographs only and says not to touch, scrape or drill any sprayed ceiling finish (items M3 and P11); the survey question waits for the D-525 report (D-546 (1)). No hanger is drilled into a coffer or beam before it is answered (Build order step 1).

### Findings

Severity as in the audit: SAFETY (can hurt a person, damage equipment or let a train or turnout move unasked), MAJOR (cannot be made, or a decision cannot be met, without a change), MINOR (record or detail).

**P5-401 (SAFETY) The reversing section needs a CSB1 output of its own, its modes must be set at every boot and locked, and RailSync must never come from it.**
What. CommandStation-EX 5.6.6 inverts a whole output in MAIN_AUTO or BOOST_AUTO when that output sees an over-current or fault in the ON state. Any other track sharing that output would invert with it, and a booster fed from it would invert every booster district at once, shorting every gap between booster and command-station districts. The firmware sets track A to MAIN and track B to PROG at every boot (TrackManager.cpp:114-120), and PAQ-1 (a), Ron's advice on Q-181, reboots the command station at every stop (system-review.md:1804). After each reboot PD-2 would come up as PROG until something sets it, and plain MAIN would short at every gap crossing. The Throttle allows `<= X ...>` mode changes after confirmation (P5-145), and the firmware accepts AUTO, MAIN_AUTO and INV on any track (TrackManager.cpp:407-434): a `<= A AUTO>` or `<= A MAIN_AUTO>` would make the RailSync output auto-invert.
Evidence. CommandStation-EX 5.6.6 MotorDriver.h:39-52 (TRACK_MODIFIER_AUTO, TRACK_MODE_MAIN_AUTO, BOOST_AUTO only on ESP32), :287-303 (invertOutput sets the GPIO output-inversion bit); MotorDriver.cpp:578-583 (invert on ON to ALERT when AUTO is set); TrackManager.cpp:114-120 (boot modes), :390-395 (`<=>` lists the modes), :407-434 (`<= id MAIN_AUTO>`, `<= id BOOST_AUTO>`, `<= id AUTO>`, `<= id INV>`); EXRAILMacros.h:531 (AUTOSTART), :719 (SET_TRACK); system-review.md:838 (P5-145), :1804 (PAQ-1 (a)); D-554; FSL:77-78; TI:57 (BOOST_AUTO named on the booster page).
Recommendation. PD-2 alone on command-station output B in MAIN_AUTO; RailSync from output A in MAIN, never AUTO or INV. Set the modes in the KITT build at boot (EX-RAIL AUTOSTART: SET_TRACK(A, MAIN) and SET_TRACK(B, MAIN_AUTO)) before any power-on command, and read them back with `<=>` before PD-2 is powered. The Throttle and every KITT service refuse `<= A ...>` and `<= B ...>` mode changes in service (P5-145); B goes to PROG only in the logged changeover procedure of P5-413 with the layout stopped, and returns to MAIN_AUTO, read back, before PD-2 is powered; `<= A AUTO>`, `<= A MAIN_AUTO>` and `<= A INV>` are never allowed. Confirm the shipped firmware has the mode before the design is fixed (U-401, U-8); bench check the modes after a VBUS-open reboot (U-419). PQ-401.
D-527 status. Possible with a stated change (dedicated output; boot modes and mode lock in the KITT build; firmware version confirmed).

**P5-402 (SAFETY) The reversal races the neighbouring district's trip, and a lost race latches PD-1 off with no restore path on a booster.**
What. When a train bridges G1 or G2 in the wrong polarity, PD-1 and PD-2 both see the short. The DRV8874 in each chops at 6 A minimum within about 3 us and retries every 2 ms. Firmware samples one track per loop pass. PD-1 (non-AUTO) in ALERT goes to OVERLOAD after 5 ms of fault plus over-current, or 100 ms of over-current alone; PD-2 inverts only when it is sampled. If the inversion is later than 5 ms, PD-1 trips. Under D-441 the trip latches; on booster 1 nothing can restore it yet (P5-110). Trains in PD-1 stop (safe direction), but each wrong-polarity crossing would need a person's restore, and the stock firmware's automatic retry, which D-441 forbids, would re-power PD-1 after 40 ms. PD-1 shares booster 1's jack and supply with PD-3, so the chopped short current on PD-1 also loads the supply under PD-3 (U-420). The loop period of the CSB1 firmware is not known, and a booster adds a RailSync-to-output delay (P5-51).
Evidence. MotorDriver.cpp:593-631, :651-665; MotorDriver.h:372-384 (40 ms, 20 ms, 5 ms, 100 ms constants); TrackManager.cpp:506-518; J-7 (DRV8874 IOCP 6 A min, tOCP 3 us, tRETRY 2 ms); D-441; P5-110; P5-51; PA-1, PA-2; P-13.
Recommendation. Bench gate before any train enters the wellness route: a loco and the longest lit train cross each gap in the wrong polarity 20 times each way, PD-1 on the booster output as built and on booster 1's chosen supply with PD-3 connected, and PD-1 never reaches OVERLOAD and PD-3 does not drop; log the TRACK ALERT and INVERT lines. The KITT firmware build of PAQ-1 (a) removes only the OVERLOAD to ALERT retry, not the ON to ALERT inversion; check that in the build. If the gate fails, the separate reverser board of PQ-401 (c) is tested the same way.
D-527 status. UNVERIFIED (bench).

**P5-403 (SAFETY) PD-2 has no source of district-live proof, so its blocks can read clear while a train stands in a hatch opening.**
What. D-395 counts a district live only on fresh DCC-presence proof, and D-412 places that proof at each turnout node's tap, at the far end of the district bus. PD-2 contains no turnout. When PD-2 is dead, BD20s WR1 and WR2 read clear (a current detector sees no current), the Pi can show the hatches' blocks clear, and a hatch close or a route into PD-2 could be allowed with a stalled train inside. A CSB1-side detector has no 5 V supply and no designed read path. A tap proves only the part of the bus upstream of it: the draft's PD-2 bus had two far ends (a branch up the lounge leg to WR1, and the main run to the WR2 south end), and WR1 and WR2 are separate blocks with double gaps at hatch 1 (D-214), so a break in the WR1 branch would leave WR1 dead and reading clear while a tap at the WR2 end still proved PD-2 live. The same applies to any branched district bus, PD-1 included. The heads at T-L and T-E lead into PD-2; under P5-126 they can show proceed into a dead PD-2, because their nodes tap PD-1. That is the open PQ-120 on Q-166 (not re-asked); whatever is chosen there must use M-PD2's proof.
Evidence. D-395; D-412 (decisions.md:209: "tapped upstream of every BD20 sense loop at the far end of the bus"); D-214; P5-32; PA-26, L-33; TI:91; FS:566-575 (both hatches inside the section); D-502; system-review.md:764 (P5-126); questions.md:46 (Q-166 PQ-120 open); D-400 (2).
Recommendation. Run every district bus as one unbranched run with all its taps at the single far end. For PD-2: one run up the lounge leg past the WR1 feeders and back, then east along the north straight outside the room, ending at the WR2 south end, where M-PD2's 6N137 tap sits; M-PD2 also reads BD20 WR2. If a branched PD-2 bus is chosen instead, fit a second 6N137 tap at the WR1 branch end and count PD-2 live only when both taps are fresh. Until PD-2 is proven live, WR1 and WR2 count occupied and neither hatch may close. Bench test each district by breaking its bus between sections and confirming every block beyond the break reads occupied (U-421). PQ-403.
D-527 status. Possible with a stated change (one more node; tap pair and supply as other nodes; bus route).

**P5-404 (MAJOR) The section length against the longest train is unchecked, and stop points must keep cars out of the hatch openings.**
What. About 34 ft (10.4 m) between gaps. No train length is recorded. A train longer than the section bridges both gaps; the AUTO output inverts, the other gap shorts, and PD-2 goes to OVERLOAD. A lit car with pickups on both trucks bridging a gap in the wrong polarity is a short through its lighting circuit. A train that must wait for a hatch or for T-E stops inside PD-2 and must stop with no car in either opening.
Evidence. FS:568-571; FSL:111-113; main kitt/layouts/oval-4x8/README.md:36-37; MotorDriver.cpp:593-631.
Recommendation. Record the length of every train that may use the wellness route, including the beer trains with momentum and the longest freight with 645 and 688; rule that only trains shorter than the section less stopping distance are routed there; place the WR1 and WR2 stop points clear of both openings at the design stage.
D-527 status. UNVERIFIED.

**P5-405 (MAJOR) The cables that must enter the wellness room include the PD-2 feeders and the WR2 block sense lead, which PA-38 does not list.**
What. WR2 lies almost entirely inside the wellness room. Its feeders, and the BD20 sense lead if the BD20 sits outside, need a route into the room, as do ES5 and both hatch devices (PA-38). Feeding WR2 only from its south end outside the room depends on rail resistance over about 6 m, which is not known.
Evidence. PA-38; FS:566-575; FSL:79-82 (feeders to every piece of rail); main hardware/parts/track-section.toml:4.
Recommendation. Run the PD-2 bus outside the room as one unbranched run (P5-403): up the lounge leg past the WR1 feeders and back, along the north straight to the east corner, ending at the WR2 south end; feed WR2 from its south end, plus feeders inside the room through the route PAQ-8 settles, taken from the bus upstream of M-PD2's tap; add these conductors to the PAQ-8 list for the report.
D-527 status. Possible with a stated change (route per PAQ-8, open on Q-184).

**P5-406 (MAJOR) District and booster plan, first pass: five districts on three CSB1, each output at 2.25 A or less, with every turnout on a booster output.**
What. Phase 1: command station (A RailSync feed, B PD-2 MAIN_AUTO) and booster 1 (A PD-1, B PD-3). Full build-out adds booster 2 (A PD-4, B PD-5). The coin-test margin on 14 AWG is met for every district (0.20 to 0.51 ohm of wire against 2.67 ohm allowed at 12 V and 4.5 A; L-119's 41 m single run, 0.68 ohm, also passes). PD-3 contains all four station turnouts, so its nodes give its presence proof. PD-3 has its own output, but PD-1 and PD-3 share booster 1's jack and supply; whether a PD-3 short (6 to 10 A chopped pulses until the firmware trips) leaves PD-1 running depends on the supply's overload behaviour (UNVERIFIED, U-420). Every turnout is on a booster output, so under J-7 no turnout block may be powered until P5-110 is fixed; the JQ-8 advice on Q-188 cannot be followed for more than one district with one command station (check 7 above).
Evidence. P-10, P-11, P-13; PA-2, L-22, L-119; PR #122 docs/full-layout-block-control.md:324 (14 AWG); FSL:57-96; FS:640; TI:13-15, :43; D-440; D-554; system-review.md:2068-2072 (J-7), :669 (P5-110); questions.md:24 (Q-188 JQ-8); computations in the Power districts table.
Recommendation. Use this plan for the report and the Cirkitt district model (FSL:84-94); make the P5-110 fix a gate before any turnout block is powered (Build order steps 1 and 6); bench the shared booster supply (U-420); measure loco draw before the trip values are fixed; add a booster for D-501 growth. PQ-402.
D-527 status. Possible with a stated change (MAX_CURRENT; pigtails; RailSync resistor; latch per P5-110; supply test).

**P5-407 (SAFETY) A booster above 5 A would halve the BD20's turns and miss resistor-wheelset cars.**
What. The BD20 allows up to 4 turns on a 5 A booster and 2 turns above 5 A. At 2 turns a single 3.3 kohm axle at 12 V fails (0.91:1), so a car standing alone reads clear.
Evidence. TI:27, :221; P5-7; main hardware/parts/nce-bd20.toml:12-13 (turn limits: 5 A booster 1 to 4 turns, 10 A booster 1 to 2 turns); FSL:65-69 (option b, one larger booster).
Recommendation. Keep every district on a 5 A or smaller output with 4 turns, so option (c) of PQ-402 is not advised.
D-527 status. Possible with 5 A outputs; not possible with 4 turns above 5 A.

**P5-408 (SAFETY) The north passing siding's turnouts, and the fixings along the north straight, are over the south desk row, against L11.**
What. T-PN1 (about X 15) and T-PN2 (about X 32.6) at Y about 15.4 to 16 sit over the south desk rows of pods 2 and 3 (X 12.7 to 25.1 and 29.3 to 41.7, Y 0 to 18.5). L11 (D-522) requires every turnout and fixing to be reached from a stepladder on open floor, not over a desk. D-531 allows track over desks on the straight with the L22 catch; it does not amend L11. Their nodes, huts, servos and point contacts need maintenance there. T-A (X 45.5) is between pods 3 and 4, on open floor. Moving the west turnout off the desks does not fit: the U-turn occupies X 8.3 to 12.4 and the straight starts at about X 12.4, 0.3 ft from pod 2 (PQ-405 (a)).
Evidence. FS:206 (L11), :196 (L1), :887 (desk zones); Figure 8 turnout positions and U-turn polyline (fig8-combined.svg:77); D-522, D-528, D-531.
Recommendation. PQ-405. Whatever the answer, fit the hangers and catch over the desks with the desks cleared and record that as an installation rule.
D-527 status. Possible with a stated change (delete the siding, or amend L11; moving it needs the U-turn moved, UNVERIFIED).

**P5-409 (MAJOR) 12 V node power at full size: the nodes are constant-power loads, so two worst-case nodes per shared zone run is the limit.**
What. On item J's per-node budget (drawn through bucks at an assumed 85 % efficiency), node totals are about 99 to 133 W worst in phase 1 and 221 to 247 W at full build-out. Treated as constant-power loads lumped at the end of a shared 14 AWG zone run, three worst-case nodes (44.1 W) at 15 to 25 m see 11.0 to 10.2 V and the supply delivers 48.1 to 51.8 W, at or above the 48 W (80 %) rule; two worst-case nodes plus one 5.2 W node (34.6 W) deliver 37.0 to 39.0 W. 18 AWG over 20 m or more to three worst-case nodes is not possible: the load has no operating point (the input collapses). 14 AWG drops about 1.0 V at 15 m to 1.8 V at 25 m with three nodes, and about 1.1 to 1.5 V with two plus one. Phase 1 needs 4 GST60A12 (two or three nodes per zone), or 5 if the hut fans are fitted; full build-out needs 7, or 8 to 9 with fans. The hut fans are recorded as an owner decision (PR #122 README:22-26), about 4.3 W per hut. Supply grouping makes 0 V groups, and frog feeds or BD20 leads between boxes on different supplies join them (JQ-1 (b) cons).
Evidence. system-review.md:2009, :2024 (J budget, 85 % buck efficiency assumed); J-10, J-13; L-118; PA-22, PA-40; PR #122 hardware/3d/block-hut/README.md:6, :22-26; OKI input range (P-30); calculation review-work/fin4/v12.py (14 AWG 8.28 milliohm per metre per conductor, PR #122 docs/full-layout-block-control.md:324; 18 AWG about 21 milliohm per metre, handbook value).
Recommendation. Shared 14 AWG zone runs, each with two worst-case nodes and at most one 5.2 W node, protected by the supply's own limit, with a 2 A fast-blow fuse at each node's tee (J-13); or a radial pair per node; zones drawn so cross-box feeds stay within one supply; bench-measure the node worst case before the supply count is fixed (J-10). PQ-406 for where the supplies sit.
D-527 status. Possible with a stated change (14 AWG; two worst-case nodes per run; supply count as above).

**P5-410 (MINOR) CAN at full size fits one segment; the chain must only ever extend at its far end.**
What. About 28 m installed in phase 1 and about 64 to 71 m at full build-out, against 168 m or more for up to 22 nodes. The chain is one line with its E1 end fixed. Phase 1: gateway in E1, T-W, T-L, M-PD2, T-E, T-LD1, T-LD2, T-UN1, T-UN2, T-S (120 ohm end; M-PD1 after T-S if Q-190 is 6). If stage B comes next, it extends from T-S: T-J, T-PS2, T-PS1, and stage A follows: T-PN1 (round the U-turn), T-PN2, T-A (end), about 36 m added. If stage A comes next, a Cat5e run of about 6 m goes from T-S back along the inner west leg past T-W to T-A, then T-PN2, T-PN1; stage B follows round the U-turn: T-PS1, T-PS2, T-J (end), about 43 m added. Either way the far terminator moves to the new last node at each stage and the E1 end never moves. T-LD2 and T-UN1 are drawn about 0.4 ft apart, so their link must still be at least 0.3 m.
Evidence. L-117; P5-139; P-62 (0.3 m minimum between nodes); PA-52; Figure 8 coordinates (T-S at X 54, Y 31.8; T-J at X 48.6, Y 33; T-W at X 55.6, Y 16; T-A at X 45.5, Y 16).
Recommendation. Fix the breakout and terminator at E1 permanently; end the phase 1 chain at T-S with a jack for the extension; 60 ohm check after each stage.
D-527 status. Possible.

**P5-411 (MAJOR) Reader count and reader nodes depend on deferred answers; the 1 m HSU reach decides which readers need a node.**
What. 5 to 20 readers in phase 1 and 10 to 40 at full build-out. Readers more than about 1 m from a node need a reader node (J-16). In phase 1 the station, south leg and T-L stub readers can plausibly sit within reach of turnout nodes; WR2 needs M-PD2.
Evidence. J-15, J-16; JQ-10; D-446; D-547; FSL:134-137; system-review.md:2580.
Recommendation. Plan phase 1 with the minimum of 5 plus M-PD2's inputs; decide the full count in the report (PQ-112, JQ-10).
D-527 status. Possible with a stated change (reader nodes); reach UNVERIFIED.

**P5-412 (MAJOR) The PR #122 hut is not sized for the D-408 node, and the BD20's size is unknown.**
What. The hut interior is 166 x 88.3 mm, laid out for a Mega, a PCA9685 bay and an RS-485 module. The D-408 node with item J's changes has far more parts (three bucks, three relays, two drivers, isolated CAN, fuses, RJ45 breakouts). D-456 puts each BD20 in the box nearest its feeder. Three fans per hut add 12 V load. D-246 defers the purchase, so this does not delay phase 1 if temporary boxes are used.
Evidence. PR #122 hardware/3d/block-hut/README.md:17, :26, :46, :80-90; item J pin map and G7; D-250, D-246, D-456.
Recommendation. Size the hut from the node drawing once Q-183 and Q-187 are answered; record hut count and confidence in the D-246 list.
D-527 status. UNVERIFIED.

**P5-413 (MINOR) The programming track at full size has no output of its own.**
What. CS A is the RailSync feed and CS B is PD-2. FSL:83 keeps PROG on CS output B near the enclosure. Switching B to PROG would put the programming signal on the wellness route unless the output is changed over to a separate track.
Evidence. FSL:83; TI:47 (one PROG at a time; changing a mode turns its power off); D-440.
Recommendation. A break-before-make changeover at the enclosure moving CS B from TB-2 (PD-2) to a short programming track, used only with the layout stopped and logged, with B returned to MAIN_AUTO and read back before PD-2 is powered (P5-401); or program on main; or a further output. The Throttle must not change output modes in service (P5-145, P5-401).
D-527 status. Possible with a stated change (switch part UNVERIFIED).

**P5-414 (MAJOR) E-stop reach in phase 1 along the kitchen legs is not shown, and the master needs a contact per CSB1.**
What. ES1 to ES5 cluster at the stations and the wellness room (FS:701-704); the master is at the enclosure. The south leg and the inner west leg run along the kitchen. L5 asks for a stop within reach from any point; no reach distance is defined. The master must open each CSB1's J201 lead (PA-1) and the station relays (PA-30): two CSB1 in phase 1, three at full build-out.
Evidence. FS:200 (L5), :701-705; D-509, D-518; PA-1, PA-30; L-93.
Recommendation. Add ES-K on the corridor wall at the kitchen or lockers, about 1.2 m AFF, if the reach rule needs it; define the reach distance in the e-stop design; size the master relay for three DC contacts.
D-527 status. Possible with a stated change; reach UNVERIFIED.

**P5-415 (MAJOR) No receptacle is confirmed at the enclosure, and the GFCI leakage at full size may exceed one device.**
What. D-542 keeps receptacle changes out of the fit-out; FS section 8 advised a K receptacle at the enclosure. At full build-out the enclosure may feed the Pi supply, three CSB1 supplies, 7 to 9 GST supplies, the hub supply and the TV. Each GST40A leaks up to 0.75 mA at 240 V, about half at 120 V by scaling (UNVERIFIED); seven to nine supplies alone reach about 2.6 to 3.4 mA against a Class A trip of about 4 to 6 mA (UL 943, quoted from memory, UNVERIFIED; U-411).
Evidence. D-542; FS:744 (section 8 item 1); PA-41; P5-21; J-10; Q-129; system-review.md:2592.
Recommendation. Confirm a receptacle at E1 or an extension route until surface conduit is allowed; build the 120 V leakage register before the GFCI count is fixed (Q-129 (c) if above about 2 mA per device).
D-527 status. UNVERIFIED (receptacle); possible with a stated change (GFCI split).

**P5-416 (MINOR) Station siding geometry is schematic.**
What. Figure 8 draws T-LD2 and T-UN1 about 0.4 ft apart and the sidings about 4 to 5 ft long. Peco SL-E88 and SL-E89 are about 258 mm long (J-39). The D-506 cut-out section, the BD20 for LDS upstream of the relay, and the reader at the stop spot all sit in about 5 ft. The PD-1 to PD-3 district gap must fit between T-E and T-LD1, about 1.0 ft apart on the schematic (fig8-combined.svg:88, :91), clear of both turnouts' fouling points.
Evidence. Figure 8; FS Appendix A; J-39; D-506; FS:708-715.
Recommendation. Draw the station segment to scale with the real turnouts and the #172 and #173 station footprints before the node and hut positions are fixed.
D-527 status. UNVERIFIED.

**P5-417 (MINOR) DCC taps at full size: one pair per node from each district's far end.**
What. D-412 places each node's tap at the far end of its own district bus, upstream of every BD20 loop. At full build-out that is 17 to 22 tap pairs up to about 20 m long, unfused at the bus unless a resistor or fuse is fitted at the tap end. With one unbranched run per district (P5-403), all of a district's taps leave from the same point.
Evidence. D-412; L-49, L-120; review/dcc-feed-to-nodes-2026-12-21.md.
Recommendation. Draw the far end and its tap pairs per district on the wiring model; resistor or fuse at the tap end; route taps with the bus, apart from the 12 V and CAN bundle (PR #122 docs/full-layout-block-control.md:339-340).
D-527 status. Possible with a stated change.

**P5-418 (MINOR) Main-branch documents describe the full layout out of date.**
What. FSL:7-8 and :45-47 still design for about 100 ft with room for 170 ft (D-224), which D-523 amended and D-554 bounded; FSL section 1 has no district plan; docs/inventory.md:148-179 proposes a hut map with RS-485 pins and a servo PCA9685 for huts H1 to H6 (bus open, Q-044; rows marked proposal at :154, :163-164), which D-408 and D-412 have overtaken for the turnout nodes; PR #122 decides RS-485 and PCA9685 for the huts while Q-044 is deferred; docs/block-lights.md:261-275 plans a full-size hut light board for a hut Mega that talks to the Pi.
Evidence. main docs/full-size-layout.md:7-8, :45-47; docs/inventory.md:148-179; docs/block-lights.md:261-275; PR #122 docs/full-layout-block-control.md:31-37; D-523, D-554, D-408, Q-044.
Recommendation. Update by owner-approved PRs after the report (PA-60 covers the wiring model).
D-527 status. Not applicable (records).

**P5-419 (MAJOR) The site visit cannot settle the outlets, and the site sheet does not ask for cable routes.**
What. The suite is a shell before construction; the new receptacles exist only on E3.0. The site sheet has no outlet, circuit or raceway item. Step 4's supply locations, GFCI points and enclosure receptacle stay open after the visit unless taken from the drawings and the electrician.
Evidence. FS:76, :145-152; review/full-size-layout-study/site-visit-sheet.pdf (M1 to M15, P1 to P14); D-542; U-34.
Recommendation. Take the N17 breaker and receptacle data from E3.0 and E1.4 and the electrician; add a raceway route along the track to the design brief (FS:761-762).
D-527 status. PENDING SITE and drawings.

**P5-420 (MAJOR) Block occupancy lights 2 to 4 have no data path at full size.**
What. The owner approved five status lights per block (2026-12-12). Lights 2, 3 and 4 show the Pi's sensor reading, the Pi's logic and a lost Pi, and are driven from Pi data. On the oval that data reaches hut 0's Mega over USB. At full size the turnout and reader nodes are on CAN, and the gateway only listens: the Pi cannot send them anything (D-400 (2); J-6 action, no transmit socket in any Pi service). Light 1 (BD20) and light 5 (node lost) work locally. Hut 0's PCA9685 at 0x46 stays with the oval and cannot reach the full layout.
Evidence. main docs/block-lights.md:1-45, :84-98, :111-118, :145-173, :261-275; docs/inventory.md:174-178; PR #133 (7074bc9); D-400; system-review.md:2066 (J-6 action); nce-bd20.toml:51-64.
Recommendation. PQ-408. Until it is answered, plan light 1 at every block from the reading node's 12 V and a PCA9685 position per node (address UNVERIFIED, U-423).
D-527 status. Light 1 possible; light 5 possible in principle (U-423); lights 2 to 4 not possible as designed.

### Owner questions

Not re-asked here because they are open or deferred on cards: phase 1 turnout count (Q-190, held open pending the owner's confirmation), node supply rule (Q-187 JQ-1, Q-132), district renaming and turnout block district (Q-188 JQ-8; Q-164 PQ-123), booster restore, RailSync source, district-live rule and dead-district reaction (Q-164 PQ-104, PQ-111, PQ-116, PQ-117), occupancy to EX-RAIL (Q-163 PQ-115), signal heads leading into another district (Q-166 PQ-120), CAN pinout and link spec (Q-189 JQ-14, JQ-15), the track power stop latch (Q-181), RailSync source, readers and Mega or Nano (Q-183, D-539), full-size machine links, enclosure and wellness cabling (Q-184), KITT LINK screen and enclosure positions (Q-170, D-543), full-layout readers (Q-167 PQ-112, D-547), GFCI grouping (Q-129), hut link bus (Q-044). Decided since the draft: feeder gauge (Q-191, D-566: 20 AWG accepted where the check shows WARN). Each question below offers 'Wait for stakeholder report' (D-526), recorded as deferred to the D-525 report (D-533).

#### PQ-401 (SAFETY) How the wellness reversing section reverses polarity (D-554; P5-401, P5-402)

Question. Which device reverses PD-2's polarity: a command-station output in MAIN_AUTO, a booster output in BOOST_AUTO, or a separate auto-reverser board?

Why. D-554 made the wellness route a reversing section with an auto-reverser and asked whether a DCC-EX output can do it. It can, but the whole output inverts and the inversion must beat the neighbour's trip.

Options:
- (a) Command-station output B in MAIN_AUTO, feeding PD-2 only. How: the KITT build sets B to MAIN_AUTO and A to MAIN at every boot (EX-RAIL AUTOSTART, SET_TRACK) and reads them back before PD-2 is powered; CS A stays the RailSync feed; on a wrong-polarity crossing B inverts itself. Pros: no extra part; trips are seen by the command station and EX-RAIL (D-440); the D-441 latch is in the same firmware. Cons: uses the CS output PROG would use (P5-413); the race against PD-1 is not measured (P5-402); the shipped firmware must include the mode; the firmware boots B as PROG, so the boot setting and a mode lock in the Throttle and services are required (P5-401, U-419); PD-1 next door, with T-L and T-E, is a booster district, so the P5-110 fix is a gate before its turnout blocks are powered (J-7). Effect: PROG by changeover; one bench gate; a KITT build change.
- (b) A booster output in BOOST_AUTO. How: booster 1 or 2 output set to BOOST_AUTO. Pros: keeps CS B free. Cons: booster trips cannot be latched, reported or restored (P5-110); BOOST_AUTO is listed for ESP32 only (MotorDriver.h:43-47) and depends on the GPIO inversion of a RailSync-routed signal (UNVERIFIED). Effect: PD-2 trips invisible to EX-RAIL.
- (c) A separate auto-reverser board on a plain district output. How: a commercial reverser between a booster output and the PD-2 bus. Pros: independent of firmware. Cons: no part chosen; it must act before the CSB1's 5 ms window and its hardware retry; another box in the track domain whose trip EX-RAIL does not see unless wired. Effect: one more part and a status input.
- (d) Wait for stakeholder report.

Ron's advice: (a), gated by the P5-402 bench test and the boot-mode check (U-419); (c) as the fallback if the gate fails.

D-527 status: (a) possible with a stated change, timing UNVERIFIED; (b) UNVERIFIED; (c) UNVERIFIED, no part chosen.

#### PQ-402 (MAJOR) The booster scheme at full size (FSL section 1 decision 1; handoff/ron.md entry 00:03 UTC 2026-12-21; P5-406, P5-407)

Question. Where does the full layout's extra track current come from: more CSB1 boards as boosters, 8874 shields on CSB1 boards, or a larger commercial booster with circuit breakers?

Why. The owner asked on 2026-12-21 whether the full layout needs a second or third CSB1 as a booster and how that works with turnout control (handoff/ron.md, entry 00:03 UTC 2026-12-21, 17:03 Vancouver 2026-12-20, UTC-7). The research found that a CSB1 can run as a booster with the standard firmware and a booster configuration, and that the 8874 is not a booster (TI:13-15). On turnout control: each turnout node takes its DCC from its own district's bus (D-412) and each turnout lies wholly inside one district (TI:89), so a booster adds no new turnout control path; the constraint is that a booster trip is not yet latched, reported or restored, and under J-7 no turnout block may be powered on a booster district until that is fixed (P5-110). The full-layout choice was never put on a card.

Options:
- (a) CSB1 boosters, one per two districts. How: phase 1 one booster, full build-out two; each takes RailSync from CS A through a series resistor and runs BOOSTER_INPUT 32 with a KITT script; MAX_CURRENT 2250 mA or less per output. Pros: same board as the oval, so a booster can be re-flashed as the command station (TI:69); 4-turn BD20 sensitivity kept; one supply each. Cons: about 4.5 A per board (PA-2), with two districts sharing one jack and supply (U-420); booster restore not designed (P5-110, Q-164); every turnout ends up on a booster output, so no turnout block may be powered before the P5-110 fix (J-7), and JQ-8's advice (turnout blocks on the main district, Q-188) can be followed for at most one district with one command station (PAQ-2 (b), Q-183 deferred); RailSync checks (PA-24, PA-27). Effect: 3 CSB1 at full build-out; one master relay contact per board.
- (b) 8874 shields on booster CSB1 boards. How: each booster gains tracks C and D on the shield. Pros: four districts per board; tracks C and D share the shield's own J201 supply (P-12). Cons: the shield covers the CSB1's J110 (RailSync), J111 and J201 (barrel jack) positions, so stacking headers, a power and RailSync access check and a clearance check are needed (P-12, PAQ-2); the shield's jack rating limits C plus D the way PA-2 limits A plus B (UNVERIFIED); BOOST on tracks C and D is UNVERIFIED; current-sense factor disagrees between sources (PA-58); one more supply per shield; the turnout-block point of (a) applies. Effect: fewer boards, more supplies.
- (c) A commercial booster above 5 A with an electronic circuit breaker per district. How: FSL:65-69 option (b). Pros: one booster, per-district breakers. Cons: the BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407); RailSync input and breaker latch behaviour against D-441 UNVERIFIED; no part chosen. Effect: detection rules change.
- (d) Wait for stakeholder report.

Ron's advice: (a), with the P5-110 fix as a gate before any turnout block is powered.

D-527 status: (a) possible with a stated change (PA-2, PA-24, P5-110, U-420); (b) UNVERIFIED (J110, J111 and J201 access and clearance, jack rating, BOOST on C and D); (c) not possible with 4-turn BD20 sensitivity.

#### PQ-403 (SAFETY) How PD-2 proves it is live (D-395, D-412; P5-403)

Question. What proves the wellness district is live, given that it has no turnout node: a monitor node on CAN, a detector at the command station, or both?

Why. Without proof, a dead PD-2 lets its BD20s read clear with a train standing in a hatch opening.

Options:
- (a) M-PD2 monitor node on one unbranched PD-2 bus. How: a node of the turnout-node design on the CAN chain, with a 6N137 tap at the single far end of the PD-2 bus (the WR2 south end; the WR1 feeders upstream on the same run) and the WR2 BD20 input; reports PD-2 live on CAN like a turnout node. Pros: same design, firmware base and spares; meets D-412's far-end rule; a break anywhere upstream removes the proof. Cons: one more node, supply and hut; the bus doubles back on the lounge leg (about 24 m in all). Effect: one more CAN node and 5.2 W.
- (b) Command-station-side detector for PD-2. How: 6N137 inside the enclosure with its own floating 5 V and an edge-counting input on a free CSB1 GPIO (PA-26). Pros: no field node. Cons: no 5 V source on the CSB1 (L-33); not at the bus far end, so a break beyond the tap is not seen; conflicts with the 8874 if fitted (PA-25). Effect: CSB1 header use.
- (c) Both. How: M-PD2 as (a) plus a CSB1-side detector on CS B as (b). Pros: two independent proofs, one at each end of the bus. Cons: the supply and pin limits of (b) apply. Effect: one more 5 V supply and a CSB1 pin.
- (d) Wait for stakeholder report.

Ron's advice: (a).

D-527 status: (a) possible with a stated change; (b) possible only with a separate 5 V supply and a free GPIO (PA-26); (c) as (a) and (b).

#### PQ-404 (SAFETY) Whether the master e-stop also drops the 12 V node supplies (item J G13; D-509)

Question. When the master e-stop is pressed, do the turnout and monitor node supplies go off as well as track and station power?

Why. D-509 drops track and station power; it does not say whether nodes, and so servos, lose power (system-review.md:2611).

Options:
- (a) Nodes stay powered. How: the master opens the CSB1 leads and the station relays only. Pros: nodes keep reporting on CAN; dead districts already force signals red and drop lined confirmation (D-412); servo motion stays under the keep-alive and, with JQ-2 (a), only during commanded moves. Cons: a node fault can still move a servo during an e-stop. Effect: none on node design.
- (b) Nodes off too. How: master contacts also open the 12 V supplies (mains or DC side). Pros: every motor in KITT stops. Cons: every e-stop makes all nodes silent (all blocks unknown) and invokes the node passive state (J-5); restart inrush (J-36); more contacts on the master (4 to 9 supplies). Effect: restart procedure longer.
- (c) Wait for stakeholder report.

Ron's advice: (a), with servo power only during moves (JQ-2 (a)).

D-527 status: both possible; (b) needs master contacts rated for the supplies.

#### PQ-405 (SAFETY) The north passing siding's turnouts over the desks (L11; P5-408)

Question. May the north passing siding's two turnouts stay over the south desk row, or should the siding be dropped or moved with the U-turn?

Why. L11 (D-522) needs every turnout and fixing reachable from a stepladder on open floor; D-531 allowed only the track over desks.

Options:
- (a) Move both turnouts to open floor. How: east turnout in the gap between pods 3 and 4 (X 41.7 to 46.3); west turnout between X 12.4 and 12.7 at the start of the straight, which leaves no room for an SL-E88 (about 0.85 ft) clear of pod 2, so the U-turn must move west, which brings it over or against pod 1 (U-turn X 8.3 to 12.4, pod 1 X 2.4 to 8.4; fig8-combined.svg:77; FS Appendix A). Pros: L11 met for turnouts. Cons: the geometry does not fit as drawn (UNVERIFIED, U-425); the east turnout is close to T-A. Effect: U-turn and PD-4 block plan redrawn.
- (b) Delete the north passing siding. How: 12 turnouts at full build-out. Pros: no turnout over desks; two fewer nodes. Cons: one passing place on the oval. Effect: D-554's 14 becomes 12.
- (c) Keep them over the desks and amend L11 for them. How: maintenance only with the desks cleared and a platform ladder, logged. Pros: as drawn. Cons: work at height over furniture; the L22 catch and node access conflict. Effect: L11 amended.
- (d) Wait for stakeholder report.

Ron's advice: (b), unless a scale drawing shows (a) fits.

D-527 status: (a) UNVERIFIED geometry (not a site measurement); (b) possible; (c) possible with an L11 amendment.

#### PQ-406 (MAJOR) Where the full-size 12 V node supplies sit (FSL section 7 decision 8; P5-409)

Question. Are the node supplies grouped in the control enclosure with zone runs out, or placed at receptacles near the node groups?

Why. The grouping rule is open on Q-132 and Q-187; this asks only where the supplies stand, which decides receptacles, GFCI points and run lengths. One supply per node is JQ-1 (c) on Q-187 (not re-asked); if chosen there, the supplies sit at the huts and need receptacles along the shelf.

Options:
- (a) Central at the enclosure. How: 4 (phase 1) to 7 (full; 5 and 8 to 9 with hut fans) GST60A12 on the enclosure GFCI, 14 AWG zone runs with two worst-case nodes each and a 2 A fuse at each node. Pros: one GFCI point; works with D-542 (no new receptacles); supplies reachable for the OVP re-plug. Cons: 10 to 25 m runs; heat in the enclosure; leakage summed on one device (P5-415). Effect: raceway along the track for the 12 V pairs.
- (b) At K receptacles near node groups. How: supplies at (78.4, 19.1), (65.0, 33.6) and (3.8, 24.4) at 2400 mm (FS:889). Pros: short runs. Cons: GFCI tests from a ladder (PA-41); no receptacle near T-W, T-L or T-A without new ones (D-542); several GFCI points. Effect: depends on receptacle changes.
- (c) Wait for stakeholder report.

Ron's advice: (a) for phase 1; revisit (b) for PD-4 and PD-5 once receptacles can change.

D-527 status: (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542).

#### PQ-407 (MINOR) The test oval's hardware when phase 1 is built (D-440, D-408)

Question. When phase 1 is built, does the test oval stay as the bench with its two CSB1 and four turnout Megas, with new boards bought for phase 1, or do the oval's boards move to phase 1?

Why. The first-pass BoQ counts 2 CSB1 and 6 or 8 turnout nodes for phase 1; the oval has 2 CSB1 and 4 nodes. No record says what happens to the oval.

Options:
- (a) Keep the oval as the bench; buy new for phase 1. How: order 2 CSB1 and 6 or 8 turnout nodes new for phase 1; the oval keeps its boards. Pros: firmware changes and the bench gates (P5-402, P5-110, D-395) are tried on the oval first; spares on hand. Cons: cost (CSB1 about $164.00 to $173.11 CAD each, TI:127, :260; nodes about $237.64 CAD each from D-408). Effect: BoQ as listed.
- (b) Move the oval's boards to phase 1 after the oval's tests pass. How: move both CSB1 and the 4 node Megas after the oval's gates pass. Pros: lower cost; boards already proven. Cons: no bench while phase 1 runs; the oval's 4 nodes cover 4 of 6 or 8 turnouts. Effect: BoQ less 2 CSB1 and 4 nodes.
- (c) Wait for stakeholder report.

Ron's advice: (a) for the CSB1 boards, so a bench stays available; reuse the oval's nodes as phase 1 spares later.

D-527 status: both possible; the oval's boards are the same parts.

#### PQ-408 (MAJOR) How block occupancy lights 2 to 4 get their data on the full layout (docs/block-lights.md; P5-420)

Question. At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data, given that the Pi cannot send to the nodes on CAN?

Why. The owner approved five lights per block on 2026-12-12; on the oval, lights 2 to 4 are driven from Pi data over hut 0's USB link (docs/block-lights.md:111-118). At full size the nodes are on a CAN chain where the gateway only listens (D-400 (2)), so these three lights have no data path. Lights 1 and 5 work locally.

Options:
- (a) DCC accessory commands. How: EX-RAIL sends per-block accessory states for lights 2 and 3 from the Pi's occupancy data, and a 'Pi lost' state when the Pi-alive expiry fires (D-400 (1), D-441); each reading node decodes them from its own district tap as it does throws and aspects (D-412, D-228, D-320) and drives a PCA9685. Pros: no new link; D-400 (2) unchanged. Cons: more DCC traffic for 20 blocks; a dead district leaves its lights showing unknown (the correct reading); firmware work in EX-RAIL and the node; for street lamps the owner chose node clocks over DCC commands (D-555). Effect: an accessory address plan for the blocks; a PCA9685 per node (address UNVERIFIED).
- (b) Light controllers on USB, as hut 0. How: one or more Megas with PCA9685 boards on hub H2, with leads to each fixture. Pros: the approved hut 0 design. Cons: I2C does not reach across the layout (bus length UNVERIFIED), so a controller is needed near each block group; more USB devices beyond one segment (Q-184). Effect: more USB devices and a light bus.
- (c) The Pi transmits on CAN for lights only. How: a transmit socket for one frame type. Pros: direct. Cons: amends D-400 (2) and the J-6 no-transmit rule on the safety bus. Effect: a Pi-sourced frame type on CAN.
- (d) Lights 1 and 5 only at full size; lights 2 to 4 shown on KITT LINK. How: fixtures with two LEDs fitted, or five with three unused. Pros: no new path. Cons: changes the owner's 2026-12-12 approval for the full layout. Effect: fixture changes.
- (e) Wait for stakeholder report.

Ron's advice: (a), because it needs no new link and keeps D-400 (2).

D-527 status: (a) possible with a stated change (EX-RAIL and node firmware; PCA9685 and pins on the node UNVERIFIED, U-423); (b) UNVERIFIED (I2C reach, USB reach); (c) possible physically, against D-400 (2); (d) possible.

### Unverified items

| Item | What must be checked |
|---|---|
| U-401 MAIN_AUTO and BOOST_AUTO in the firmware on the replacement CSB1 | Read the banner and version on receipt (U-8); build the KITT firmware and confirm `<= B MAIN_AUTO>` and SET_TRACK(B, MAIN_AUTO) are accepted |
| U-402 Reversal timing against the neighbour's 5 ms window, same board and across boards | Bench gate of P5-402 with a loco and the longest lit train, logging TRACK ALERT, INVERT and OVERLOAD lines |
| U-403 BOOST_AUTO inversion of a RailSync-routed signal | Bench, only if PQ-401 (b) is chosen |
| U-404 Separate reverser board: part, trip current, response time against the DRV8874 retry and the 5 ms window | Choose a part and read its datasheet; bench as U-402 |
| U-405 Longest train length; lit cars with pickups on both trucks | Measure the roster and record consists for the wellness route |
| U-406 Rail resistance per metre, code 100 | Measure on the layout (main hardware/parts/track-section.toml:4) and put it into the coin-test prediction |
| U-407 Loco and car current per district | Measure from the CSB1 current reading (FSL:60-64) |
| U-408 Hut interior against the D-408 node parts; BD20 dimensions | Draw the node layout; measure a BD20 |
| U-409 TTL HSU reach at 115200 baud; station reader distance to the station turnout nodes | Scope at the longest lead (system-review.md:2580); scale drawing of the station segment |
| U-410 Receptacle at E1; N17 breaker; GFCI on any K receptacle | E3.0, E1.4 panel schedule; electrician (U-34) |
| U-411 GST leakage at 120 V; GST60A derating at 120 V AC; Class A GFCI trip band | Read the MEAN WELL curves; measure (J-10); read UL 943 for the trip band (quoted from memory) |
| U-412 Station siding geometry and node spacing | Scale drawing with SL-E88 and SL-E89 (P5-416) |
| U-413 Hatch rail continuity through the hatch frames and the hatch interlock with PD-2 dead | R-wall-hatch result (D-502) |
| U-414 E-stop reach distance for L5 | Define in the e-stop design (P5-414) |
| U-415 RailSync-to-output delay at a booster to command-station district boundary | Bench (P5-51) |
| U-416 KITT no-retry build keeps the ON to ALERT inversion | Read the KITT build diff; bench with U-402 |
| U-417 PROG changeover switch rating and break-before-make | Choose the part and read its datasheet |
| U-418 Real-time clock module per node (D-555) | Choose the module; address, current, setting method (item J re-base) |
| U-419 Modes after a VBUS-open reboot | Bench: cut the command station's DC input with the VBUS-open lead and confirm A returns to MAIN and B to MAIN_AUTO (not PROG), read back with `<=>`, before track power is allowed |
| U-420 Shared booster supply during a short | Bench with the chosen supply: short PD-3 (6 to 10 A chopped until the firmware trips) and confirm PD-1 keeps running, and the reverse; same for booster 2 |
| U-421 District bus break test | Bench and commissioning: break each district bus between sections (for PD-2 between the WR1 feeders and WR2) and confirm the far-end taps lose proof and every block beyond the break reads occupied |
| U-422 Gap G1 position | Scale drawing of T-L, its diverging curve and the north duct band; site items M6 and P4 for the band and the heads; L11 access to the gap |
| U-423 Block lights on the nodes | PCA9685 address and free pins on the D-408 node (item J pin map); light 5 wiring; LED current from the kit's data |
| U-424 Rail expansion | Coefficient for the chosen rail alloy; G1 and G2 stay open at 15 degrees C either way |
| U-425 PQ-405 (a) geometry | Scale drawing of the U-turn, pod 1, pod 2 and an SL-E88 at the start of the north straight |
| U-426 BD20 LOGIC lead length to M-PD1 (Q-190 answered 6) | Bench the LOGIC input over about 6 m of lead with the 10 kohm pull-up and 0.47 uF |

### For the stakeholder report (D-525)

1. The full layout in one picture: the combined route at 14 turnouts, phase 1 first (D-554), with the five districts and what each feeds (figure a), and the phase 1 wiring (figure b).
2. The beer chain on the full layout for everyone: order at BOS-1 or KITT LINK (D-501), loading at the fridge and elevator on the PD-3 loading siding with the D-506 cut-out, the train round PD-1 or through the wellness route (PD-2), unloading, wall lift and pickup on the PD-3 unloading siding (D-524), and where a person stands at each step.
3. The reversing section in plain terms: why the wellness route reverses (D-554), how a CSB1 output flips polarity itself, why its mode is set at every boot and locked, the race with the neighbouring district and the bench gate, the train length rule, and the options of PQ-401.
4. Fail-safes on the full layout: e-stops ES1 to ES5 and the master, none through the Pi (D-509, D-518); the latching stop (PA-1, Q-181); unknown counts as occupied, including a dead district (D-395, P5-403); one unbranched bus per district with its taps at the far end; hatches never close on an unproven block; the D-506 cut-out; GFCI (D-451); two-person live tests (SAFETY.md:61-62).
5. The booster scheme options (PQ-402) with the BD20 sensitivity point (P5-407), the booster restore question (Q-164) and why it gates every turnout block (J-7).
6. Power at full size: node supply counts as constant-power loads and where they sit (P5-409, PQ-406), the hut fans, the master e-stop and node power (PQ-404), receptacles and GFCI leakage (P5-415).
7. Block occupancy lights at full size and their data path (P5-420, PQ-408).
8. Physical possibility (D-527) for every link of step 4, from the cable table, with what stays UNVERIFIED and PENDING SITE.
9. What the site visit settles and what it cannot (P5-419, the coffer finish question), and the build order with its gates.
10. The first-pass bill of quantities with confidence levels, noting that huts are bought only after all phases (D-246).
11. The open owner questions PQ-401 to PQ-408, each with 'Wait for stakeholder report', and the cards already open that bear on the full layout (listed under Owner questions).

## KITT LINK as the tool (Phase 5, step 5)

Final, 2026-12-22, for Ron XVIII. Draft written 19:35 UTC (12:35 Vancouver, UTC-7); final revised 20:15 UTC (13:15 Vancouver, UTC-7) after an adversarial check, whose 30 points and their outcome are listed in step5-corrections.md. Basis: `main` at `8f52c19` (read-only worktree; PRs #89 to #91 merged, D-538, D-558, D-562), coordination at `dd4fe81`, GitHub read the same day (PR heads at 20:06 UTC (13:06 Vancouver, UTC-7)). Paper only: nothing was built, bought, flashed or powered, and the power ban stands (D-215 as amended by D-451).

Method:
- Read KITT LINK's documents and code on main: `docs/link-monitor.md`, `docs/kitt-link-alarms.md`, `docs/permission-modes.md`, `docs/safe-start-design.md`, `docs/supervised-drive.md`, `docs/lap-test.md`, `docs/commissioning.md`, `docs/throttle-design.md`, `docs/cirkitt-designer.md`, `CLAUDE.md`, `docs/SAFETY.md`, and `services/pi_services/` (the `link_*` modules, `kitt_admin.py`, `remote_session.py`, `throttle_gui.py`, `supervised_drive.py`, `supervised_lap.py`, `lap_scheduler.py`, the `cirkitt_*` modules). The Phase 2 record `review/kitt-link.md` and the fix plan `review/phase2-batch2-fix-prs.md` were checked against main by fix id (`git log --grep`) and by the code lines they name.
- Ran Cirkitt headless on main and on each open Cirkitt PR head (exported with `git archive` or the GitHub tarball, never checked out), on Windows with stub `fcntl`, `grp` and `pwd` modules: `PYTHONPATH="<scratchpad>/stubs;." python -X utf8 -m services.pi_services.cirkitt_checks`, `... cirkitt_erc [--nets]`, `... cirkitt_build --out DIR`, `... cirkitt_circuit` (CLI form from `docs/cirkitt-designer.md:681` and each module's `main()`). Ran `tests/unit/test_cirkitt*.py` on main.
- Read the open KITT LINK PRs #127, #130, #134, #135, #144 (bodies and file lists) and tested #127 and #144 against main with `git merge-tree`. Read the Cirkitt PR records `review/cirkitt-status-2026-12-22.md`, `review/pr242-review-`, `pr243-review-`, `pr93-245-review-`, `pr246-247-review-`, `pr248-251-review-` and `pr244-250-review-2026-12-22.md`.
- Decisions D-001 to D-563 and questions Q-095 to Q-192 by id. Earlier Phase 5 ids (P5-1 to P5-54, P5-101 to P5-153, P-ids, L-ids, PA-1 to PA-60, J-1 to J-49, K-ids) are referred to, not repeated.

Not done: the GTK windows were not run (no GTK on this host), Linux CI was not run, and nothing was tested on a Pi. Severity levels are SAFETY, MAJOR and MINOR, as in steps 1 and 2.

Figures:
- `review/phase5-steps-3-5/step5-kitt-link-roles.svg`: KITT LINK's parts, what each reads and commands, the programs and boards around it, and the safety paths that bypass it.
- `review/phase5-steps-3-5/step5-operator-day.svg`: the operator's day as a flow, with the check at each step and its state on main.

### Summary

1. On main, KITT LINK is a read-only window with a front desk. It shows the CSB1 and hut 0 Mega traffic, the track plan, sensors, occupancy and the HALT latch; it places beer orders (Orders tab and Console), keeps users, totals and backups, starts the supervised lap in its own terminal and stops it, sends MUTE, and opens the Throttle window. It never opens a serial port. Every action that changes state is refused from a remote session, in every mode (D-497, built in #236, D-512).
2. KITT LINK is not a safety path and must stay that way (CLAUDE.md:75, D-509). Every stop that protects people is meant to work without the Pi: the master and station e-stops, the latching track power stop, the district latch-off, the Pi-alive expiry, the turnout node keep-alive, the elevator cut-out and the machines' passive safe states. None of these is built yet, and several are not designed. On the test oval today the only stop independent of the Pi is a hand on the track power cut (`docs/supervised-drive.md:230`), under the owner's acceptance of 2026-12-11 (`CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; not a D-id, P5-4).
3. KITT LINK knows two links, the CSB1 and the hut 0 Mega (`link_monitor.py:63`). The decided test oval also has a CAN gateway, Rev H machine links and BOS-1, each with its own Pi link, and a booster CSB1 with no Pi link (its state reaches the Pi only through the command station, P5-110). KITT LINK cannot show any of the new links, any lined latch or expiry, any district state, or any e-stop (P5-504, P5-506, P5-507).
4. Nine Phase 2 KITT LINK safety fixes are not on main (S39, S46 to S50, S54 to S56). They must land before the Throttle is armed or any live run starts (P5-503).
5. The operator's day has no written procedure for start of day, a fault, an e-stop or end of day. Safe-start steps 3 to 5 (written power-on rule, last-known snapshot, CHECKED) are not built; step 6 is the dispatcher, also not built (P5-505, P5-52).
6. On the full layout the route passes through several rooms, so no single keyboard position is expected to see the train while a person types a run's ON and GO, and no role split is written (P5-501, PQ-502).
7. `CLAUDE.md:56-57` and `docs/SAFETY.md:63` still say the test track needs no e-stop. D-441 (a latching track power stop before the first live run) and D-509 (station and master e-stops) supersede that wording (P5-502).
8. Cirkitt on main reads the pre-fault single-CSB1 test track: checks FAIL 0, WARN 0, OK 1, CANNOT CHECK 33, NOT CHECKED 3; ERC 0 errors; 6 wires, all placeholders; 19 system devices in no wiring file. It cannot check any part of the decided test oval. The twelve PRs of the open Cirkitt stack (#92, #93, #242 to #251) change no verdict on the real files; #242, #244 and #250 add five CANNOT CHECK rows that name missing facts. #94, #96, #98 and #120 are still open awaiting the closures of D-537 (2) and (3), and #97 is kept open until after Phase 5 (D-537 (5)). The stack protects future data, and the D-527 checks (connectors, logic levels, isolation, port budgets, bus lengths) are not built (P5-511, P5-512).
9. Four owner questions are raised (PQ-501 to PQ-504), each with 'Wait for stakeholder report'. PQ-504 proposes amending D-560's C49 order. The KITT LINK screen and control enclosure positions are with the layout study (Q-170, D-543) and are not re-asked here.

### What KITT LINK does on main today

| Function | What it reads | What it can cause | Gate | State on main | Evidence |
|---|---|---|---|---|---|
| Monitor tab: plan, blocks and turnouts, sensors, two link panes | Tap datagrams from port owners (`link_tap`), usbmon capture of the CSB1, its JSONL log | Nothing | None | Built | `docs/link-monitor.md:18-68`; `link_monitor.py:63` |
| Sensors, System and Wiring tabs | The same, plus `hardware/wiring/kitt-system.toml` and `inventory.toml` | Nothing | None | Built. System draws the pre-fault single-CSB1 model with a placeholder e-stop ("what it cuts: ?") | `kitt-system.toml:73-85`, `:368-383` |
| Schedule and Statistics tabs | Timed and automatic jobs and their EX-RAIL code; totals and leaderboards | Nothing (Statistics' order button only switches to the Orders tab) | None | Built, read only | `link_admin.py:35-38`; `link_monitor_gui.py:2554`, `:2767`; `docs/link-monitor.md:43-44` |
| Occupancy engine and HALT latch | Tapped OCC and `<Q>`/`<q>` lines | Writes `occupancy_report.json` and `occupancy_halt.json`, which the Throttle and right of way read | HALT acknowledge: admin, local | Built inside the viewer process (P5-107, P5-509). A damaged halt file still drops the latch (S39 not on main) | `link_occupancy.py:58-62`, `:88-96`, `:439`; `link_monitor_gui.py:3721-3724` |
| Checked by eye | Admin input | Makes a block with no detector CLEAR by logic | Admin, local | Built. D-321's developer-only, expiring form (S49) not on main; first item preselected | `link_monitor_gui.py:1304-1329`, `:3752-3789` |
| Orders tab | `orders.db`, `beer_queue.json` | Places a beer order | Local only | Built (ordering is from KITT LINK in person or BOS-1, D-501) | `link_monitor_gui.py:2779` |
| Console, admin and developer modes | Pi sudo through PAM; typed commands | Gates the tabs above; a second ordering path (`console_order`, same queue and fridge rules) | Remote: view only in every mode; orders refused by `may_output` | Built (S57) | `kitt_admin.py:265-270`; `remote_session.py:1-14`; `link_monitor_gui.py:2840`, `:2919-2926` |
| Test & routes: supervised lap | Routes, sketch, `/proc` | Starts the lap in a terminal widget; STOP LAP sends SIGINT to every supervised lap | Start: developer mode, local. Stop: every mode (D-495) | Built. The live lap is refused by `lap_scheduler` (D-302, D-323) | `link_monitor_gui.py:3900-3931`, `:3975`; `link_debug.py:138-150`; `lap_scheduler.py:672-704` |
| MUTE | Mute setting | Datagram asking a running lap or drive to send the mute function (D-318) | Local | Built | `link_monitor_gui.py:4009-4011` |
| Throttle window | KITT LINK's log and occupancy report | Starts `throttle_gui`, which is DRY RUN and opens no port | Local | Built | `link_monitor_gui.py:2004-2009`; `throttle_gui.py:3`; `docs/throttle-design.md:18` |
| Roster tab | Roster | Priorities in `roster_overrides.json`, read by the Throttle (D-325) | Admin, local | Built | `link_monitor_gui.py:3600` |
| Users & totals, backups | `services/data` | Records, restore | Admin, local | Built | `link_monitor_gui.py:3347` |
| Cirkitt Designer tab | Wiring files, parts library | Draft edits exported as a patch | `--cirkitt-preview`, any mode | Built. D-217 (developer mode) not built (P5-510) | `link_admin.py:45`, `:68-69`; `link_monitor.py:1118` |
| Alarms tab | Planned: every source above | Nothing (acknowledge is UI only) | Planned | Design only, six owner questions in the design, on no card | `docs/kitt-link-alarms.md:3`, `:123-134` |
| Last-known snapshot panel (D-258) | Planned | Nothing | Planned | Not built (no `last_known` in `services/`) | `docs/safe-start-design.md:212-247`, `:263-272` |
| Station debug modes (D-504) | Planned | Relax one station's interlocks | Planned | Not built (no station mode in `kitt_admin.py`) | D-504, D-510 (3) |
| Throttle panels (D-223, D-295) | Planned | One-word intents to the drive | Planned | Design only, PR #130 open | PR #130 `01e7b8f` |
| Commissioning wizard | Planned | Records commissioning | Planned | Not built; Cirkitt Test panel #94 to be closed and redone (D-537 (2)) | `docs/commissioning.md:40` |

### What KITT LINK reads and commands, and what bypasses it

Figure: `review/phase5-steps-3-5/step5-kitt-link-roles.svg`.

Stops and protections that must work without the Pi or KITT LINK:

| Stop or protection | Decision | State | Where it is covered |
|---|---|---|---|
| Master e-stop: drops track and station power | D-509, D-522 L5 | Drafted only as one stop in a CSB1 12 V lead (`kitt-system.toml:73-85`); does not latch as drawn | PA-1; Q-181 waits for the report |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | D-509, D-518 | Not designed: one relay per station, contacts into each Rev H J2 and J6 (J6 is the STOP input on GP44, P-32, P-49) | P5-40, PA-30 |
| Latching track power stop, proven on the bench before the first live run | D-441 | Not built | PA-1, P5-2 |
| District latch-off after a trip; power back only on a person's command | D-441 | Not built; booster districts A1 and A2 cannot latch or report | P5-3, P5-110; Q-164 |
| CSB1-side Pi-alive expiry; lined latches expire in EX-RAIL | D-441, D-400 | Not built; needs one standing CSB1 writer | P5-103; Q-163 |
| Turnout node keep-alive: node passive, points on the spring | D-397, D-408 | Not built; the switch part is not buildable as drawn | J-1, J-5, PA-3 |
| Elevator track cut-out on cart-at-bottom, fail-safe | D-506, D-510 (1) | Not built | P5-13, PA-8 |
| Machine passive safe states, proven with power removed | D-540 | Not built | PA-4, PA-5 |
| Test oval today: a hand on the track power cut | Owner acceptance of 2026-12-11, not a D-id (`CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; P5-4) | The only Pi-independent stop on the test oval, for the supervised drive | `docs/supervised-drive.md:218-256`; P5-2, P5-4 |

Where the operator relies on KITT LINK alone today (none of these is a stop):
- Seeing a link failure: KITT LINK's panes, the Mega lamp and the run's own terminal are the only indications (P5-133).
- Seeing occupancy and the HALT latch. The Throttle also takes its occupancy input from the occupancy engine inside the viewer (P5-107, P5-509).
- Starting and answering the supervised lap. When the lap runs inside KITT LINK's terminal widget, Ctrl-C and STOP LAP pass through KITT LINK's GTK loop (`link_monitor_gui.py:3931`, `:4551`). Closing KITT LINK sends the lap SIGHUP, which runs the lap's stop sequence (`link_monitor_gui.py:4414`, `:4582-4592`; `supervised_lap.py:616`). If KITT LINK hangs instead, the lap ends by itself on the CSB1 after 45 s only on a CSB1 flashed with the KITT sketch (`docs/supervised-drive.md:220`; `docs/lap-test.md:285`), which is UNVERIFIED on the replacement CSB1s (D-553 (2)). Whether the lap keeps running its stop logic when KITT LINK stops reading its terminal output is UNVERIFIED: the lap has no watchdog thread (`supervised_lap.py` uses `threading` only for main-thread checks at `:630` and `:804`). The hand on the power cut remains.
- Placing orders in person (D-501).
- Between runs no program holds the CSB1 port, so a CSB1 restart, a power change or a short is not seen (`docs/link-monitor.md:1144-1146`). The standing writer that D-441 and D-400 need will change this (P5-103).

Rules for KITT LINK that follow from D-509 and CLAUDE.md:75:
1. No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK.
2. Any e-stop state KITT LINK shows comes from a contact read by a board already on a Pi link (for a station, the existing Rev H J6 input reported over J5; for the master stop and the track power stop, a separate status contact on hut 0 Mega), and is an indication only (PQ-501).
3. KITT LINK's software stops (STOP LAP, the Throttle window's STOP and EMERGENCY STOP, the panels' STOP ALL) are labelled as software stops and are never presented as the e-stop (P5-514).
4. The occupancy engine moves out of the viewer into its own service, as P5-107's action already asks (P5-509).

### The operator's day

Figure: `review/phase5-steps-3-5/step5-operator-day.svg`.

| Step | Operator does | KITT LINK shows | Check | Does not depend on KITT LINK | State on main |
|---|---|---|---|---|---|
| 1. Start of day | Walks the layout before any power | Nothing (Pi off) | Only roster locos on the track (D-307); no tools or metal on the rails; feeders plugged in after cleaning (`docs/SAFETY.md:66-69`); every e-stop released and reset (D-509); full layout: GFCI TEST (D-331, D-451) | All of it | Not written (P5-505). E-stops not designed (P5-40, PA-30) |
| 2. Power on | Switches on in a set order | Nothing yet | Proposed order, from the first power-on list (`system-review.md:432-437`, items 11 to 16): Pi, then each CSB1 with track power off at boot, then hut 0 Mega, then the 12 V accessory supply; Rev H 24 V last (Ron's proposal; not in that list). CSB1 logic is fed from isolator VBUS whenever the Pi is on (L-2, PA-1; the VBUS-open lead waits on Q-181). No station moves after power-up until the Pi confirms the train state (D-510 (2)). Until the KITT build is flashed, a CSB1 is powered with no rail connected or with its access point confirmed off by a scan (D-553 (2)) | Boot state of each board | Order not written (P5-1). POWEROFF at boot never flashed (P5-52). No program gives D-510's confirmation (P5-102) |
| 3. Pi and KITT LINK start | Logs in; KITT LINK opens | Every block UNKNOWN (D-310), firmware line, link panes, mode banner | Every link live; no VIEW ONLY banner (D-497); last-known snapshot reviewed (D-258); clock in UTC (D-358, P5-150) | Nothing moves | Login start, D-497 and the occupancy half of D-310 built. Only two links (P5-506). Snapshot not built (P5-505). History still reaches the plan and loco book (S55, P5-503) |
| 4. Safe start, before every lap, drive or run | Types the checklist, CHECKED, ON, GO | Lap terminal (developer mode), CSB1 pane | Speed 0 to every roster loco with power off (PR #124); CHECKED (D-306); ON clears the district latches (D-441); the person can see the train | Speed 0 and the prompts are in the port owner | Checklist (#219) and speed 0 first (#124) built. CHECKED not built (P5-52). Full layout sight line (P5-501) |
| 5. Delivery run | Orders; watches the run; types TAKEN | Order state and run step, read only (`docs/beer-delivery-runs.md:287-305`) | Each turnout lined and confirmed (D-249, D-400); every block known clear (D-001); elevator cut-out (D-506); TAKEN (D-511 (1)) | EX-RAIL, CSB1, nodes, cut-out | Design only. Lined confirmation not built (D-302). How occupancy reaches EX-RAIL is not designed (P5-107; PQ-115 on Q-163) |
| 6a. Fault: short, trip, link lost, ambiguous sensor | Looks at the layout; finds the cause | The ALERT line in the CSB1 pane | District latches off, locos to speed 0 (D-441); the run's stop sequence on any fault (`docs/supervised-drive.md:156-170`); power back only on a person's command; back to step 4 | Latch-off, stop sequence | Latch-off not built. Alarms tab not built (P5-133). Booster trips not seen (P5-110). No recovery procedure (P5-505) |
| 6b. E-stop pressed | Resets the e-stop after looking | Nothing about the e-stop itself | Hardware removes power (D-509); release does not restore power (D-441); step 4 again with CHECKED | All of it | Master stop does not latch as drawn (PA-1, Q-181). Station e-stops not designed (PA-30). No indication (P5-504) |
| 7. End of day | Ends runs; shuts down | Stop line; snapshot panel (planned) | CSB1 confirms power off (`<p0`); snapshot written (D-258); daily backup; Pi shut down before the bar is switched off; feeders unplugged before cleaning | Stop sequence in the port owner | Stop sequence and backup built. Snapshot not built. Shutdown order not written (P5-505) |

### What KITT LINK must do for the test oval, then the full layout

Test oval (D-440 districts, D-408 nodes as the working assumption, D-400 CAN gateway):

| # | KITT LINK must | Why | State on main | Waits on |
|---|---|---|---|---|
| T1 | Show every Pi link: command station CSB1, hut 0 Mega, CAN gateway, each Rev H J5, BOS-1, each by its fixed name; show the booster's state only as the command station reports it | D-001, D-440, D-545, P5-110, P5-133 | Two links | D-545 names; link owners (P5-102, P5-115) |
| T2 | Show three districts and PROG, with each district's live proof | D-440, D-395, D-412 | Not modelled | PQ-116 (Q-164); district detectors (PA-26) |
| T3 | Show lined latch state, the latch expiry and the Pi-alive expiry as the CSB1 reports them | D-249, D-400, D-441 | LATCH and UNLATCH lines get a text meaning only (`link_decode.py:53`, `:164-173`); no latch state, expiry or Pi-alive state is kept or shown, and no test pins the decode (`review/kitt-link.md` finding 89) | EX-RAIL lines (P5-133 action) |
| T4 | Show turnout positions only from node point contacts; ASSUMED is unknown | D-249, D-204 | All ASSUMED_CLOSED (`link_layout.py:438`, `:470`; `diagram.toml:23`) | S46; JQ-4 (Q-188) |
| T5 | Alarms tab with link-silent, trip, latch and e-stop sources | P5-133, D-271 | Design only; its six owner questions are on no card | PQ-503 |
| T6 | Last-known snapshot panel | D-258 | Not built | PQ-503 |
| T7 | Commissioning register for every device class on the oval | P5-508 | Sensors only | C49, #94 rework |
| T8 | Station debug modes and station status rows | D-504, D-510 | Not built | Station link specs (D-545) |
| T9 | Remote sessions view only, every stop kept | D-495 to D-497 | Built (#236) | None |
| T10 | Cirkitt tab in developer mode only | D-217 | Flag gate | PQ-504 |
| T11 | E-stop and track power stop state, indication only | D-509 | None | PQ-501 |
| T12 | Throttle panels with heartbeat (a lost panel stops the train) | D-223, D-295 | Design only (#130) | Refresh of #130 (P5-514) |

Full layout, in addition:

| # | KITT LINK must | Why | State |
|---|---|---|---|
| F1 | Load a full-layout folder (map, diagram, occupancy, plan SVG) of about 237 ft of main and 50 ft of sidings | D-523; the lap's `--layout full` is refused (D-316) | No full-layout folder |
| F2 | Show the station machines, hatches and BOS stations, and the wellness room route as a reversing section | D-501, D-554 | Not modelled |
| F3 | Serve two people: the operator at the screen and an escort at the train | `CLAUDE.md:56`; D-518 | Roles not written (PQ-502) |
| F4 | Be readable where the operator stands, with its keyboard in USB reach | Q-170, D-543 | Positions with the layout study |
| F5 | Feed the full-layout commissioning report | D-534 | Later |
| F6 | Show the hut and station links whatever Q-044 picks | PQ-114 on Q-167 (deferred to after Phase 5, D-547; listed in D-533) | Open |

### Physical check of KITT LINK's own hardware (D-527)

KITT LINK adds no board and no USB device. It runs on the Pi and reads through the port owners. The rows below reuse the physical audit's part and link ids and add only what step 5 needs.

| # | Part or link | Power input | Data ports used | Check | Status |
|---|---|---|---|---|---|
| HW-1 | Raspberry Pi 5 16 GB (P-1) with the 27 W supply (P-2) | USB-C 5.1 V 5 A (PD); the 5 A profile gives the USB-A ports 1.6 A shared | Micro-HDMI 0 to the screen; USB-A for the keyboard and the board links | Port count and budget as PA-15, PA-53 | Reused; KITT LINK adds no port demand beyond the keyboard and screen |
| HW-2 | Screen or TV (P-9) and its cable (L-18) | Own mains cord, type unknown (H6) | HDMI input, from a micro-HDMI to HDMI cable | A 3-prong cord earths the Pi through the HDMI shield (PA-56). Cable length to each candidate position | UNVERIFIED: model, cord, cable length (positions with the layout study, D-543) |
| HW-3 | Keyboard and mouse (P-8) | USB bus power (98 mA for the old Unifying receiver) | USB HID, low or full speed | One USB 2.0 segment is at most 5 m, with at most 5 hub tiers (USB 2.0 specification; PA-16 uses the same limits and counts an isolator as a hub tier), so the keyboard must be within 5 m of the Pi or a hub, or behind an active repeater | Class verified; part and wired or wireless open (PQ-118 in the report, D-544 (4)) |
| HW-4 | Self-powered hub H1 (P-5, L-5) | Own supply | 1 upstream, enough downstream ports for 6 to 9 devices | Bus-powered hub not possible (L-6) | Reused |
| HW-5 | USB isolators, Adafruit 2107 (P-4) on the command station CSB1 and hut 0 Mega links | Upstream VBUS; isolated 5 V at 100 mA | Low or full speed, set by SW1 (full for the CH340C and the 16U2) | usbmon reads the host side of the bus. An isolator does not enumerate as a hub, so the device keeps its own id, but it counts as one hub tier toward the 5-tier and 5 m per segment limits (PA-16). Capture through the isolator is not tested. Two CH340 devices on one Pi occur only if the booster is ever plugged into the Pi, which PA-15 rules out (booster flashed from a PC; J114 for flashing only, P-11) | UNVERIFIED (bench check after D-451) |
| HW-6 | Status contacts for the master e-stop and the track power stop (new, only if PQ-501 (a) or (c)) | None of their own: a dry contact into a hut 0 Mega input with INPUT_PULLUP | Form chosen: one NC contact per stop on one input, two inputs in all, never the Pi header (D-267). Closed when released: released reads LOW; pressed or a broken wire reads HIGH, shown as PRESSED, which fails toward refusing a start. There is no UNKNOWN state for a broken wire; the alternative (NO plus NC on two inputs per stop, a mismatch reads UNKNOWN) needs four inputs. Station e-stops need no new contact or input: each Rev H already reads its e-stop contact on J6 (3V3 via 330 R, 4.7 k pull-down, GP44; P-32, P-49), and every Rev H controller socket position is used (P-32), so a new input there is not possible | A separate contact block on each operator, electrically apart from the stop contacts. The Mega's internal pull-up is 20 to 50 kohm (`hardware/parts/arduino-mega-2560.toml:21`), so 0.1 to 0.25 mA at 5 V: gold-clad or low-level contacts, as PA-30 says for J6 at 0.66 mA. Lead length from the master stop to hut 0 Mega depends on the enclosure position. The board that reads a stop's status contact must stay powered when that stop is pressed: whether psu_mega is on the master stop's dropped circuit is UNVERIFIED (D-509; P-54: if psu_mega fails, the board falls onto the isolator's 100 mA) | UNVERIFIED: no e-stop part chosen, so the form stays UNVERIFIED; free inputs on hut 0 Mega not checked |
| HW-7 | Any second or remote KITT LINK screen (Q-170 options) | As HW-2 | The Pi's second micro-HDMI, or an HDMI extender with its own supply | A network viewer is not allowed: no SSH (D-544 (2)), no screen sharing (D-553 (3)), the Pi is not a server (D-553 (4)). Every KITT LINK screen is therefore wired to the Pi by HDMI and its keyboard by USB (HW-3) | Constraint verified from decisions; extender parts UNVERIFIED |

### Cirkitt as the design and check tool

How it was run (all on Windows, Python, UTF-8 mode, stub `fcntl`, `grp`, `pwd`):

```
PYTHONPATH="<scratchpad>/stubs;." python -X utf8 -m services.pi_services.cirkitt_checks
PYTHONPATH="<scratchpad>/stubs;." python -X utf8 -m services.pi_services.cirkitt_erc --nets
PYTHONPATH="<scratchpad>/stubs;." python -X utf8 -m services.pi_services.cirkitt_build --out <scratch>/s5_build
PYTHONPATH="<scratchpad>/stubs;." python -X utf8 -m services.pi_services.cirkitt_circuit
PYTHONPATH="<scratchpad>/stubs;." python -X utf8 -m unittest discover -s tests -p "test_cirkitt*.py"
```

Result on main `8f52c19`:

| Tool | Result |
|---|---|
| `cirkitt_checks` (link level, `kitt-system.toml`) | FAIL 0, WARN 0, OK 1, CANNOT CHECK 33 (14 wires and devices), NOT CHECKED 3 (the three mains links P1 to P3). The one OK is L7, the track-power lamps on Mega D31 to D33 through 220 ohm (8.2 to 14.5 mA, LED Vf assumed). 37 facts to record. Header: "Thresholds as recommended ... not yet decided by the owner" |
| `cirkitt_erc` (`test-track.toml`) | 5 parts, 6 wires (all placeholder), 4 nets. ERROR 0, WARN 0, OK 4, CANNOT CHECK 1 ("mega is not placed in the wiring files yet"), INFO 1 ("24 of 27 links have no wires yet") |
| `cirkitt_build` | Wire list, cut list, labels, BOM and netlist written. "DRAFT: 6 of 6 wires are placeholders. Do not wire from these lists." 6 wires without gauge, colour or length. "19 system devices are not in any wiring file yet, so not in the BOM" |
| `cirkitt_circuit` (solver from #89) | Every wire 0 A: no load is recorded on the track, the PROG track or the CSB1; all six wires taken as ideal (1 mOhm) |
| Tests | 159 run, OK, 4 skipped (GTK) |

What it says about the wiring model:
- The model is the pre-fault single-CSB1 test track: one CSB1 with track A to the oval and track B to PROG, one BD20 on block B1, and the e-stop as a placeholder in the CSB1's 12 V lead (`kitt-system.toml:73-85`, `:368-383`). As drawn, that stop does not latch (PA-1). The oval itself still exists, with the B5/B6 shorts unfixed (D-323).
- It has none of the decided test oval: no booster or RailSync (D-440, D-412), no districts A1, A2, B2, no district detectors (PA-26), no NODE-TC nodes, CAN bus, 12 V node supply or isolators (D-408, D-400, D-327), no Rev H or BOS-1, no station e-stops. `review/cirkitt-status-2026-12-22.md` section 3.3 records the same gap for the districts.
- With every wire a placeholder, Cirkitt can check nothing electrical about the layout as decided. Its one OK depends on an assumed LED forward voltage, on lamps whose "confirmed" stage rests on pre-fault evidence (`inventory.toml`, cirkitt status 1.6.3).
- #242's chain tracing reports that link P14 (CSB1 to EX-MotorShield8874) has no `net`, which stops the DCC chain trace. This is a data fact for the D-440 data PR.

Checks Cirkitt cannot do yet:

| Check needed | Why (ids) | State |
|---|---|---|
| Connector mating: family, pin count, keying; two mating connectors on one board for different jobs | PA-6 (Rev H J5 lead fits J3), PA-29 | Connector facts recorded for some parts; no check reads them (cirkitt status 4.1, 4.2) |
| Logic levels between a driver and a receiver | J-14, J-32, PA-17, PA-46; Cirkitt finding 18 | Not built (#248 review names it) |
| Isolation domains and barrier ratings per link | P5-24, PA-14, PA-42 | #251 adds the first rule (a device on a Pi USB path shares the Pi ground); no ratings |
| USB port count and the shared 1.6 A budget | PA-15, P5-43, P5-152 | Not modelled |
| Bus length per link type (USB segment and hub tiers, CAN length and stubs, SPI reach) | PA-16, PA-39, J-16, P5-139 | Not modelled |
| E-stop contacts, relay ratings and latching | PA-1, PA-30, D-441, D-509 | Not modelled |
| Districts, boosters, trip settings and latches | D-440, D-441; cirkitt status 3.3 | Not in the wiring data |
| Turnouts, frogs, track geometry | D-541 (geometry allowed, advice only) | Not built |
| Thresholds as settings with ranges | D-334 | #250; Q-192 open with the owner |
| Mains wiring | Q-012 | NOT CHECKED by design; #244 makes it so per wire |
| Commissioning steps (Test panel) | X12, D-537 (2) | #94 to be closed and redone after C49 |

The open Cirkitt stack, each head run on the real files (heads read 20:06 UTC (13:06 Vancouver, UTC-7); #244 and #250 re-run at the heads shown):

| PR | Head | What it changes | `cirkitt_checks` on the real file | `cirkitt_erc` | Review state |
|---|---|---|---|---|---|
| #92 | `d9681d9` | DCC packets encoded (NMRA S-9.1, S-9.2) and decoded back on the simulated scope; simulation only | Same as main | Same as main | Ready; needs the owner's approval at its head (D-561 ended, `handoff/ron.md:132`) |
| #93 | `81b9e35` | LIVE panel, read only: colours parts and wires by what KITT LINK hears | Same | Same | Changes needed: a stale current reading shows OK (L1); the branch ages by wall clock (L2) (`review/pr93-245-review-2026-12-22.md`); waits for #92 |
| #242 | `388ef24` | S58: DCC checks over the whole feeder path; trip current against the wire | CANNOT CHECK 38 (was 33): "wire at trip current" rows, `dcc_source` flags and the P14 net asked for | Same | Ready; needs the owner's approval at its head (Q-191 answered, D-566) |
| #243 | `5253c24` | S60: a wire to a Pi pin other than USB is an ERC error; the editor refuses it | Same | Same (no Pi placed) | Ready (`handoff/ron.md:132`) |
| #244 | `08a9ec9` (updated 20:00:10 UTC) | S59: mains wires NOT CHECKED per wire (stacked on #242) | CANNOT CHECK 38 (FAIL 0, WARN 0, OK 1, NOT CHECKED 3) | Same (ERROR 0, OK 4, CANNOT CHECK 1, INFO 1) | Ready at `08a9ec9` after round 3 (tests V1, M1, M3 added); needs the owner's approval at this head; merges after #242 (`review/pr244-250-review-2026-12-22.md`, round 3, coordination `dd4fe81`) |
| #245 | `945fc4f` | Data: stale facts in the wiring and CSB1 files | Same | Same | Ready; outside Cirkitt code, so the owner's own approval |
| #246 | `52da1c5` | C46: chained bridges make one net | Same | Same | Ready |
| #247 | `91d4124` | C52: the solver's `transient()` checks its start argument | Same | Same | Ready (`handoff/ron.md:132`) |
| #248 | `ce5f6d7` | C45: a pull-up must return to a supply (stacked on #243) | Same | Same | Ready (`bassam/log.md:328`) |
| #249 | `9b52df0` | C48: inventory cross-checks (retired items, unreadable inventory; stacked on #246) | Same | Same | No review record found in `review/` (UNVERIFIED) |
| #250 | `161f79a` (updated 20:02:01 UTC) | S61: thresholds as settings with recommended ranges and hard limits (stacked on #244; merges `08a9ec9`) | CANNOT CHECK 38; header "the default settings (docs/cirkitt-designer.md 9.5, adjustable per D-334)" | Same | Round 3 re-check at `161f79a` (20:17 UTC): changes needed (R3-1 GUI tests, R3-2 SVG header); round 4 at `0425bd6` under re-check (`review/pr244-250-review-2026-12-22.md`). Q-192 with the owner |
| #251 | `4115f84` | Pi USB ground: a device on a Pi USB path shares the Pi ground unless isolated (stacked on #243) | Same | Same (no Pi placed) | Ready (`handoff/ron.md:132`) |

What the stack changes: no verdict on today's files. It closes false OKs that would appear once gauges, lengths, mains wires, a Pi or supplies are recorded (S58 to S61, #251). It adds the read-only LIVE view (#93) and the DCC scope (#92). It does not make Cirkitt check the decided test oval. That needs the test-oval wiring data (P5-511) and the hardware-library schema that the item J part sheets were written for (`review/part-sheets-item-j/`; cirkitt status section 4.3).

### Findings

**P5-501 (SAFETY). On the full layout the person who answers a run's prompts at KITT LINK's keyboard is not expected to see the train, and no role split is written.**
- What: every delivery run is a supervised live test (DR2, D-518). The person types the checklist, ON and GO at the Pi's keyboard, and never pre-answers them (`CLAUDE.md:56-58`). The drive's checklist asks "You can see the whole oval from this keyboard." The full layout is about 237 ft of main through several rooms (D-523), with a wellness room reversing section (D-554), so no single keyboard position is expected to see the route; to confirm with the layout study (D-543). `CLAUDE.md:56` requires two people and e-stop access on the full layout but assigns no roles, and L5 (D-522) puts a stop within reach along the route without saying who is there.
- Evidence: `CLAUDE.md:56-58`; `services/pi_services/supervised_drive.py:391`; `docs/beer-delivery-runs.md:158-159`, `:335`; D-518, D-522, D-523, D-554; `link_admin.py` `lap_key` (only developer mode passes keys to the lap).
- Recommendation: owner question PQ-502. Write the roles into the run procedure (P5-505) and into the full-layout commissioning report (D-534).
- D-527: the keyboard must be within one USB segment (5 m) of the Pi or a hub, or behind an active repeater (HW-3). The Pi and screen positions are open (Q-170, D-543; Q-184). UNVERIFIED for every candidate position.

**P5-502 (SAFETY). `CLAUDE.md` and `docs/SAFETY.md` still allow test-track live runs with no e-stop, against D-441 and D-509.**
- What: `CLAUDE.md:56-57` says "On the test track, one person and no e-stop are allowed", and `docs/SAFETY.md:63` says an emergency stop is not required on the test track. D-441 requires a latching TRACK POWER STOP, fitted and proven on the bench before the first live run, with no scope limit. D-509 requires an e-stop at every station and a master e-stop, with no scope limit. L5 (D-522) is the full-layout rule. P5-2 records that the test oval's only Pi-independent stop is the hand on the power cut. Ron's reading, to confirm with the wording PR: D-441 and D-509 apply on the test oval. The latching track power stop is required before the first live run there, and each station that runs on the test oval gets its D-509 e-stop before it moves under power. The hand on the power cut stays only as the supervised drive's accepted-gap stop (owner acceptance of 2026-12-11: `CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; not a D-id, P5-4) until the latching stop exists.
- Evidence: `CLAUDE.md:56-57`, `:66-70`; `docs/SAFETY.md:56`, `:63`; D-441, D-509, D-522; P5-2, P5-4.
- Recommendation: a `CLAUDE.md` and `docs/SAFETY.md` wording PR, approved by the owner at its head (safety rule text). No new decision is needed if the owner confirms the reading at that head. The same PR can record the 2026-12-11 acceptance by reference, as P5-4 asks.
- D-527: the latching stop is not physically possible as drawn (PA-1). Its design waits for the report (Q-181).

**P5-503 (SAFETY). Nine Phase 2 KITT LINK safety fixes are not on main.**
- What: these planned fixes are not in main's history by id, and the code lines they change still read as before:
  - S39: a damaged halt file still drops the latch. `load_halt` returns None (`link_occupancy.py:88-96`).
  - S46: assumed turnouts are still used as set (`link_layout.py:438`, `:470`; `kitt/layouts/oval-4x8/diagram.toml:23`).
  - S47: with no usable report (file missing or damaged), `read_report` returns None (`link_occupancy.py:120-141`), and the Throttle still falls back to last-seen FREE (`review/phase2-batch2-fix-prs.md:311-321`).
  - S48: assumed placement only in throttle debug (D-326).
  - S49: checked by eye in developer mode only, expiring, no preselection (D-321). The dialog still preselects (`link_monitor_gui.py:1304-1329`).
  - S50: the lap gate counts a port as free when holders could not be read (`link_monitor.py:1067`).
  - S54: `--log` and `--replay` refuse device paths.
  - S55: reloaded history still reaches the plan's layout state and the loco book (`link_monitor.py:193-194`); the occupancy engine's half of D-310 is built (`link_occupancy.py:374`).
  - S56: viewer pins.
- S51 to S53 merged (#228 to #230, D-475 to D-477) and S57 merged (#236, D-512).
- Evidence: `git log --grep` on `8f52c19` for each id; `review/phase2-batch2-fix-prs.md:245-255`, `:300-420`; the code lines above.
- Recommendation: land these before the Throttle is armed and before any live lap, drive or run (PQ-503 (a)). They are software fixes with owner decisions already in place (D-310, D-321, D-326, D-001).
- D-527: not applicable (software only).

**P5-504 (MAJOR). KITT LINK shows no state of any stop or latch that bypasses the Pi.**
- What: D-509 keeps every e-stop off the Pi, which is correct. The result is that KITT LINK cannot show whether the master e-stop, a station e-stop or the track power stop is pressed. It also cannot show whether a district has latched off, whether the Pi-alive expiry or a lined latch expiry has fired, or whether the elevator cut-out is open. KITT LINK's track power comes from the CSB1's last power report. After a cut of the CSB1's DC input as drafted, the CSB1 may stay up on USB VBUS and keep its last state (PA-1), so the screen can still read power ON while the rails are dead. A release can restore power with stored speeds (PA-1). The System tab draws the e-stop as a placeholder with "what it cuts: ?". Each Rev H station board will already read its own e-stop contact on J6 (D-509; P-32, P-49, PA-30), so the station state exists on a board with a Pi link; nothing reports it.
- Evidence: `link_monitor.py:63`; `link_system.py:325-340`; `docs/link-monitor.md:1134-1136`; `kitt-system.toml:73-85`; PA-1, PA-30, P-32, P-49; D-441, D-509.
- Recommendation: owner question PQ-501. Station e-stop states go over each station's J5 link as a message class in its D-545 (2) link spec, from the existing J6 input, with no new contact or input. The master stop and the track power stop each get a separate status contact on hut 0 Mega (HW-6). Every indication is shown as an indication only. The Pi may refuse a start while a stop reads pressed (it only refuses more); it never acts as the stop.
- D-527: no e-stop part is chosen. The master and track power stop contact blocks, the contact current, low-level contacts, two free inputs on hut 0 Mega and hut 0 Mega staying powered when the master stop is pressed are UNVERIFIED (HW-6). The station path adds no hardware; a station not on a Rev H (BOS-1, the hatches and the wellness room stop, whose boards are not designed) has no reporting path yet (UNVERIFIED).

**P5-505 (MAJOR). There is no written procedure for the operator's day, and the safe-start snapshot is not built.**
- What: no document covers start of day, the power-up order, recovery after a trip, reset after an e-stop, or shutdown at the end of the day. `docs/SAFETY.md:78-81` lists the "reset procedure" as missing. P5-1 covers only the first power-on (its ordered list is `system-review.md:420-440`) and P5-41 the cleaning. Safe-start steps 3 to 5 are not built: the written power-on rule and test, the last-known snapshot that KITT LINK writes (D-258), and the CHECKED gate (D-306, P5-52). Step 6 is the dispatcher, also not built. There is no `last_known` in `services/`.
- Evidence: `docs/SAFETY.md:78-81`; `docs/safe-start-design.md:212-247`, `:263-272`; D-258, D-306; P5-1, P5-41, P5-52; D-534.
- Recommendation: write `docs/operating-day.md` for the test oval with the steps and checks of figure (b). Add the e-stop reset and the trip recovery steps once Q-181 and Q-164 are answered. Build the snapshot writer and panel (D-258). Reuse the text in the D-534 commissioning report for the full layout.
- D-527: the power-up order needs every supply chosen (P5-19, P5-44, J-10). Partly UNVERIFIED.

**P5-506 (MAJOR). KITT LINK knows two links, and the decided test oval has five kinds of Pi link.**
- What: KITT LINK's link model is `csb1` at `/dev/ttyUSB0` and `rfid` (hut 0 Mega) at `/dev/ttyACM0`. usbmon watches the first CH340 (1a86:7523) found on the bus. The decided test oval's Pi links are:
  - the command station CSB1 (known);
  - hut 0 Mega (known);
  - a listen-only CAN gateway (D-400);
  - a Rev H J5 link per machine (D-333);
  - BOS-1 behind its own isolator (D-503).

  The booster CSB1 (D-440) has no Pi link: J114 is for flashing only (P-11) and it is flashed from a PC (PA-15). Its state can reach KITT LINK only as the command station reports it, and today its trips do not reach the Pi (P5-110). KITT LINK can show none of the three new links, so a silent link has no pane, no staleness label and no alarm source. usbmon capturing the wrong CSB1 (both share one USB id, D-545) is a risk only if the booster is ever plugged into the Pi, which PA-15 rules out.
- Evidence: `link_monitor.py:63-68`, `:1107-1108`; `link_usbmon.py:34`, `:111`; D-400, D-440, D-503, D-545; P-11, PA-15; P5-101, P5-110, P5-133.
- Recommendation: a link registry in KITT LINK keyed on the `/dev/kitt` names of D-545, with one pane or row per link, its own staleness, and usbmon bound to a bus and port path rather than the first CH340. Build it with the Alarms tab sources (P5-133).
- D-527: KITT LINK adds no device. The port count is PA-15. Whether the replacement command station CSB1's USB bridge has a serial number is UNVERIFIED (D-545 then falls back to labelled ports).

**P5-507 (MAJOR). KITT LINK's layout model cannot represent the decided test oval.**
- What: the oval layout folder has blocks and one detector, but no power districts (D-440) and no district-live source (D-395, D-412; P5-108). Every turnout is ASSUMED_CLOSED because `turnouts_reported = false`. No point contact from a node can reach it, because the CAN reader is not built (P5-115). Signals are computed on the Pi, while D-305 puts the real lamps on the nodes. LATCH and UNLATCH lines get a text meaning only (`link_decode.py:53`, `:164-173`); no latch state, expiry or Pi-alive state is kept or shown, and no test pins the decode (`review/kitt-link.md` finding 89).
- Evidence: `kitt/layouts/oval-4x8/diagram.toml:23`; `link_layout.py:438`, `:470`; `link_decode.py:53`; `docs/link-monitor.md:1128-1149`; D-249, D-305, D-395, D-400, D-412, D-440, D-441; P5-108, P5-125.
- Recommendation: add districts and their blocks, and each district's live source, to the layout folder. Keep and show latch state and the expiries from the CSB1's lines, with a test of the decode. Take turnout positions only from node point contacts through the CAN reader, with ASSUMED shown as unknown (S46). Show computed aspects as "computed", never as the lamps.
- D-527: depends on the node, CAN and district detector designs (item J, PA-26). UNVERIFIED until those are drawn.

**P5-508 (MAJOR). Commissioning covers only the occupancy sensors.**
- What: `docs/commissioning.md` gives steps for detectors, RFID readers, direction pairs and IR sensors, and says KITT LINK's wizard is not built. The following have no commissioning step or record:
  - e-stops and the track power stop (D-509, D-441);
  - district detectors (PA-26);
  - turnout nodes: point contacts, per-beam IR, keep-alive, CAN identity (J-6);
  - frog relays;
  - radios off on every layout board (D-553 (1)) and the Pi's Wi-Fi as a client (D-544 (3)), both of which the decisions say are checked at commissioning;
  - fixed USB names and identity (D-545);
  - machine passive safe states (D-540).

  The Cirkitt Test panel (#94) is to be closed and redone after C49 (D-537 (2)), and as written it knows only `mega:` detector channels (cirkitt status 1.6.2).
- Evidence: `docs/commissioning.md:1-117`, `:40`; D-534, D-537, D-540, D-544, D-545, D-553; `review/cirkitt-status-2026-12-22.md` section 1.6.2.
- Recommendation: a commissioning register for the test oval by device class (device, test, expected result, evidence, who as a role or initials, date in UTC), kept in the repo. The Cirkitt Test panel rework writes to it after C49, and the D-534 report extends it to the full layout.
- D-527: every test in it needs power (D-451). Paper only until then.

**P5-509 (MAJOR, extends P5-107). The Throttle's block protection depends on the occupancy engine inside the KITT LINK viewer.**
- What: P5-107 already asks for the occupancy logic in its own service, with KITT LINK only displaying it (`system-review.md:645`); that action is not repeated here. New for step 5: the Throttle window reads `occupancy_report.json` for block protection and the HALT gate (`throttle_gui.py:1475`, `:2016`), and the Throttle doc says KITT LINK must be running (`docs/throttle-design.md:18`). A stale report makes every block UNKNOWN (`link_occupancy.py:122-141`). Until S47 lands, a missing or damaged report still lets the dry-run Throttle use last-seen FREE (P5-503).
- Evidence: `throttle_gui.py:1475`, `:2016`; `link_occupancy.py:58-62`, `:120-141`, `:439`; `docs/throttle-design.md:18`; P5-107.
- Recommendation: do P5-107's action before the Throttle is armed or any automatic run uses occupancy, and land S47 first.
- D-527: not applicable (software).

**P5-510 (MAJOR). D-217 (the Cirkitt tab in developer mode) is not built and waits behind PR #127, which conflicts with main.**
- What: the Cirkitt tab is shown only with `--cirkitt-preview`, in any mode. C49 is to follow #127 (D-560; cirkitt status line 850). #127 (head `0e82468`, last updated 2026-12-13) targets `feature/bms-model`, not main, and GitHub reports it mergeable into that base. #100 and #125 were closed because #127 contains them (D-226, D-290). Retargeted to main `8f52c19`, `git merge-tree` reports conflicts in `docs/link-monitor.md`, `tests/unit/test_link_admin.py` and `tests/unit/test_link_monitor.py`. #144 (night mode, `5ba6c0d`) also conflicts with main (`link_monitor_gui.py`, `test_link_monitor.py`). The #94 rework waits for C49 (D-537 (2)).
- Evidence: `link_admin.py:45`, `:68-69`; `link_monitor.py:1118`; D-217, D-226, D-290, D-537, D-560; `gh pr view 127` (base `feature/bms-model`, MERGEABLE); `git merge-tree` results above.
- Recommendation: owner question PQ-504 (a proposal to amend D-560's C49 order).
- D-527: not applicable.

**P5-511 (MAJOR). Cirkitt's wiring model is the pre-fault single-CSB1 test track, so Cirkitt cannot check any part of the decided test oval.**
- What: see "Result on main" above. Six placeholder wires, 24 of 27 system links with no wires, 19 system devices in no wiring file, and 37 facts to record. The e-stop sits in the CSB1's 12 V lead, the form PA-1 shows does not latch. There is no booster, district, node, CAN, isolator, Rev H or BOS-1. P14 has no `net`.
- Evidence: headless runs on main and on each PR head (this section); `hardware/wiring/kitt-system.toml:73-85`, `:368-383`; `review/cirkitt-status-2026-12-22.md` section 3.3.
- Recommendation: a test-oval wiring data PR built from D-440 and the item J part sheets (`review/part-sheets-item-j/`). It records both CSB1, the three districts and PROG with their trip settings, the RailSync link, the 12 V node supply, the NODE-TC nodes, the CAN bus, the isolators and the Rev H boards, with P14's net. The e-stop goes in as Q-181's answer sets it. Then re-run checks, ERC and build, and keep each result in `review/`.
- D-527: Cirkitt checks only what the data records. Not able to check until the data exists.

**P5-512 (MAJOR). Cirkitt cannot yet do the D-527 checks, so the physical audit stays a manual job.**
- What: the hardware library records pins, pin types, voltage limits and some connectors, but no check reads connectors, logic levels, isolation ratings, port budgets or bus lengths. Each of these produced a SAFETY or MAJOR finding in the physical audit: PA-6, PA-15, PA-16, PA-17, PA-30 and PA-42. #251 adds the first isolation-domain rule (the Pi USB ground).
- Evidence: `review/cirkitt-status-2026-12-22.md` sections 4.1, 4.2, 4.6; #248 and #251 records in `review/pr248-251-review-2026-12-22.md`; PA ids above.
- Recommendation: after the library schema (cirkitt status step 5), add ERC rules in this order:
  1. connector collision: two mating connectors of one family and pin count on one board for different jobs (the PA-6 class);
  2. logic level between driver and receiver;
  3. isolation domain and barrier rating per link;
  4. USB port count and the shared 1.6 A budget;
  5. bus length per link type, with USB hub tiers counting each isolator (PA-16).

  Each rule is advice only (D-229) and reports CANNOT CHECK when a fact is missing.
- D-527: this is the tool D-527 needs. Not built.

**P5-513 (MINOR). The System tab shows the Pi as OK whenever KITT LINK runs, with no Pi health input.**
- What: `live_health` sets the Pi box to OK, reading "KITT LINK running", on any host. It does not read undervoltage (the Pi warns below 4.63 V, P-1), throttling, temperature, free disk, or whether the host is the KITT Pi. Already listed as a follow-up in the #245 review.
- Evidence: `link_system.py:328`; `review/pr93-245-review-2026-12-22.md` (#245 follow-ups); P-1.
- Recommendation: build the Pi box from evidence (undervoltage and throttle flags, the temperature source `pi_temp_bar` uses, free disk, host name). Show UNKNOWN when a reading fails, never OK.
- D-527: how the replacement Pi image exposes the undervoltage flags is UNVERIFIED.

**P5-514 (MINOR). The open KITT LINK design PRs predate the decisions that now bind them, and software stops are labelled like e-stops.**
- What: #130 (throttle panels, `01e7b8f`), #134 (throttle test lap, `3243512`) and #135 (LIVE TEST light, `c488fb7`) were last updated 2026-12-13. They predate D-295 (heartbeat), D-358 (UTC), D-441, D-497, D-504, D-509 and D-545. #130's STOP ALL is described as "the only immediate stop (track power off)". The Throttle window has an EMERGENCY STOP control (`docs/throttle-design.md:16, :22`). Both are software stops through a port owner, not D-509 e-stops, and P5-52 notes the Throttle's stop latch lasts only while its window is open. #135's light runs from the hut 0 Mega, an indication that works without KITT LINK, as P5-133 suggests.
- Evidence: PR #130, #134, #135 bodies and heads; `docs/throttle-design.md:16, :22`; D-295, D-358, D-441, D-497, D-504, D-509, D-545; P5-52, P5-133.
- Recommendation: refresh each design against those decisions before any build. Label every software stop on screen as a software stop (for example "STOP (software)"), with a line that the e-stops are the hardwired buttons. Keep #135 as the KITT LINK-independent indication for P5-133.
- D-527: #135's light needs a hut 0 Mega output and its own supply. UNVERIFIED until the design is refreshed.

### Owner questions

Asked only where no decision or open card covers the point. Not re-asked:
- Q-170, the KITT LINK screen and control enclosure positions: answered 'wait for the report', with two more locations each for the layout study to propose (D-543).
- PQ-118 (wired keyboard, Bluetooth off), in the report (D-544 (4)).
- Q-181 (track power stop), Q-184 (full-size machine links) and Q-192 (Cirkitt settings). Q-191 (feeder gauge) was answered at 20:13 UTC: 20 AWG accepted where the check shows WARN (D-566).
- PQ-115 on Q-163 (how occupancy reaches EX-RAIL), PQ-116 on Q-164 (districts), PQ-114 on Q-167 (Q-044 facts, deferred to after Phase 5, D-547).

Each question below offers 'Wait for stakeholder report' (D-526). That answer is recorded as deferred to the D-525 report, the item goes into the report as an open question with these options (D-533), and Ron's work continues without it.

#### PQ-501 (MAJOR) Should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

Why it is asked: D-509 keeps every e-stop off the Pi, which is right. As a result, nothing on the screen says which stop is pressed, and after a stop the CSB1 can keep showing its last power state (P5-504, PA-1). Each Rev H station board already reads its own e-stop contact on J6 under the D-509 design (P-32, P-49, PA-30), so the station states exist on boards with a Pi link; the master stop and the track power stop are read by no board.

- (a) Station states from J6, plus a status contact on the master stop and the track power stop.
  - How: each Rev H reports its J6 state as a message class over its J5 link, set in its D-545 (2) link spec; no new contact and no new input. The master stop and the track power stop each get a second contact block, electrically apart from the stop contacts, wired as one NC contact into one hut 0 Mega input (HW-6): pressed or a broken wire reads PRESSED; a stale hut 0 Mega reads UNKNOWN. KITT LINK shows the states on the System and Alarms tabs. The Pi only refuses a start while any stop reads pressed or unknown.
  - Pros: the operator sees which stop is pressed before resetting; a start is refused with a stop pressed; the station part needs no hardware.
  - Cons: two contact blocks and two hut 0 Mega inputs; firmware and link-spec work on every Rev H and on hut 0 Mega (D-545); low-level contacts needed (PA-30, HW-6); hut 0 Mega must stay powered when the master is pressed (UNVERIFIED, HW-6); BOS-1, the hatches and the wellness room stop have no reporting path until their boards are designed.
  - Effect on the rest: two inputs on hut 0 Mega (free inputs UNVERIFIED); one message class in each Rev H link spec; new Alarms sources (P5-133); no change to any stop circuit.
- (b) Station states from J6 only.
  - How: as (a) for the stations; the master stop and the track power stop are not shown.
  - Pros: no new contact or input anywhere.
  - Cons: the two stops that drop track power are not visible at the screen, and after a master stop the CSB1 can still show its last power state (PA-1).
  - Effect on the rest: hut 0 Mega unchanged.
- (c) Master stop and track power stop only.
  - How: as (a) for those two, on hut 0 Mega; station states stay on their own lamps at the station.
  - Pros: two inputs on one board; no Rev H firmware work.
  - Cons: a pressed station e-stop is not visible at the screen, although its board already knows it.
  - Effect on the rest: Rev H link specs unchanged.
- (d) No status to the Pi.
  - How: each e-stop has its own lamp or flag, and the operator walks the layout before a reset.
  - Pros: nothing added on the Pi side; nothing on screen can be mistaken for the stop.
  - Cons: the screen gives no help after a stop; relies on the written procedure (P5-505).
  - Effect on the rest: none.
- (e) Wait for stakeholder report.

Ron's advice: (a), on the test oval for the stops that exist there and on the full layout, where walking to every button over about 237 ft is slow. Never a stop path through the Pi (D-509).

#### PQ-502 (SAFETY) On the full layout, who watches the train during a supervised delivery run, and where do they stand relative to KITT LINK's keyboard?

Why it is asked: every run is a supervised live test (D-518). Its prompts are typed at the Pi's keyboard (`CLAUDE.md:56-58`). The route passes through several rooms, so no single keyboard position is expected to see all of it (P5-501). `CLAUDE.md:56` requires two people and e-stop access but names no roles.

- (a) Operator and escort.
  - How: the operator at KITT LINK types the prompts and watches the screen. A train escort walks with the train within reach of the route e-stops (L5) and calls or presses a stop. Both roles go into the run procedure and the D-534 report.
  - Pros: meets `CLAUDE.md:56`; works with any screen position; the escort's stop is hardwired.
  - Cons: two people for every run; the escort cannot answer prompts.
  - Effect on the rest: route e-stop spacing must suit a walking escort (L5); the screen position matters less (D-543).
- (b) One person who walks with the train.
  - How: the prompts are answered at the start, at a screen by the loading station, and the person then follows the train.
  - Pros: one person.
  - Cons: against `CLAUDE.md:56` (two people on the full layout); prompts during the run cannot be answered.
  - Effect on the rest: needs the owner to change the live-test rule.
- (c) Operator with wired route cameras shown on KITT LINK, plus the second person of `CLAUDE.md:56`.
  - How: wired USB cameras on the Pi (no wireless, D-344, D-553); the view goes on a KITT LINK tab.
  - Pros: the operator sees more of the route near the Pi.
  - Cons: USB 2.0 reaches at most about 30 m from the Pi (5 m segments through up to 5 hubs or repeaters, and each isolator counts as a hub tier, PA-16), while the route is about 72 m (237 ft, D-523), so cameras can cover only the part of the route within that reach; beyond it is not possible over USB, and any other wired camera link is UNVERIFIED. Video takes much of the bandwidth of the shared USB 2.0 ports that the board links use (PA-15). The cameras would sit beside track and 24 V wiring with no isolator, extending the Pi ground domain (PA-16). A camera is not a stop; still two people.
  - Effect on the rest: adds devices to the USB tally and hub tiers (PA-15, PA-16); a new view to build. The camera link is unaudited (L-99, PA-48), and main's `deploy/systemd/system/kitt-camera.service:2-6` waits for the network "so stream can be published", which conflicts with D-553 (4) if the stream is served to the network (not implemented; UNVERIFIED).
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### PQ-503 (MAJOR) Which KITT LINK work must be on main before the test oval's first live run?

Why it is asked: once the isolators are fitted (D-451), the supervised drive may run live under D-317 only after the B5/B6 shorts are fixed and recorded (D-323) and the S19 refusal in `lap_scheduler.py:672-704` is lifted for it by an owner-approved PR. KITT LINK today shows two links and none of the latches (P5-503 to P5-507).

- (a) The safety fixes plus the views the first run depends on.
  - How: before the first live run, land the nine Phase 2 fixes (P5-503), the link registry for the D-440 links with fixed names (P5-506), the latch and expiry display (P5-507), and the core of the Alarms tab with link-silent alarms (P5-133). The six owner questions in the Alarms design (`docs/kitt-link-alarms.md:123-134`) are on no card: they go to a card before the Alarms build, or the build uses the design's recommended answers pending the owner. The snapshot, commissioning register, station debug modes and throttle panels follow.
  - Pros: the operator sees every link and latch the first run uses.
  - Cons: several PRs before the first run.
  - Effect on the rest: the first live run waits for those PRs.
- (b) As (a), plus the last-known snapshot (D-258) and the commissioning register (P5-508).
  - How: those two are also built before the first run.
  - Pros: the whole operator day is supported from the first run.
  - Cons: more work first.
  - Effect on the rest: the first run is later.
- (c) Only the nine Phase 2 fixes.
  - How: the rest after the first run.
  - Pros: soonest.
  - Cons: no view of the CAN gateway, the booster's reported state or the latches; a lost link shows only as a quiet pane.
  - Effect on the rest: the first runs rely more on the written procedure.
- (d) Wait for stakeholder report.

Ron's advice: (a).

#### PQ-504 (MAJOR) Proposal to amend D-560's C49 order: may the developer-mode gate for the Cirkitt tab (C49, D-217) be built now from main, ahead of PR #127?

Why it is asked: D-560 records 'C49 still after #127', and D-516 lets #127 wait only on Ron's review and the owner's approval at its head. The new fact since D-560: #127 targets `feature/bms-model`, not main, and retargeted to main it conflicts in `docs/link-monitor.md`, `tests/unit/test_link_admin.py` and `tests/unit/test_link_monitor.py` (P5-510). The #94 Test panel rework waits for C49 (D-537 (2)). Option (b) is the order D-560 and D-516 already set; only (a) and (c) change it.

- (a) Amend D-560: C49 now from main; #127 later.
  - How: C49 from main; #127 gets a new head on top of it later.
  - Pros: D-217 met now; the Test panel rework can start.
  - Cons: #127 needs one more conflict fix later.
  - Effect on the rest: the Cirkitt tab is shown only in developer mode, and the flag tests (`tests/unit/test_link_admin.py:44-53`) change.
- (b) Keep D-560: refresh #127 onto main, then C49.
  - How: retarget #127 to main, resolve the conflicts, Ron's review, the owner's approval at its head (D-516), then C49. No new decision is needed; this is Ron's action under D-516 and D-560.
  - Pros: one order of work, as D-560 set it.
  - Cons: #127 is large (+573 -176) and removes the Wiring tab (owner's yes on record, V-001; approval at head still needed, D-516); D-217 waits longer.
  - Effect on the rest: C49 and the #94 rework wait for #127.
- (c) Amend D-560: close #127; C49 now.
  - How: keep the System and Wiring tabs as they are.
  - Pros: simplest.
  - Cons: drops the owner-approved BMS System view (Q-058, V-001).
  - Effect on the rest: reverses the Q-058 outcome.
- (d) Wait for stakeholder report.

Ron's advice: (a).

### Unverified items

1. Whether `LayoutState` ignores reloaded history (S55's plan-side half). `link_monitor.py:193-194` passes every event, history included, to `LayoutState.update`, while `link_layout.py:26` says every block starts unknown. Check: a unit test that reloads a CLEAR and reads the plan state.
2. usbmon capture through the Adafruit 2107 isolator. Check on the bench after D-451 (HW-5). A second CH340 on the Pi arises only if the booster is ever plugged into the Pi, which PA-15 rules out.
3. Whether the replacement command station CSB1's USB bridge has a serial number, for D-545's fixed names. Check with `udevadm info` on the Pi.
4. The screen model, its mains cord (H6), and the HDMI cable length to each candidate position (HW-2, D-543).
5. E-stop parts with a separate status contact block for the master stop and the track power stop; the chosen contact form (one NC contact per input, HW-6); low-level contact rating at 0.1 to 0.25 mA (`hardware/parts/arduino-mega-2560.toml:21`); two free inputs on hut 0 Mega. The board that reads a stop's status contact must stay powered when that stop is pressed; whether psu_mega is on the master stop's dropped circuit is UNVERIFIED (D-509, P-54). The reporting path for stations not on a Rev H (BOS-1, hatches, wellness room).
6. Linux CI at each Cirkitt PR head. The reviews record CI passing; this review ran Windows only.
7. #249's review record: none found in `review/`. Check Ron XVII's records or `bassam/log.md`.
8. #130's state after the owner approval row at `01e7b8f`: `handoff/ron.md:570` records it held for review changes (packet W-kitt-link-bms). Check its dashboard card for anything newer.
9. How the replacement Pi image exposes undervoltage and throttle flags (P5-513).
10. KITT LINK's GTK behaviour (tabs, lap terminal, Ctrl-C mapping, SIGHUP on close) was read from code only, not run.
11. The lap's 45 s self-stop on the CSB1 (`docs/supervised-drive.md:220`; `docs/lap-test.md:285`) is an EX-RAIL route on the flashed KITT sketch. The replacement CSB1s are not yet flashed with the KITT configuration (D-553 (2)). Check after the flash.
12. Whether the supervised lap keeps running its stop logic when KITT LINK's terminal widget stops reading its output (KITT LINK hung, lap alive). The lap has no watchdog thread (`supervised_lap.py:71`, `:630`, `:804`). Check with a simulated run whose pty is not drained.
13. Ron's reading that D-441 and D-509 apply on the test oval (P5-502). Confirm with the owner's approval of the wording PR.
14. The #250 head `161f79a` was run for verdicts only here; Ron's round 3 re-check of it followed (changes needed), and round 4 (`0425bd6`) is under re-check.

### For the stakeholder report (D-525)

The report should explain:
1. KITT LINK is the screen and the front desk, not a safety device. It shows, records, places orders and starts the supervised lap. It never opens a port and never powers the track. A remote session can only look (D-497). Use figure (a).
2. Every stop that protects people works without the Pi: master and station e-stops, the latching track power stop, district latch-off, the Pi-alive expiry, node keep-alive, the elevator cut-out and passive safe states. Show which of these are designed and which are not (Q-181 open, PA-30, P5-40), and that on the test oval today the stop is a hand on the power cut, under the owner's acceptance of 2026-12-11 for the supervised drive.
3. The beer chain as the operator sees it. An order is placed at KITT LINK in person or at BOS-1 (D-501) and goes into the queue. The run service (not built) checks the gates. EX-RAIL on the CSB1 moves the train only through confirmed turnouts and clear blocks: this is the requirement (D-249, D-001). How block occupancy reaches EX-RAIL is not designed (P5-107) and is open with the owner (Q-163, PQ-115). The elevator loads with its cut-out (D-506), the train delivers, and the person types TAKEN (D-511). KITT LINK only reads the run. Use figure (b) for the operator's day around it.
4. The options in PQ-501 to PQ-504: e-stop indication, full-layout supervision roles, the KITT LINK work order before the first live run, and the Cirkitt gate (a proposed amendment to D-560), each with how it works, pros, cons and effect.
5. The open items that touch KITT LINK from other cards, with their partial answers (D-533): Q-170 (screen and enclosure positions, D-543), PQ-118 (keyboard), Q-181, Q-184, Q-192; Q-191 decided (D-566).
6. The physical constraint on any screen position: KITT LINK's screen is wired to the Pi by HDMI and its keyboard by USB (5 m per segment, at most 5 hub tiers, or an active repeater), because the Pi takes no network viewer (D-544, D-553). This bounds every location the layout study proposes (D-543).
7. Cirkitt: what it checks today (gauge, drop, trip, ERC, build lists), that it reads the pre-fault test track and checks nothing of the decided oval, what the open stack adds, and what it needs to become the D-527 check tool (the test-oval data PR and the library schema).
8. The fail-safes, in plain words. A lost link stops the run that owns it. Closing KITT LINK stops a lap running in its terminal (stop sequence) and starts nothing. A hang stops nothing. A stale occupancy report makes every block UNKNOWN. Until S47 lands, a missing or damaged report still lets the dry-run Throttle use last-seen FREE (P5-503). The hardwired stops act at any step.
