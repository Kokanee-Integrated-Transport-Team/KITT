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
