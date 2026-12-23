## C. Power, protection, the 2026-12-15 incident, and the fail-safes

**Status of this section.** Under D-569 (amends D-525; the owner's words in a session, to confirm with a dashboard row) each open power option, each proposal and each piece of Ron's advice in this section also states its effect on growth of the full layout beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501), in a line headed "Expansion (D-569)"; safety rules and D-527 come first. Nothing in KITT is powered: the power ban of D-215, as amended by D-451, stands. Everything below is a paper design or a desk audit unless it says otherwise. A statement marked UNVERIFIED was not read from a maker's document or measured.

**How facts are cited.** The identifiers and citation short forms (SR:n, FS and the others) are listed under "How to read this report". Code and documents on main are cited at 8f52c19; the files cited are unchanged at 01e24ed (PR #92, approved by the owner at d9681d9 (D-565), merged at 20:46 UTC 2026-12-22 (13:46 Vancouver, UTC-7) as 01e24ed (D-570); the cited files were compared between the two commits for this revision and show no change).

**Status words used in the tables.** Done: in place and recorded. Decided, designed: the owner decided it and a design exists on paper. Decided, not designed: decided, with no design yet. Open: no decision.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: DCC; CSB1; District; Trip; EX-RAIL; BD20; Pi; Mega 2560; Rev H, J5; 0 V, earth, floating; GFCI; USB isolator; E-stop; Track power stop; Latch; Keep-alive; Passive safe state; Test oval; Full layout; Phase 1; PD-1 to PD-5; Full-layout turnout names; E1, E2, E3 (enclosure positions); K receptacles, N17; PROG, MAIN, BOOST; MAX_CURRENT; AUTOSTART, POWEROFF; Hiccup, OVP.

### C.1 The 2026-12-15 electrical incident

#### C.1.1 What happened

The owner's account (D-206, recorded 05:42 UTC 2026-12-19 (22:42 Vancouver 2026-12-18, UTC-7), and the facts on card Q-041 recorded in family/H2-find-120v-fault.md:13-29):

1. The track was being vacuumed with the handheld part of a vacuum cleaner: a removable wand with a powered brush head.
2. The vacuum was plugged into a wall outlet, on mains power (D-319 (a)). It was running.
3. A metal piece that brings power to the wand or the brush head touched the rail, probably one rail.
4. There was a spark at the feeder wire connection to the CSB1, and visible burn damage on the CSB1 board.
5. The CSB1's own power supply was not connected: its barrel jack was unplugged.
6. The connections at the time were: rails to the CSB1; CSB1 to the Pi by USB; Pi to a power bar to the wall outlet; Pi to the hut 0 Mega by USB. The HDMI display (AVC VTF-6510) was connected to the Pi.
7. Locomotive 6313 was on the track.
8. No person was touching the layout, the Pi or the vacuum's metal parts. Nothing tripped, as far as is known. Whether the vacuum's outlet was a GFCI outlet is not known (D-319 (b)).
9. The wand and brush head were thrown away (D-208), so they cannot be examined.

The time of day of the fault is not recorded.

#### C.1.2 What was connected and what was damaged

From family/H6-check-connected-equipment.md:9-22 (task H6, open, not assigned). Ron has verified none of these states on hardware.

| Item | State recorded | Check before reuse |
|---|---|---|
| EX-CSB1 (command station) | Burnt; replaced (D-384, D-402: two new CSB1 approved) | None; kept for the record until H2 is closed |
| Raspberry Pi 5 | Red LED only; NVMe drive to recover (H1) | Replaced (D-401: Pi 5 16 GB and M.2 HAT+) |
| Arduino Mega 2560 (hut 0) | Pin test passed on 2026-12-16 (67 of 68 pins) | Re-flash (H4) |
| NCE BD20 | Bench test passed on 2026-12-16 | DCC test after power returns |
| Locomotive 6313 | On the track during the fault; untested | Inspect, then test the decoder on a programming track |
| Track and feeders | Spark at the feeder connection to the CSB1 | Inspect for burn or melt damage; continuity and isolation between the rails |
| USB cables (CSB1 to Pi, Pi to Mega) | In the fault path | Inspect; replace if in doubt |
| Pi power supply (CanaKit, model not recorded) and power bar | On the Pi side of the path | Inspect; record make and model. Ron advises replacing the supply regardless (P5-12; Q-131, PQ-4, open, C.3.10): a functional check cannot show a degraded internal insulation barrier |
| CSB1's own supply (psu_csb1) | Unplugged, probably not in the path | Inspect; confirm rating against the new CSB1 |
| Genesys USB hub; Logitech receiver | On the Pi side if plugged in (to confirm) | Confirm; test on another computer |
| HDMI display and HDMI cable | Connected; the likely return path to earth | Record whether the power cord is 3-prong; inspect; test on another computer |

P5-53 adds four items that H6 does not list: the Pi's Active Cooler, its SSD and its Turbine case (reused under D-401 only after each passes H6), and the hut 0 Mega's sensor shield. P5-53 also records that H6 cannot pass in full while nothing is powered: the BD20 DCC test and 6313's decoder test need power. The owner was told this on Q-126 before choosing D-451. This report proposes that the BD20 and 6313 stay off the layout at the first power-on and are tested in a later step; no decision records that yet.

**Expansion (D-569).** No effect on growth beyond D-554; advice unchanged, because the H6 checks and this proposal concern only equipment from the 2026-12-15 fault and the test oval's first power-on (P5-53). Ron's advice to replace the old Pi supply is set out with its expansion result in C.3.10.

#### C.1.3 The cause as recorded, and what is UNVERIFIED

![Figure C1. The 2026-12-15 fault path as recorded, and where mitigations M1 to M7 break it (M8 to M14 in C.1.5)](fig/C1-incident-path.svg)

Figure C1: fig/C1-incident-path.svg.

The protection study for Q-011 (SR:15-69, 2026-12-19) reads the fault as two separate failures:

1. **A mains source reached the rail.** 120 V from the vacuum's wand or brush-head power contact touched the rail (D-206, D-319 (a)).
2. **The low-voltage system gave that source a path back to earth.** Damage needs a return path. With the CSB1's barrel jack unplugged, its only connections were the rails and the USB cable to the Pi. Ron's reading (H2, not verified) of the path: rail, CSB1 track output, CSB1 circuitry, USB 0 V, Pi, HDMI cable shield, the display's earthed cord (if 3-prong), building earth, back to the source (SR:24-28). The CSB1 burned where the current entered; the Pi was in the path.

The study's consequence for people (SR:31-33): a rail at 120 V is a shock hazard to anyone who touches it and something earthed, whatever the layout's wiring. Only a device on the source's own outlet limits that.

What is recorded as fact, and what is UNVERIFIED:

| Point | State | Source |
|---|---|---|
| Source of the 120 V: the vacuum's wand or brush-head power contact | Owner's account; recorded | D-206, D-319 (a) |
| One rail or both | "Probably one rail" | Q-041 (H2:24) |
| GFCI on the vacuum's outlet at the time | UNVERIFIED (owner "not sure"); task H-GFCI-check | D-319 (b) |
| Whether a GFCI has been fitted since | UNVERIFIED | D-319 (b); SR:443 |
| Return path through the HDMI display to earth | Ron's reading, UNVERIFIED. It depends on the display's power cord being 3-prong; if it is not, the reading "is wrong and needs another look" | SR:59; H6:22 |
| Whether a GFCI on the vacuum's outlet would have tripped | Probably, if the current returned through earth (Ron's reading). If that outlet was already GFCI and did not trip, the return path was not earth and the reading is wrong | SR:39 (option 1) |
| Pi supply model and earthing | Not recorded; the new official 27 W supply has a two-pin plug | Q-041; PA-56 |
| Whether the CSB1 itself would survive with isolators and a floating supply | Not established | SR:41 (option 3) |
| H2 (find the 120 V fault) | Open: cause reported, fix items 1 and 2 done, items 3 and 4 open | family/H2-find-120v-fault.md:3 |

#### C.1.4 What was decided after the incident

| When | Decision | What it says |
|---|---|---|
| 2026-12-19 | D-208 | The vacuum was thrown away. Unplug everything when vacuuming. |
| 05:42 UTC 2026-12-19 (22:42 Vancouver 2026-12-18, UTC-7) | D-206 | The owner's account of the cause (C.1.1). The power ban stays. |
| 06:48 UTC 2026-12-19 (23:48 Vancouver 2026-12-18, UTC-7) | D-215 | Power returns only when (1) the H6 checks have passed and are recorded and (2) Q-011 (GFCI and USB isolation) is decided. Each power-on needs the yes of the owner or the person at the hardware. |
| 00:43 UTC 2026-12-20 (17:43 Vancouver 2026-12-19, UTC-7) | D-264 | A new board may be powered on its own bench supply, unconnected to the layout, the CSB1 or the Pi. |
| 00:47 UTC 2026-12-20 (17:47 Vancouver 2026-12-19, UTC-7) | D-267 | Nothing is wired to the Pi's GPIO header. The Pi connects to other boards only through its USB ports, each behind a USB isolator. |
| 06:41 UTC 2026-12-20 (23:41 Vancouver 2026-12-19, UTC-7) | D-319 | The vacuum was on mains. Whether a GFCI is fitted is unknown. |
| 07:09 UTC 2026-12-20 (00:09 Vancouver, UTC-7) | D-327 | Q-011 option A: GFCI on the outlet mains tools use near the layout; USB isolators CSB1 to Pi and Pi to Mega, with the CSB1 and Mega supplies floating; a plug-in feeder connector at the CSB1, unplugged before cleaning. |
| 07:26 UTC 2026-12-20 (00:26 Vancouver, UTC-7) | D-331 | GFCI also on the whole layout's mains supply (Q-012). |
| 02:51 UTC 2026-12-21 (19:51 Vancouver 2026-12-20, UTC-7) | D-401, D-402 | Replacement Pi 5 and two replacement CSB1 approved for purchase. |
| 07:02 UTC 2026-12-21 (00:02 Vancouver, UTC-7) | D-436 | The feeder-unplug rule covers every mains tool that touches the track (soldering iron, rotary tool, heat gun). |
| 07:14 UTC 2026-12-21 (00:14 Vancouver, UTC-7) | D-441 | After a trip the district latches off; a latching TRACK POWER STOP proven on the bench before the first live run; a CSB1-side Pi-alive expiry. |
| 16:51 UTC 2026-12-21 (09:51 Vancouver, UTC-7) | D-451 | Amends D-215: power returns when the USB isolators are procured; GFCI is required for the full layout, not before the test oval's first power-on. Ron's reading, confirmed by the owner's row on Q-141 (00:46 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7)): procured means bought and fitted in line, each supply's 0 V confirmed floating; H6 still applies to anything from the fault that is powered again; every power-on needs a yes; the feeders are unplugged before any mains tool touches the track. |

Ron's advice on Q-126 was a stricter condition (protection fitted and tested, GFCI included, H2 settled); the owner chose D-451. Ron's note recorded in D-451: the isolators protect the Pi and the boards, not people (P5-24); on the test oval without a GFCI, D-436 (feeders unplugged for any mains tool) is the protection against a repeat of the D-206 fault, that is, against the damage to the equipment. It does not protect a person (C.1.6).

**Expansion (D-569).** No effect on growth beyond D-554. Ron's advice on Q-126 is superseded by the owner's D-451 and is not an open recommendation; the decisions in this table are rules that apply again to every item added, as C.1.5 sets out for M1 to M14.

#### C.1.5 Mitigations and their status

| Id | Mitigation | Acts on | Traced to | Status on 2026-12-22 |
|---|---|---|---|---|
| M1 | Vacuum removed; unplug to vacuum | The source | D-208 | Done |
| M2 | GFCI on the outlet that mains tools use near the layout | The source's outlet; the only item that protects people | D-327 item 1; D-451 | Decided, not designed. Not required before the test oval's first power-on; required for the full layout (D-451; D-522 L7). No device chosen (PA-41) |
| M3 | Feeders unplugged at the CSB1 before cleaning and before any mains tool touches the track | The path into the CSB1 | D-208, D-327 item 3, D-436 | Rule done: written on main in docs/SAFETY.md:66-71 (P5-41). Plug-in connector not fitted; each CSB1 output needs a pigtail to a terminal block (PA-23) |
| M4 | USB isolator between the CSB1 and the Pi | The path into the Pi | D-327 item 2, D-267; condition of D-451 | Decided, designed. No purchase yes is recorded and the part is on no order list (P5-20); this is the D-451 condition for power to return. The board's chips are ADuM4160 and ADuM5000, not the ADuM3160 named in SR:41; no barrier rating read (PA-14) |
| M5 | CSB1 and Mega supplies floating (0 V not tied to earth) | The path to earth | D-327 | Decided, not designed. CSB1 supplies not chosen (P5-19); only the GST40A12 node supply is confirmed floating from its datasheet (P5-22) |
| M6 | USB isolator between the Pi and the hut 0 Mega; isolators on the CAN gateway and BOS-1 links | Other paths into the Pi | D-327 item 2, D-400, D-503, D-520 | Decided, designed. Hut 0 isolator: no purchase yes, on no order list (P5-20); it is part of the D-451 condition. Gateway isolator: on the D-403 order list (P5-20). BOS-1 isolator: purchase approved (D-520, 03:07 UTC 2026-12-22 (20:07 Vancouver 2026-12-21, UTC-7)). Delivery of any of them is not recorded |
| M7 | Pi links by USB only, nothing on the header | Paths that bypass M4 and M6 | D-267, D-333 | Decided. PR #189's elevator firmware still wires J5 to the Pi header (P5-13); PA-29 shows that lead would damage a Rev H isolator |
| M8 | Every board on its own certified supply, USB for data only | Back-feed and shared 0 V | D-242, D-333 | Decided. Hut 0 supply not chosen (P5-23); the turnout nodes share one 12 V supply under D-403 and D-408, open on Q-132 and Q-187 (C.3.2) |
| M9 | H6 checks of everything from the fault before it is powered again | Damaged equipment | D-215 condition 1; D-451 reading (2) | Open; not assigned. The BD20 DCC test and 6313's decoder test need power, so H6 cannot pass in full before power returns (P5-53) |
| M10 | Replacement Pi and CSB1; Pi supply replaced | Damaged equipment | D-401, D-402; P5-12, Q-131 (PQ-4) | Purchases approved. Delivery not recorded (UNVERIFIED). Replacing the old Pi supply regardless of H6 is open: Q-131 (PQ-4) answered "Not yet" (C.3.10) |
| M11 | Fuse or current limit in each track feeder | Feeder wiring | SR:42 (option 4a); PA-2; D-566 | MAX_CURRENT to be set explicitly in both CSB1 builds (P5-19, PA-2); feeder size decided (D-566). No feeder fuse decided |
| M12 | A written first power-on procedure | Order and checks at power-up | P5-1; D-451 | Open: not written (C.2.8) |
| M13 | A yes for every power-on | People | D-215, D-451 | Decided |
| M14 | Certified products only, one supply per job, a fuse per branch, no home-built mains wiring | Product quality | Q-012; Q-130 (PQ-5) | Open. Q-012 was answered "Not yet" on 2026-12-20; the re-ask is Q-130, deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7) until Ron's proposal after Phase 5, which is this report (C.3.9) |

Not adopted: a TVS diode across the CSB1 track output (SR:43, option 4b). Against sustained 120 V it conducts every half cycle and fails; it is not proposed without a design and a bench test.

**Expansion (D-569).** None of M1 to M14 sets a ceiling on growth beyond D-554; each is applied again to every item added, so the advice is unchanged. What each added item needs: M3, a pigtail and terminal block per added CSB1 output (PA-23; TB-1 to TB-5 at full build-out, SR:3236); M4 and M6, a USB isolator on every added Pi link (D-267) and a port on a self-powered hub (PA-15, C.2.7); M5 and M8, a floating certified supply per added board (D-242, D-327), which adds leakage to its GFCI (M2, C.3.5); M11, MAX_CURRENT set on every added output (PA-2); M14, the same rule for every added supply (C.3.9).

#### C.1.6 If the same fault happened after power returns under D-451

This is Ron's reading of the design, not a test.

- **The Pi and the display.** With M4 in line and the CSB1 supply floating (M5), the path through the Pi and the display is broken. The current would be limited to leakage (SR:41). Whether the new CSB1 survives is not established.
- **People.** No device protects a person from a mains tool on the test oval until the GFCI of D-327 item 1 is fitted, and D-451 does not require it before the first power-on (D-436: GFCI requirement added later). M3 keeps the CSB1 and everything behind it out of the fault path (SR:44, option 4c); it does not limit a shock. A mains tool that touches a rail, with the feeders connected or not, puts 120 V on that rail, and a person touching that rail and something earthed is exposed (SR:31-33). D-451's note says the same: the isolators protect the Pi and the boards, not people. The remaining protection for people is procedural: battery tools where they exist (Ron's advice on Q-136, PQ-14) and D-208 (unplug to vacuum).
- **Other mains tools.** D-436 extends M3 to soldering irons, rotary tools and heat guns. Ron's advice on Q-136 also preferred battery tools where they exist (PQ-14, SR:407-412); the owner added "GFCI requirement later".
- **On the full layout.** GFCI is required (D-451). Its grouping and leakage budget are open (C.3.5).
- **Expansion (D-569).** No effect on growth beyond D-554 from this reading or from Ron's advice on Q-136 (battery tools, PQ-14); advice unchanged, because both concern how a mains tool reaches the rail, which does not depend on the size of the layout. A longer route has more rail that a mains tool can touch; D-436 and D-208 apply to all of it.

### C.2 Power and protection as designed

Sources: system-review.md Phase 5 step 1 (SR:129-470) and the physical connections audit (SR:1277-1883, D-527). Existing figures: review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures) (wall to every board, with connector and voltage on each line) and review/physical-audit/isolation-domains.svg (every ground domain, every barrier and every conductive join).

![Figure C2. Test oval power: supplies, ground domains, isolation barriers, the track power stop and the e-stop](fig/C2-power-domains.svg)

Figure C2: fig/C2-power-domains.svg.

#### C.2.1 How power is arranged

Mains enters through a switched power bar. GFCI protection is decided for the outlet that mains tools use (D-327 item 1) and for the layout bar (D-331); D-451 requires it on the full layout. Every board has its own certified plug-in supply, and USB is used for data only (D-242, D-333). The CSB1 and Mega supplies float (D-327). The Pi reaches the command station CSB1, the hut 0 Mega and the CAN gateway only through USB isolators, and reaches the turnout nodes through an isolated CAN network (ISO1042 transceiver at each node, SH-C30G gateway; D-327, D-400, D-408). The CSB1 is the sole authority for track power (D-001), with a BD20 on the red feeder of each block (D-213). A district counts as live only on fresh DCC proof from a tap at the far end of its bus, upstream of the BD20s (D-395, D-412). Each Rev H machine runs from its own 24 V supply and links to the Pi only through J5 (D-333) (SR:137).

In the paper design every decided path from a rail to the Pi crosses at least one barrier. None of these barriers protects people (SR:137; P5-24).

#### C.2.2 Supplies

Condensed from SR:150-171 and the power sums of the physical audit (SR:1598-1622).

| Supply | Feeds | Output and connector | 0 V to earth | Status |
|---|---|---|---|---|
| Raspberry Pi 27 W supply | Pi 5, its USB devices | 5.1 V 5 A, USB-C; two-pin plug | Not earthed; the Pi is earthed only through a 3-prong display cord, if any (PA-56) | Approved with D-401 unless the old unit passes H6; Ron advises replacing it regardless (Q-131, PQ-4, open "Not yet", C.3.10) |
| Command station CSB1 supply | CSB1 logic, main district output, programming track | DC into the J201 barrel jack (rated 5 A, 24 V); 14 to 16 V advised (P5-19) | Floating required (D-327) | Not chosen |
| Booster CSB1 supply | Booster logic, districts A1 and A2 | As above | Floating required | Not chosen. Two outputs at the default 5 A trip can draw about 10 A through the 5 A jack (PA-2); MAX_CURRENT 2250 mA or less per output fixes it |
| MEAN WELL GST40A12-P1J | Turnout nodes T1 to T4 | 12 V 3.34 A 40 W, 2.1 x 5.5 mm plug | Floating per datasheet ("-V not connected to AC FG") | On the order list. Undersized: about 58.7 W worst case for four nodes (J-10); open on Q-187 |
| psu_mega | Hut 0 Mega, BD20 light 1 | 7 to 12 V into the barrel jack | Floating required | Not chosen (P5-23). The isolator's 100 mA cannot run the Mega |
| psu_acc | EPICAC lamps | 5 V | Floating required; its 0 V joins the Mega's (inventory.toml:298) | Not chosen |
| Hub supply | USB hub H1 (J5 adapters, BOS-1) | Not chosen; must be a self-powered hub of 7 or more ports (PA-15) | Unknown | Not chosen |
| Rev H 24 V (one per machine) | Elevator, fridge, unloader, wall lift | 24 V; board fuse F1 3 A slow-blow | Floating not stated | Not chosen; motor currents not recorded (P5-44) |
| Fridge compressor relay box | Donor compressor, 120 V | Unnamed plug-in relay box | Earthed cord not stated | Open; D-377 statement of mains and refrigerant handling not met (P5-11) |

**Expansion (D-569).** The advised settings (14 to 16 V CSB1 supplies, P5-19; MAX_CURRENT 2250 mA or less per output, PA-2) apply per board and do not limit growth; advice unchanged. Growth adds supplies, not load on an existing one, except two items: the 12 V node supplies (sized per zone, C.3.3) and the hub supply, whose port count grows with added stations and BOS units (C.2.7). Every added supply adds leakage to its GFCI (C.2.4, C.3.5).

#### C.2.3 Isolation between the CSB1, the Pi and the Megas

The decided ground domains and barriers (P5-24, SR:234-247, corrected by PA-14 and PA-42):

The letter in brackets is the domain label used in Figure C2 and in review/physical-audit/isolation-domains.svg. Domain labels are not turnout names: the test oval's turnouts T1 to T4 are a different thing from domains [T1] and [T2].

| Domain | Figure C2 label | Contents |
|---|---|---|
| 1. Track | [T1] CS track and [T2] booster track | Rails, buses, frog feeds, the DCC tap inputs, CSB1 0 V. The command station track and the booster track are separate supplies, but loco wheels join them at every district gap (PA-42). |
| 2. Turnout nodes | [N] | The 12 V node supply secondary, the four turnout Megas, servos, lamps, reader and contact leads. |
| 3. CAN island | [C] | ISO1042 bus side at each node, the Cat5e chain, the SH-C30G gateway's CAN side. |
| 4. Hut 0 | [H] | Hut 0 Mega, psu_mega, BD20 light 1, EPICAC, psu_acc. |
| 5. Pi | [P] | Pi, display, hub, the upstream side of every isolator. |

| Between | Barrier | Rating recorded |
|---|---|---|
| Track and turnout nodes | 6N137 optocoupler on the DCC tap; frog relay coil to contact; BD20 transformer (that the BD20 adds no connection is to confirm, SR:62) | 6N137 5,300 V rms (Vishay) or 5000 VAC rms (onsemi); relay and BD20 not recorded or not published |
| Turnout nodes and CAN island | ISO1042, in parallel with the R1SX-0505 isolated supply | ISO1042 1060 Vrms; R1SX 1 kVDC (PA-42) |
| CAN island and Pi | SH-C30G, then Adafruit 2107 isolator | SH-C30G not rated (PA-44); 2107 not read (PA-14) |
| Track and Pi; hut 0 and Pi | Adafruit 2107 isolator | Not read. The records named the ADuM3160 at 2,500 V rms; the board uses ADuM4160 and ADuM5000 (PA-14) |
| Command station and booster | TLP2361 optocoupler on the booster's RailSync input (J110) | Not in the barrier table. The RailSync input resistor R115 is overdriven at 12 to 16 V (PA-24): an external series resistor of about 1.8 k, 0.25 W is required at J110 |

Physical joins that must not be made (P5-24, PA-7, PA-57, P5-9):

- No conductor joins the track domain to any other domain (P5-24 action).
- Domains 2 and 4 join if one BD20 output is wired to both a turnout Mega and hut 0. Which board reads each BD20 waits for this report (D-541, Q-178 part 6).
- A USB lead from the Pi or a PC into a turnout Mega on the layout joins the whole node 0 V group to that host. D-439: installed turnout Megas are flashed on the bench only, with the 12 V, DCC tap, frog feed and CAN unplugged; PA-57 adds unplugging the node 5 V link.
- A USB-C lead from a Rev H board's ESP32-S3-Zero to the Pi or a hub bypasses its ISO7742 isolator and back-feeds about 4.6 V into the host (PA-7).

What isolation does and does not do: it stops a track-side fault or a ground difference from reaching the Pi and breaks ground loops. It is equipment isolation, not a certified barrier for people, and it works only if nothing else ties the track side to the Pi or to earth (SR:41).

**Expansion (D-569).** The domain scheme has no ceiling: an added booster joins domain 1 through its J110 RailSync input and needs the external series resistor of PA-24 (about 4.8 mA each, so each added booster adds about 4.8 mA to the RailSync output, SR:3106 item 5); an added turnout or monitor node joins domains 2 and 3 through its own 6N137 tap and ISO1042 (D-408); an added Pi link needs its own isolator (D-267). Advice unchanged. Growth does raise the number of places where a forbidden join can be made (a BD20 output wired to two boards, a USB lead into an installed node), so the rules above apply to every added board.

#### C.2.4 GFCI

- **Decided.** A GFCI on the outlet that mains cleaning tools use (D-327 item 1) and on the layout's switched power bar (D-331). D-451: GFCI is required for the full layout, not before the test oval's first power-on. D-522 L7 (03:24 UTC 2026-12-22 (20:24 Vancouver 2026-12-21, UTC-7)): GFCI covers the full layout; only the number of GFCI devices is open.
- **Fitted today.** UNVERIFIED (D-319 (b), task H-GFCI-check). The cleaning procedure on main states that no GFCI is fitted or confirmed (docs/SAFETY.md:70-71).
- **Leakage.** Each plug-in supply leaks a little current to earth, and a GFCI sees the sum. The GST40A lists up to 0.75 mA at 240 V; its 120 V figure is not stated (about half by scaling, UNVERIFIED). Ten to fourteen mains items may share the layout GFCI (P5-21). At full build-out, seven to nine GST supplies alone reach about 2.6 to 3.4 mA against a trip of about 4 to 6 mA (P5-415; both figures UNVERIFIED). Every supply added for growth beyond the build-out adds to that sum (D-569). No 120 V leakage register exists.
- **Effect of a trip.** A trip drops everything on that GFCI at once, including the Pi; a reset re-powers everything together. A GFCI reset counts as a power-on that needs the D-215 yes, and nothing may move on power-up (P5-21).
- **Full layout.** The supplies sit on circuit N17 with four K receptacles at 2400 mm above the floor (FS:145; breaker size not read). A plug-in GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41). D-542: no receptacle changes in the fit-out for now, so the floor-level GFCI receptacle for the fridge and a receptacle at the enclosure are not in scope (P5-415). The grouping is open (C.3.5).
- **Expansion (D-569).** Growth adds GFCI leakage (see Leakage above) and may add GFCI points. The layout study's receptacle advice already names two Phase II receptacles: one near the arrival loop (about X 45, Y 30) and a K receptacle near X 15, Y 24.5 for the oval's west end (layout study section 8, items 1 and 5; FS:746, :756-757). Both are outside the fit-out for now (D-542; Q-172 answered "neither for now"). The decided GFCI rule (D-451, D-522 L7) does not change; Q-129 (C.3.5) decides the number of devices, and option (c) there is the one that scales.

#### C.2.5 Current limits, fusing and wire

| Item | Value | Status and source |
|---|---|---|
| CSB1 software trip | MAX_CURRENT, default about 5 A per output; KITT's setting is commented out | Set it explicitly in both builds: 2250 mA or less per output on any board with two outputs in use (PA-2; SR:3103) |
| CSB1 hardware trip | DRV8874 6 A minimum, 10 A typical, within about 3 us; retries every 2 ms in hardware | Fixed by the chip (J-7) |
| CSB1 J201 barrel jack | 5 A, 24 V | Limits each board's two outputs plus logic (PA-2) |
| Feeder wire | 20 AWG accepted where Cirkitt's check shows WARN; 24 AWG not used; 18 AWG was Ron's advice | Decided (D-566); the cable's real rating to be confirmed from the maker's datasheet before installation; the CEC governs in BC (UNVERIFIED). The Cirkitt check that reads WARN is in open PR #242, not on main (C.3.8) |
| District bus | 14 AWG twisted, one unbranched run per district, taps at the far end | Proposed (SR:3086-3109); far-end coin test is a commissioning gate: short current at least twice the trip setting (P5-19) |
| CSB1 track terminals | Accept 16 to 28 AWG | A pigtail to a terminal block per output (PA-23) |
| Turnout node fuse | 2 A fast-blow at each node | Proposed (JQ-1 (a), P5-409); not selective against a shared hiccup-mode supply (J-13) |
| Frog relay contacts | A short reaches 6 A minimum, 10 A typical before the hardware trip | State 10 A DC or more (P5-46); the frog relay rating waits for this report (D-541 (7), JQ-6, C.4.8) |
| Rev H board fuse | F1, Littelfuse 0452003, 3 A slow-blow | On the board (PR #160); about 2.3 A left for the motor (SR:1612) |

**Expansion (D-569).** The values above are set per output, per node or per board, so each added item takes the same value and none sets a ceiling; advice unchanged, with two limits to note. (1) MAX_CURRENT of 2250 mA or less per output on a two-output board fixes the current each district can draw; loco draw for D-501 growth on the 255 ft route is not estimated, and a district with several sound locos and lit cars may exceed 2.25 A (SR:3103, UNVERIFIED). Growth in trains is then met by more districts, which needs more outputs (C.3.4), not by a larger output: a booster above 5 A drops the BD20 to 2 turns (P5-407). (2) The district bus rule (one unbranched 14 AWG run, taps at the far end) passes the coin test with margin up to the 41 m single run to the oval's far end (0.68 ohm, SR:3104 item 3; L-119); longer runs are not computed and rail resistance is not known (UNVERIFIED). Because every DCC tap of a district is taken at its bus's single far end (D-412; P5-403; SR:3088), extending an existing district's bus moves its far end and every tap of that district must move with it. This report's reading: track added beyond the build-out is fed as a new district with its own run from the enclosure, rather than by extending an existing bus; that needs an output (C.3.4). Feeder size is in C.3.8.

#### C.2.6 The track power stop, the master e-stop and the station e-stops

**What is decided.**

1. D-441 (07:14 UTC 2026-12-21 (00:14 Vancouver, UTC-7)): a latching TRACK POWER STOP is fitted and proven on the bench before the first live run, wired so that release cannot restore stored loco speeds. After a trip the district latches off, EX-RAIL sets its locos to speed 0, and power returns only on a person's command (no automatic retry). A CSB1-side Pi-alive expiry in EX-RAIL stops every loco when the Pi stops refreshing it.
2. D-509 (02:03 UTC 2026-12-22 (19:03 Vancouver 2026-12-21, UTC-7)): an e-stop at every station (elevator, unloader, lift, fridge, hatches, BOS) and a master e-stop for layout power. No e-stop runs through the Pi. Each station's e-stop removes that station's motor power directly; the master drops track and station power.
3. D-518 (03:04 UTC 2026-12-22 (20:04 Vancouver 2026-12-21, UTC-7)): an e-stop button inside the wellness room, as one of the station e-stops; every delivery run is a supervised live test.
4. Positions on the full layout, paper only, at about 1.2 m above the floor (FS:699-706): station e-stops ES1 loading station; ES2 unloading, wall lift and BOS-1; ES3 hatch 1; ES4 hatch 2; ES5 inside the wellness room. Layout candidate C3 adds reach stops ES6 at the oval's west end and ES7 near X 40, so that a button is within reach from any point (L5; FS:703-704). Phase 1 has ES1 to ES5 and the master only (SR:3070). The master e-stop is at the control enclosure.
5. The test oval today: one person and no e-stop are allowed (CLAUDE.md:56-57). The only stop that does not depend on the Pi is a hand on the track power cut (CLAUDE.md:66-70; docs/supervised-drive.md). Its physical form before the fault is not recorded (SR:467).

**What the physical audit found (PA-1, SAFETY).** As drawn, a stop that cuts a CSB1's DC input does not latch, and track power can return when it is released. Four paths restore power (SR:1628):

- The command station's ESP32 and USB chip keep running from the Pi's USB through the isolator (a diode joins USB power and barrel power on the board). After a DC cut the board either stays up with stored loco speeds or browns out and resets on the isolator's 100 mA.
- The DRV8874 disables below about 4.2 to 4.5 V on its motor supply and resumes by itself when it returns. On over-current it retries every 2 ms.
- DCC-EX 5.6.6 re-energises the track 40 ms after an overload, before an EX-RAIL handler can run.
- The booster re-powers its outputs when RailSync returns.

The only drafted stop is one mushroom button in one CSB1 DC lead (hardware/3d/control-enclosure/POWER.md:58-61 on the unmerged branch feature/control-enclosure at e4b7fd5; P5-2). Main's wiring record has the e-stop only as a placeholder, "what it cuts: ?" (hardware/wiring/kitt-system.toml:74-85). How the stop should latch is open on Q-181 (C.3.1).

**Station e-stop wiring (PA-30, MAJOR).** Each Rev H board needs two isolated contacts: a normally closed contact in J2 (motor power, 24 V, with inrush into the discharged 470 uF capacitor C1) and an isolated contact in J6 (the STOP input). Each J6 is fed from its own board's 3.3 V, so J6 inputs cannot share one loop. J6 runs at about 0.66 mA at 3.3 V, below the reliable level of many silver contacts, so its contacts must be gold-clad or rated for low-level switching. The firmware cannot see J2 open. ES2 alone needs four contacts. The proposed design is one relay per station, de-energised = stop, with isolated contacts into each J2 and J6. PR #160's README (line 20, "J2 is not the stop circuit") contradicts D-509 and needs updating.

**Consequences that the e-stop design must cover.**

- Opening J2 removes holding torque. The wall lift's lead screw is not self-locking and the fridge barrel back-drives (P5-38, PA-4). D-540 requires each machine to hold, or open in the case of the unloader plates, with power removed (C.4).
- The elevator firmware in PR #189 homes the cart at every power-up, so releasing the master e-stop starts motion with no reset by a person (PA-5).
- A station e-stop stops its own machine, not the train (P5-308). Trains are stopped by the master, by the reach e-stops ES6 and ES7 on the full build-out (candidate C3), and by the second person required on every full-layout live run. Phase 1 has ES1 to ES5 and the master only; e-stop reach along the kitchen legs is not shown and no reach distance is defined (P5-414, MAJOR: add an e-stop ES-K at the kitchen or lockers if the reach rule needs it; size the master relay for three DC contacts, one per CSB1 at full build-out).
- A welded master relay contact leaves power on: the master relay needs monitoring (SR:2760).
- The e-stop loop on the full layout is about 112 m of conductor, about 5.9 ohm on 22 AWG (SR:1622). Whether the master also drops the 12 V node supplies is open (C.3.6).

**Expansion (D-569).** Growth adds e-stops, station relays and master contacts:

- **Master relay contacts.** P5-414 recommends sizing the master relay for three DC contacts, one per CSB1 at full build-out. D-501 growth needs a fourth CSB1 or an 8874 shield (SR:3102), and each board's DC lead needs its own contact (PA-1, P5-414). An 8874 shield has its own J201 supply feeding tracks C and D (P-12, SR:1338), so on this report's reading its supply lead also needs a contact. **D-569 changes this recommendation:** size the master relay or contactor for at least four DC contacts (one spare pole beyond the build-out), or choose a scheme that adds contacts without replacing the relay. The relay is not chosen and no price is recorded, so the cost of the spare pole is not known. Safety is unchanged: each contact must still be DC-rated and the relay monitored (SR:2760). The same point is made for Q-181 in C.3.1.
- **Reach e-stops.** L5 asks for a stop within reach from any point (FS:200). The staging table already adds an e-stop at the U-turn end for stage A and one at the arrival leg for stage B (SR:3081-3082). Each extension of the route beyond the build-out needs the same check once the reach distance is defined (U-414); the e-stop count at full build-out is "8 or more" (SR:3286). The e-stop loop length (about 112 m of conductor at full build-out, L-93) grows with each added e-stop; the loop current and the relay coil are not designed, so the loop's headroom for more e-stops is UNVERIFIED.
- **Station relays.** The proposed scheme (one relay per station, de-energised = stop, PA-30) adds one relay and its contacts per added station or BOS unit and does not load the existing ones; it does not set a ceiling. Each added Rev H board needs its own J6 contact, because J6 inputs cannot share one loop (PA-30).

#### C.2.7 What the physical audit found not possible or unsafe as drawn (power)

From the audit summary (SR:1304-1312) and the power sums (SR:1598-1622):

| Finding | What is wrong | Change needed |
|---|---|---|
| PA-1 (SAFETY) | Stop on the CSB1 DC input does not latch | C.3.1 |
| PA-2 (SAFETY) | Booster can draw about 10 A through a 5 A jack | MAX_CURRENT 2250 mA or less per output |
| PA-3, J-1 (SAFETY) | Turnout node keep-alive part (2N7000, 200 mA) cannot switch the servo (about 1 A stall) or the lamp rail; the servo has no supply part | A G2R-2 DC5 relay contact after a dedicated 5 V accessory regulator per node, coil switched by the keep-alive timer |
| PA-4 (SAFETY) | Cutting Rev H motor power removes holding torque and does not open the unloader plates | D-540 mechanisms |
| PA-22, J-10 (MAJOR) | 12 V node supply undersized; its over-voltage protection latches until re-plugged | C.3.2 |
| PA-24 (MAJOR) | Booster RailSync input resistor overdriven at 12 to 16 V | External series resistor at J110, about 1.8 k, 0.25 W (about 4.8 mA at 15 V, computed) |
| PA-26 (MAJOR) | The command-station district detectors (test oval, D-440) have no 5 V supply and no designed read path | Separate floating 5 V supply, 3.3 V pull-ups and an edge-counting input on a free GPIO (D-440; the same constraint applies to PQ-403 (b) at full size) |
| PA-31 (MAJOR) | Rev H has no bulk capacitor ahead of J2; a live-plugged supply, or J2 run out to a distant e-stop, can ring toward the 38 V limit of its regulator (not measured) | Switch the 24 V supply on its mains side; scope VIN at hot-plug; bulk capacitance or a TVS at VIN in a later revision if needed. This bears on how a station e-stop opens J2 |
| PA-40, PA-41 (MAJOR) | No full-size 12 V distribution or GFCI design | C.3.3, C.3.5 |
| PA-15 (MAJOR) | Nine to twelve USB devices on four Pi ports; the 5 A supply is required | Self-powered hub of 7 or more ports |

**Expansion (D-569).** Most changes in this table are per item and scale without a ceiling: PA-2 and PA-24 apply to each added booster (MAX_CURRENT, the J110 series resistor), PA-3 to each added turnout node (one G2R-2 relay and a 5 V accessory regulator per node), PA-4 and PA-31 to each added Rev H machine (a D-540 mechanism and the mains-side switching of its 24 V supply). PA-26 does have a limit: each CSB1-side detector needs a free GPIO on its board (IO4, IO13, IO18 or IO26 without the 8874 shield, none with it, PA-26; L-34), and a board's pins do not grow, so detectors added with districts are limited by the pin plan of each board (D.2.3). PA-1 is covered in C.2.6 (master contacts) and PA-22 and PA-40 in C.3.2 and C.3.3. PA-15 is the other one with a fixed count: hub H1 must take 6 to 9 devices, a self-powered hub of 7 or more ports, 9 with the hatch boards (L-5, SR:1433), and the beer chain's Rev H boards bring it to 7 to 10 (SR:2810), before any station or BOS unit added under D-501. **D-569 adds a condition to the PA-15 change:** choose the hub's port count from the device register with spare ports for added stations and BOS units, or plan a second station hub (H2, Q-184, D.2.7), rather than the minimum of 7. The hub is not chosen and no price is recorded. Every hub port added still sits behind the Pi's own ports, so the hub is a single point of failure for every link on it (C.4.6).

#### C.2.8 Before the first power-on

The ordered list in SR:420-439 was written before D-451. It is repeated here with the changes that D-438, D-440, D-441, D-451 and D-553 make, and with the booster steps of the physical audit added. Nothing on this list is done unless it says so.

Each step is tagged. **Decided** means an owner decision requires it (the D-id is given). **Ron's proposal** means it comes from Ron's ordered list or a finding and no decision requires it. Under D-451 the owner declined Ron's condition 3 (protection fitted and tested, GFCI included, H2 settled), so the steps tagged as Ron's proposal are not conditions for power to return unless the owner adopts them.

| Step | What | Tag |
|---|---|---|
| 0 | The open cards behind PQ-1 to PQ-8 are answered or recorded as deferred (SR:422). Today: PQ-1 and PQ-2 answered on Q-126 (D-451); PQ-6 on Q-128 (D-440); PQ-7 and PQ-8 on Q-127 (D-441); PQ-3 open on Q-129 ("Not yet", C.3.5); PQ-5 deferred to this report on Q-130 (C.3.9); PQ-4, which SR:422 does not list, open on Q-131 ("Not yet", C.3.10) | Ron's proposal (SR step 1) |
| 1 | USB isolators bought and fitted in line on CSB1 to Pi and hut 0 Mega to Pi (and gateway to Pi when the gateway is connected); each supply's 0 V confirmed floating; nothing on the Pi header (D-267). Note: the CSB1 and hut 0 isolators have no purchase yes and are on no order list (P5-20); the gateway isolator is on the D-403 order list; one BOS-1 isolator is approved for purchase (D-520). Delivery of any of them is not recorded | Decided (D-451 reading (1), confirmed on Q-141; D-267) |
| 2a | H6 checks passed and recorded for anything from the fault that is powered again, with the four items P5-53 adds. The BD20 DCC test and 6313's decoder test need power and cannot pass before power returns (P5-53) | Decided (D-451 reading (2)) |
| 2b | The display cord type recorded and the H2 return path settled (SR:423; H6:4). The B5/B6 shorts investigated unpowered and the cause recorded (P5-33) | Ron's proposal (part of condition 3, which D-451 did not adopt) |
| 3 | The supply register complete, each supply with its mark, class, floating output, leakage and price in CAD, and the owner's purchase yes (P5-20). Q-012 was answered "Not yet"; its re-ask Q-130 is deferred to this report (C.3.9) | Ron's proposal |
| 4 | GFCI: not required for the test oval's first power-on; required on the full layout (step 17). Ron's advice was to fit and test it first | Decided (D-451) |
| 5 | The feeder connector at each CSB1 output fitted (a pigtail to a terminal block per output, PA-23). The cleaning and power-off procedure is on main (docs/SAFETY.md:66-71): done | Decided (D-327 item 3, D-436) |
| 6 | The test oval stop defined and wired so that release cannot restore stored speeds, proven on the bench before the first live run (P5-2); method open on Q-181 (C.3.1). D-441 places the proof before the first live run, not before the first power-on | Decided (D-441) |
| 7 | The written first power-on procedure approved through an owner-approved PR (P5-1) | Ron's proposal |
| 8 | The owner or the person at the hardware gives a yes in the session | Decided (D-215; D-451 reading (3)) |
| 9 | Each supply, unplugged from its load, reads DC 0 V open to the bar's earth pin (the method of P5-22) | Decided that 0 V is confirmed floating (D-451 reading (1)); the method is Ron's proposal |
| 10 | Power the Pi alone on its own supply | Ron's proposal |
| 11 | Power the command station CSB1 on its own floating supply, feeders unplugged, USB through the isolator. Run the reset bench check (main docs/lap-test.md:252-256), read the firmware version (H3), confirm power is off at start, record what happens when DC is cut with USB connected, and set MAX_CURRENT so that the main district, the programming track and the logic stay under the 5 A jack (PA-2). Under D-553 (2) the KITT CSB1 build is flashed later, so the CSB1's own Wi-Fi access point may come up at this power-on: do it with no rail connected or with the access point confirmed off by a scan | Ron's proposal (SR step 12; P5-2; PA-2); the Wi-Fi condition is Ron's note recorded in D-553 |
| 11a | Booster CSB1 (districts A1 and A2, D-440): booster configuration written (BOOSTER_INPUT 32, Wi-Fi off, MAX_CURRENT 2250 mA or less per output, PA-2); external series resistor fitted at J110 (about 1.8 k, 0.25 W, PA-24); no turnout block on A1 or A2 until the booster trip latch of P5-110 is fixed (J-7; PQ-104 on Q-164, C.3.7). D-567 (JQ-8 (a)) puts the test oval's turnout blocks on the command station's main district | Ron's proposal (PA-2, PA-24, J-7); turnout blocks on the main district decided (D-567) |
| 12 | Plug in the feeders with T3 and T4 in the non-shorting position or the B5/B6 feeders off, no loco on the rails, and only roster locos nearby. Run the coin test at the far end of every block: it must trip, with short current at least twice the setting (P5-19) | Ron's proposal (SR step 14), applying D-307 (only roster locos) and D-323 (B5/B6 shorts) |
| 13 | Connect the hut 0 Mega through its isolator, on psu_mega | Ron's proposal |
| 14 | Power the 12 V node supply. The nodes come up red with track power off, and show aspects only with track power on | Ron's proposal |
| 15 | Locos last, programming track first: read CV29 on every roster decoder and clear bit 2 (analog mode off) | Decided (D-438: done at the first decoder programming session) |
| 15a | Read 645's CV122 from the decoder and turn off "remember current speed" (P5-3) | Ron's proposal |
| 16 | Before the first live lap or drive: the district latch and ONOVERLOAD handling, the D-306 CHECKED gate and S24, and the D-400 latch expiry. Live lap testing with locomotives also waits for the train interlock | Decided (D-441, D-306, D-400, D-481) |
| 17 | On the full layout, in addition: GFCI fitted, TEST and RESET recorded, and the D-331 nuisance-trip test run with every planned load on | Decided (D-331, D-451, D-522 L7) |

**Expansion (D-569).** Steps 0 to 16 concern the test oval's first power-on and have no effect on growth beyond D-554; advice unchanged. Step 17 runs the D-331 nuisance-trip test with every planned load on. This report proposes (Ron's proposal; no decision requires it) that the test is repeated, and the leakage register (C.3.5) updated, each time supplies are added to a GFCI for growth, because each added supply adds leakage (P5-415).

### C.3 Open power items

Each item below gives the question, why it matters, the options with how each works, its pros and cons and its effect on the rest of the design, Ron's advice, and its D-527 status (whether the hardware as designed can physically do it). Options are quoted from the system-review.md entries named; the cards are the owner's dashboard cards. Under D-569 each option is also checked for growth beyond the 14-turnout build-out of D-554 (spare CSB1 outputs, supply margin, enclosure space, node count headroom); safety and D-527 come first. Each item ends with an "Expansion (D-569)" paragraph that says whether growth changes Ron's advice and, where an option or a condition is friendlier to growth, gives it with its cost where a cost is recorded (in CAD).

#### C.3.1 How the track power stop latches (SAFETY; Q-181, PAQ-1)

**Card status.** Q-181: the owner answered "Wait for stakeholder report" (06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7), D-533 list). Open.

**Why.** D-441 requires a stop that latches and cannot restore stored speeds on release. As drawn it does not (PA-1, C.2.6). This also decides how the master e-stop (D-509) acts on track power, because both open the same CSB1 leads.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Relay stop, VBUS-open USB lead, KITT firmware build | The master e-stop and the TRACK POWER STOP de-energise a latching relay or contactor with a DC-rated contact in each CSB1 J201 lead, reset by a separate manual button. The command station's USB lead has its 5 V wire (VBUS) open, so every cut reboots the CSB1 into AUTOSTART POWEROFF (main kitt/ex-csb1/myAutomation.ino:206-208). The booster stays off because the command station sends no DCC. A KITT build of CommandStation-EX does not retry after an overload | Deterministic; meets D-441's release condition and its no-auto-retry rule | A custom firmware build to keep up with DCC-EX releases; the command station drops off the Pi's USB at every stop; relay and contact ratings to choose | KITT services treat every stop as a link loss (D-001); bench test of P5-2 after the D-451 conditions. At full size the command station reboots at every stop, so the wellness reversing district PD-2 boots as PROG and must have its mode set and locked at every boot (SR:3324; PQ-401 on Q-194). The KITT build removes the overload retry but not the auto-reverse inversion of MAIN_AUTO (SR:3332) |
| (b) Relay stop and VBUS-open lead, stock firmware | As (a), without the firmware change | No custom firmware | An overload still re-energises the track 40 ms later, and the DRV8874 retries every 2 ms: D-441's no-auto-retry rule is not met | D-441 would need amending for overloads |
| (c) Cut the rail feeds instead of the DC input | Relay contacts in the track outputs | The CSB1 stays on USB | DCC returns with stored speeds on release, against D-441 | The P5-3 risk remains |
| (d) Wait for stakeholder report | Chosen on Q-181 | | | |

**Ron's advice.** (a) (SR:1809).

**D-527 status.** (a) and (b): possible with stated changes (relay and contact ratings, VBUS-open lead, and for (a) a firmware build), proven only by the bench test with USB connected (PA-1 action). (c): possible, but fails D-441.

**This report's reading (not a recorded note).** Stock CommandStation-EX 5.6.6 starts every output off (main kitt/ex-csb1/myAutomation.ino:201-203); the replacement boards' firmware version is unknown until it is read (H3), so power-off at boot is UNVERIFIED for them. Option (a) also needs its no-retry build flashed. Under D-553 (2) the KITT build is flashed after the first power-on, so the bench proof that D-441 requires before the first live run comes after that flash.

**Expansion (D-569).** The master relay needs one DC contact per CSB1 J201 lead: two in phase 1, three at full build-out (P5-414), and a fourth if growth adds a fourth CSB1 (SR:3102). Choosing a relay or contactor with a spare DC pole keeps that growth open; the part is not chosen or priced. If growth uses an 8874 shield instead (C.3.4 (b)), the shield has its own J201 supply for tracks C and D (P-12, SR:1338), so on this report's reading its supply lead needs a master contact too. Option (c) would need a contact in every track output, two per CSB1. Under (a) an added booster stays off on a stop for the same reason as the first one (the command station sends no DCC), and inherits P5-110 until the booster latch is fixed (C.3.7); under (b) the stock firmware's overload retry, which fails D-441, applies to every output added. Growth does not change Ron's advice; it adds the spare-pole condition, which C.2.6 applies to P5-414's three-contact sizing.

#### C.3.2 The 12 V supply rule for the turnout nodes (SAFETY; Q-187 JQ-1, with Q-132)

**Card status.** Q-187: open. Q-132 (do D-403 and D-408 amend D-242 for the turnout nodes, and does hut 0 run on its own supply): the owner deferred it at 07:09 UTC 2026-12-21 (00:09 Vancouver, UTC-7), "wait until Ron is done ... Ron needs to propose a practical system after phase 5". JQ-1 and PQ-406 (C.3.3) are that proposal for the supplies.

**Why.** D-242 says every Arduino gets its own supply. D-403 approved "the 12 V accessory supply" in the singular, which makes the four turnout Megas one 0 V group: a barrier failure or a lead touching a rail would put track potential on the wiring of all four nodes, and nothing trips (P5-26). The four-node worst case is about 58.7 W (every servo stalled, every lamp lit, every reader field on) and the typical load about 20 W; the ordered GST40A12 is 40 W and would sit in its overload hiccup band, so all four nodes would cycle together (J-10). That is the safe direction, but it would happen in service.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) One GST60A12-P1J for T1 to T4 | One certified floating 60 W supply, a 2 A fast-blow fuse per node, after a bench measurement confirms the four-node worst case under about 48 W | One mains plug; matches PQ-10 (a) | 98 % of rating on the paper worst case, no margin; derating at 120 V not read | D-403 and D-408 recorded as amending D-242 for these nodes; one 0 V group |
| (b) Two GST40A12-P1J, two nodes each | Each supply feeds two nodes through fused radial pairs | About 73 % each on the paper worst case; one supply fault stops two nodes | Two mains plugs and twice the earth leakage; two 0 V groups, so a frog feed or BD20 lead between boxes on different supplies joins them | Pair the nodes so cross-box frog feeds stay within one supply (T1 with T4, T2 with T3) |
| (c) One certified supply per node (D-242 as recorded) | Four supplies | Full fault separation | Four plugs, four 0 V groups, more leakage on the GFCI | Every cross-box feed joins 0 V groups |
| (d) Wait for stakeholder report | | | | |

**Ron's advice.** (b), unless the bench-measured worst case is under about 48 W, then (a). All options fail in the safe direction (SR:2402). For hut 0, Ron's reading on Q-132: the EPICAC lights from psu_mega (barrel 7 to 12 V), the LEDs from a separate 5 V supply, USB for data only.

**D-527 status.** The GST40A12 as ordered is not possible (40 W against 58.7 W). (a) and (b) are possible with a stated change (J-10). (c) is not assessed separately in item J.

**Related, same card.** JQ-2 (servo powered only during a move, Peco spring holds the blades: Ron advises (a)) and JQ-3 (brown-out reset at 4.3 V by fuse: Ron advises (a)) are part of Q-187.

**Expansion (D-569).** JQ-1 decides the test oval's T1 to T4; D-569 concerns the full layout, where the node supplies are set by PQ-406 (C.3.3). On the test oval, (a) at about 98 % of rating on the paper worst case leaves no margin for an added node or added node load; (b) at about 73 % per supply leaves about a quarter of each supply's rating; (c) adds one supply per added node. Growth favours (b) or (c) over (a), which matches Ron's advice; it does not change it. Prices of the GST60A12 and a second GST40A12 were not read on a seller page (SR:2593, :2615).

#### C.3.3 Where the full-size 12 V node supplies sit (MAJOR; Q-195 PQ-406)

**Card status.** Q-195: open.

**Why.** The location decides the receptacles, the GFCI points and the run lengths. The nodes are constant-power loads: on a shared 14 AWG zone run of 15 to 25 m, two worst-case nodes is the limit; 18 AWG over 20 m to three worst-case nodes has no operating point (P5-409). Phase 1 needs four GST60A12 (five with hut fans and 8 turnouts, SR:3282); full build-out seven (eight or nine with fans).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Central at the enclosure | 4 (phase 1) to 7 (full; 5 and 8 to 9 with hut fans, SR:3533) GST60A12 on the enclosure GFCI; 14 AWG zone runs with two worst-case nodes each; a 2 A fuse at each node | One GFCI point; works with D-542 (no new receptacles); supplies reachable for the over-voltage re-plug | 10 to 25 m runs; heat in the enclosure; leakage summed on one device (P5-415) | A raceway along the track for the 12 V pairs |
| (b) At K receptacles near node groups | Supplies at the receptacles at 2400 mm (FS:889) | Short runs | GFCI tests from a ladder (PA-41); no receptacle near T-W, T-L or T-A without new ones (D-542); several GFCI points | Depends on receptacle changes |
| (c) Wait for stakeholder report | | | | |

**Ron's advice.** (a) for phase 1; revisit (b) for districts PD-4 and PD-5 once receptacles can change (SR:3537).

**D-527 status.** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542).

**Linked.** If JQ-1 (c) (one supply per node) is chosen on Q-187, the supplies sit at the huts and need receptacles along the shelf. The node count in phase 1 depends on Q-190. The owner confirmed "Wait for stakeholder report" on Q-190 at 20:42 UTC 2026-12-22 (13:42 Vancouver, UTC-7) (D-568), so Q-190 is an open question in this report under D-533 (E.1.5). Partial answer shown: the owner's earlier dashboard row (20:14 UTC 2026-12-22 (13:14 Vancouver, UTC-7)), superseded by D-568, leaned to (b): 8 turnouts with T-W and T-S laid fixed and dead until their nodes are fitted. Both cases (6 or 8 turnouts) are kept; with 6, M-PD1 is needed (D-568). The supply count is 4 GST60A12 in phase 1 either way without hut fans, and 4 (6 turnouts) or 5 (8 turnouts) with them (SR:3192-3193).

**Expansion (D-569).** Headroom, re-checked against SR:3186-3196, SR:3212, SR:3236, SR:3282-3284 and P5-409:

| Quantity | Phase 1 | Full build-out (D-554, 14 turnouts) | Each step of growth beyond D-554 | Source |
|---|---|---|---|---|
| Nodes (turnout plus monitor and reader nodes) | 8 to 11 | 17 to 22 | One turnout node per added turnout (D-408) | SR:3065-3067 |
| Node load, worst case | about 99 to 133 W | about 221 to 247 W | about 14.7 W per added turnout node; about 5.2 W per reader or monitor node; about 4.3 W per hut with fans | SR:3186; P5-409 |
| GST60A12 supplies | 4 (5 with hut fans and 8 turnouts) | 7 (8 to 9 with hut fans) | One per two further worst-case turnout nodes (plus at most one 5.2 W node) on a shared zone run | SR:3192-3194; P5-409 |
| Load per zone supply against the 48 W (80 %) rule | Two worst-case nodes plus one 5.2 W node: the supply delivers about 37.0 to 39.0 W on 15 to 25 m runs | Same rule | Same rule; a third worst-case node per supply exceeds 48 W beyond about 15 m | P5-409; SR:3188 |
| 14 AWG zone runs | Z1 about 10 m, Z2 about 20 m, Z3 about 22 m, Z4 about 25 m (Z5 about 20 m with fans); about 80 m of pair (about 100 m with Z5) | 7 zones (8 to 9 with fans); about 150 to 180 m of pair | One zone run per added supply | SR:3212; SR:3284 |
| Run length checked | 15 to 25 m | 15 to 25 m | Runs longer than 25 m are not computed (UNVERIFIED); the oval's far end is about 41 m from E1 by a single run (L-119; FS:640) | P5-409; SR:3104 item 3 |
| CAN chain | about 28 m installed, 234 to 252 m allowed | about 64 to 71 m installed, 168 to 198 m allowed | CAN length is not the limit at 22 nodes; the chain extends only at its far end | SR:3206; P5-410 |

What growth needs under each option:

- **(a) Central.** Every added GST60A12 goes in the enclosure, which at full build-out already holds the Pi and its supply, three isolators, hub H1, the gateway, three CSB1 with three floating supplies, the master relay, terminal blocks TB-1 to TB-5, the PROG changeover, the 7 to 9 node supplies, the GFCI devices and possibly a UPS, with heat, ventilation and front access open (SR:3236). Each added supply also adds a zone run from the enclosure, and track added beyond the build-out's far end puts those runs beyond the 25 m that P5-409 checked. A radial pair per node from the supply takes about 45 W for three worst-case nodes per GST60A12, at about three times the cable (SR:3196).
- **(b) Local.** Supplies stand near the node groups, so runs stay short wherever the track is extended, but only where a receptacle exists. The layout study already names two Phase II receptacles (near the arrival loop, about X 45, Y 30; a K receptacle near X 15, Y 24.5 for the oval's west end; FS:746, :756-757), and D-542 keeps every receptacle change out of the fit-out for now (Q-172 answered "neither for now"). Each local supply is a further GFCI point or a further load on a GFCI at 2400 mm (PA-41).

**Does growth change the advice?** The choice stays as Ron advises: (a) for phase 1, (b) revisited for PD-4 and PD-5 once receptacles can change (SR:3537). D-569 adds two conditions for the expansion-friendly form of that advice:

1. The enclosure design leaves space, a heat allowance and GFCI capacity for more node supplies than the 7 to 9 of the build-out (one more per two further turnout nodes).
2. When receptacle changes are next possible (Q-172, D-542), the Phase II receptacles that the layout study names (FS:746, :756-757) are included, so that growth beyond PD-4 and PD-5 can use (b) with short runs instead of zone runs longer than 25 m from the enclosure.

Cost: not estimated. The GST60A12 price was not read on a seller page (SR:2593), the enclosure is not designed and the receptacle work is not priced. Safety and D-527 are unchanged: each run keeps the 2 A fast-blow fuse at each node's tee (J-13), and any run longer than 25 m must be computed with its node load before it is used (UNVERIFIED until then).

#### C.3.4 The booster scheme at full size (MAJOR; Q-195 PQ-402)

**Card status.** Q-195: open.

**Why.** One CSB1 has two outputs. The full layout's first-pass plan has five districts (PD-1 to PD-5) plus a RailSync feed and a programming track (SR:3086-3098). The owner asked on 2026-12-21 whether the full layout needs a second or third CSB1 as a booster. A booster adds no new turnout control path, because each turnout node takes its DCC from its own district's bus (D-412). The constraint is that a booster trip is not yet latched, reported or restored (P5-110), and under J-7 no turnout block may be powered on a booster district until that is fixed.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) CSB1 boosters, one per two districts | Phase 1 one booster, full build-out two; each takes RailSync from the command station through a series resistor and runs a KITT booster script; MAX_CURRENT 2250 mA or less per output | Same board as the oval, so a booster can be re-flashed as the command station; 4-turn BD20 sensitivity kept; one supply each | About 4.5 A per board, two districts sharing one jack and supply (U-420); booster restore not designed (P5-110, Q-164); every turnout ends up on a booster output; RailSync checks (PA-24, PA-27) | Three CSB1 at full build-out; one master relay contact per board |
| (b) 8874 shields on booster CSB1 boards | Each booster gains tracks C and D on an EX-MotorShield8874 | Four districts per board | The shield covers the CSB1's RailSync, J111 and barrel jack positions (J110, J111 and J201), so stacking headers and clearance checks are needed (P-12); the shield's current-sense factor disagrees between sources (PA-58); the shield's jack limits C plus D the same way; BOOST on tracks C and D UNVERIFIED; one more supply per shield | Fewer boards, more supplies |
| (c) A commercial booster above 5 A with an electronic breaker per district | One booster, per-district breakers | One booster | The BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407); its RailSync input and breaker latching against D-441 UNVERIFIED; no part chosen | Detection rules change |
| (d) Wait for stakeholder report | | | | |

**Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered (SR:3475).

**D-527 status.** (a) possible with a stated change (PA-2, PA-24, P5-110, U-420); (b) UNVERIFIED (access to J110, J111 and J201, clearance, jack rating, BOOST on C and D); (c) not possible with 4-turn BD20 sensitivity.

**Interaction with a recorded decision.** D-567 (JQ-8 (a)) puts the turnout blocks on the command station's main district. At full size with one command station it cannot be followed: CS A is the RailSync feed and CS B is PD-2, which has no turnout. If PAQ-2 (b) is chosen (Q-183, deferred to this report), one district (PD-1 or PD-3) could move to CS A, at the cost that a short there drops every booster district after 100 ms (SR:3106, :3108; P5-127).

**Expansion (D-569).** Headroom, re-checked against the district plan (SR:3088-3109), the enclosure contents (SR:3236) and P5-406, P5-407 and P5-414:

| Quantity | Phase 1 | Full build-out (D-554) | Source |
|---|---|---|---|
| Districts | 3 (PD-1, PD-2, PD-3) | 5 (adds PD-4 at stage A, PD-5 at stage B) | SR:3080-3082, :3092-3096 |
| CSB1 boards (command station plus boosters) | 2 | 3 | SR:3102 item 1; SR:3261 |
| Outputs used | 4 of 4: CS A RailSync feed (no track), CS B PD-2 (MAIN_AUTO; PROG by changeover), booster 1 A PD-1, booster 1 B PD-3 | 6 of 6: as phase 1, plus booster 2 A PD-4 and B PD-5 | SR:3092-3098 |
| Spare outputs | None | None | SR:3102 item 1 |
| Current per output | 2.25 A or less on every two-output board; loco draw on the 255 ft route not estimated; a district with several sound locos and lit cars may exceed it (UNVERIFIED) | Same | SR:3103 item 2; PA-2 |
| District bus runs (14 AWG, one unbranched run each) | about 12 to 31 m | 12 to 31 m; the 41 m single run to the oval's far end also passes the coin test | SR:3092-3096, :3104 item 3; L-119 |
| RailSync load on CS A | about 4.8 mA (one booster) | about 10 mA (two boosters), against an output whose trip is amps | SR:3106 item 5 |
| RailSync pairs | under 0.5 m, inside the enclosure | same, to each booster | L-25; SR:3236 |
| Terminal blocks for district buses | TB-1 to TB-3 | TB-1 to TB-5 | SR:3236 |
| Master relay DC contacts | 2 | 3 | P5-414 |

What growth beyond D-554 needs:

- **More turnouts within existing districts.** No new output: each turnout node takes its DCC from its own district's bus (D-412) and its power from the 12 V node supplies (C.3.3). Each added turnout block on a booster district waits for the P5-110 fix, as every turnout in the plan does (J-7).
- **More track or trains, and so more districts.** Within the build-out, after phase 1, the fourth and fifth districts (PD-4 at stage A, PD-5 at stage B; SR:3081-3082) need booster 2 under (a), or a shield on booster 1 under (b). Beyond the build-out a sixth district has no free output: under (a) a fourth CSB1 gives the sixth and seventh districts (SR:3102 item 1; SR:3356 recommends adding a booster for D-501 growth); under (b) an 8874 shield on a booster gives two; (c) is excluded by the 4-turn BD20 rule (P5-407). Track beyond the far end is fed as a new district rather than by extending a bus (C.2.5). If measured loco draw shows a district above 2.25 A (SR:3103 item 2), the remedy is again more districts and so more outputs.
- **One output without a new board.** If PAQ-2 (b) is chosen (Q-183), CS A can feed PD-1 and RailSync together and booster 1 B is freed (SR:3106 item 5). That spare output comes at the safety cost that a PD-1 short drops every booster district after 100 ms (P5-127), so this report does not offer it as the growth path.
- **Per added board, under (a).** About $190 CAD per CSB1 ($132.00 USD each; $380.85 CAD for two from the DCC-EX store, before tax, duty and shipping, D-384); one floating supply of 14 to 16 V (P-13, P5-19; not chosen, not priced); one master relay contact (C.2.6, C.3.1); one terminal block per added district; a RailSync pair under 0.5 m, so the board sits in the enclosure (L-25); the J110 series resistor (PA-24); MAX_CURRENT set (PA-2); the booster script and the P5-110 latch (C.3.7).
- **Per added shield, under (b).** About $57.70 CAD per shield (SR:955; Q-164 card), plus its own supply on its own J201 (P-12; not chosen); one master contact in that supply lead (this report's reading, C.3.1). Its fit on a CSB1 (J110, J111 and J201 covered), its jack rating and BOOST on tracks C and D are UNVERIFIED (D-527 status above).

**Does growth change the advice?** No. (a) stays Ron's advice and the expansion-friendly option: it is the only growth path whose D-527 status is possible with stated changes, it keeps every district at 5 A or less with 4-turn BD20 detection (P5-407), and a booster can be re-flashed as the command station (TI:69). (b) is cheaper per added pair of districts (about $57.70 CAD per shield against about $190 CAD per CSB1, both before the supply) only if the UNVERIFIED points in its D-527 status pass a bench check. D-569 adds one condition to (a): the enclosure layout reserves a position for a fourth CSB1 and its floating supply within 0.5 m RailSync reach of CS A, sixth and seventh terminal block positions and a spare master relay pole (C.2.6), so that a sixth and seventh district can be added without rebuilding the enclosure. Cost of the reservation: not estimated (enclosure not designed); cost of using it later: about $190 CAD for the board (D-384) plus its supply and relay pole (not priced). Each added booster district inherits P5-110 until the booster latch is fixed; the P5-110 fix stays the gate before any turnout block is powered.

#### C.3.5 GFCI grouping (SAFETY, MAJOR; Q-129)

**Card status.** Q-129 (PQ-3): the owner answered "Not yet" (07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7)). Open.

**Why.** Q-129 decides the grouping and the number of GFCI devices only: D-522 L7 already requires GFCI on the full layout. A Class A GFCI trips at about 4 to 6 mA (UNVERIFIED, P5-415). Candidate loads are two or three CSB1 supplies, the 12 V node supplies, psu_mega, psu_acc, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). A trip drops everything on that GFCI at once, the Pi included. The relay box is unnamed and the refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Everything on one GFCI bar, compressor included | One GFCI device for every load | One GFCI point | A compressor trip drops the layout and the Pi (SR:343); all leakage summed on one device (P5-21) | One reset re-powers everything at once (P5-21) |
| (b) Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies | Two GFCI points (main docs/full-size-layout.md:282-283) | A compressor trip does not drop the layout and the Pi (SR:343) | D-542 keeps the floor-level fridge GFCI receptacle out of the fit-out for now | The fridge stands near its own protected outlet |
| (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one | Register first, then split | Leakage kept under the trip level on each device (P5-21) | Each GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41) | A 120 V leakage register is required before the count is fixed (P5-415) |
| (d) The compressor on an ordinary outlet | No GFCI for the compressor | None recorded | Leaves a modified mains appliance unprotected (SR:343) | Conflicts with D-522 L7 and D-451, which require GFCI on the full layout |

**Ron's advice.** (b), with (c) if the register calls for it (SR:343). PA-41 adds: a GFCI per receptacle group, the fridge on its own floor-level GFCI circuit, and N17 split as the electrician advises.

**D-527 status.** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).

**Expansion (D-569).** Every supply added for growth adds leakage to the GFCI it is on; at full build-out the GST supplies alone may reach about 2.6 to 3.4 mA (P5-415, UNVERIFIED). Under (a) one device reaches its limit first and every added load makes nuisance trips more likely. (c) scales: the register shows when a further split is needed, and D-522 L7 leaves the number of devices open. Growth does not change Ron's advice ((b), with (c) if the register calls for it); it means the register is kept up to date as loads are added, with the nuisance-trip test repeated (C.2.8, after step 17). The layout study's Phase II receptacles (FS:746, :756-757; C.2.4) would be further GFCI points under (c). A plug-in GFCI adapter was listed at $26.99 to $45.98 CAD on 2026-12-19, certification mark not confirmed (SR:39; P5-20).

#### C.3.6 Whether the master e-stop also drops the 12 V node supplies (SAFETY; Q-194 PQ-404)

**Card status.** Q-194: open.

**Why.** D-509 drops track and station power. It does not say whether the turnout and monitor nodes, and so their servos, lose power (item J gap G13, SR:2611).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Nodes stay powered | The master opens the CSB1 leads and the station relays only | Nodes keep reporting on CAN; dead districts already force signals red and drop lined confirmation (D-412); servos move only on commanded moves with JQ-2 (a) | A node fault can still move a servo during an e-stop | None on node design |
| (b) Nodes off too | Master contacts also open the 12 V supplies (mains or DC side) | Every motor in KITT stops | Every e-stop makes all nodes silent (all blocks unknown) and invokes the node passive state (J-5); restart inrush (J-36); more contacts on the master (4 to 9 supplies) | Longer restart procedure |
| (c) Wait for stakeholder report | | | | |

**Ron's advice.** (a), with servo power only during moves (JQ-2 (a)) (SR:3506).

**D-527 status.** Both possible; (b) needs master contacts rated for the supplies.

**Expansion (D-569).** Under (b) the master needs one more contact for every node supply added for growth (4 to 9 supplies before growth); under (a) growth adds nothing to the master. With local supplies at receptacles (C.3.3 (b)), (b) would also need master contacts away from the enclosure, at each supply's location (this report's reading). Growth does not change Ron's advice; it adds to the case for (a).

#### C.3.7 Restoring a booster district after a trip (SAFETY; Q-164 PQ-104)

**Card status.** Q-164: open. Included because it decides how D-441's district latch works on the booster districts.

**Why.** D-441 says power returns only on a person's command. The booster sees only RailSync, so it cannot tell a person's restore from a reconnect, and the documented booster script re-powers on RailSync by itself (P5-110).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Restore from the command station | A person switches track power off and on at the output that feeds RailSync, with every loco e-stopped first | No extra hardware at the booster | Also drops and restores the command station's main district (and the programming track if the whole board is cycled); a supply cycle may reset the CSB1 (with USB through the isolator: UNVERIFIED); meets D-441 only with that output's auto-retry disabled (PQ-111) and the RailSync pair fixed in place | Ties every booster restore to the command station |
| (b) Restore at the booster | A person presses the booster's own reset button (SW101) or a wired reset, with every loco e-stopped first; the booster script must not power on from RailSync alone | The restore is tied to a person at the booster; the main district and programming track are not touched | Whether EX-RAIL on the booster can hold its outputs off until a local input is UNVERIFIED | A reset button within reach of each booster |

Restoring automatically when RailSync returns would conflict with D-441 and is not offered (PQ-104, SR:901-906).

**Ron's advice.** (b), once a bench check shows the booster script can hold its outputs off until the local reset; otherwise (a) (SR:906).

**D-527 status.** Not stated in PQ-104. The reset button SW101 is on the board (main hardware/parts/ex-csb1.toml:25); whether the booster script can hold its outputs off is UNVERIFIED until the bench check.

**Expansion (D-569).** Under (b) each added booster brings its own reset button, which must be within reach; under (a) every booster restore also drops and restores the command station output that feeds RailSync, whatever the number of boosters. Growth does not change Ron's advice.

**Other parts of the same card.** Q-164 also asks PQ-111, where RailSync comes from (MAJOR, P5-127): (a) an 8874 shield on the command station with track C as the feed (about $57.70 CAD, or none if owned); (b) B2's output, recorded as a departure, with auto-retry off; (c) Q-128 option B, replacing D-440. Step 2 advised (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c); the physical audit, which found the pin conflict, now advises PAQ-2 (b) for the test oval (Q-183; D.2.3, E.1.1). It also asks PQ-117, what happens on a dead district (P5-109): (a) stop trains in and towards it only; (b) e-stop every loco and power off that output; (c) power off every output. Ron advises (b) until EX-RAIL knows which loco is in which district. PQ-116 is set out in D.2.12 and PQ-123 in D.2.11; both are in the register, E.1.1. The two short tables below give PQ-111 and PQ-117 in the same form as the other C.3 items; the full PQ-111 table, with the command station pin budget of each option, is in D.2.3, and the PQ-117 register entry is in E.1.1.

**PQ-111, where RailSync comes from (MAJOR; Q-164, the same question as Q-183 PAQ-2).** From system-review.md:953-959 and D.2.3.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) = PAQ-2 (a): 8874 shield on the command station | Shield stacked on the command station; track C is the dedicated RailSync feed to the booster's J110 (about $57.70 CAD, or $0.00 CAD if owned; ownership not recorded; SR:955) | Meets D-412's dedicated output; a B2 short no longer drops A1 and A2 | A third supply; uses every free CSB1 header pin; covers the CSB1's J110, J111 and barrel jack positions (P-12) | Route c has no physical path; the district detectors need an I2C expander with an edge-counting read (P5-108); station holds have no CSB1 pins | Possible with a stated change (L-26 to L-28) |
| (b) = PAQ-2 (b): RailSync from B2's terminal | B2's pigtail lands on a terminal block that feeds the bus, the RailSync pair and the B2 tap; B2's auto-retry disabled; recorded as a departure from D-412 | No extra hardware; about ten free header pins remain (UNVERIFIED, U-301) | A B2 short or a RailSync pair fault stops all three districts after 100 ms | Route c, the detectors and some station holds stay possible | Possible with a stated change (series resistor at J110, about 1.8 k 0.25 W, PA-24; terminal block, L-23) |
| (c) Q-128 option B | Command station A as the dedicated feed, B as PROG; two running districts A1 and A2 on the booster | Meets D-412 without a shield | Removes district B2; replaces the owner's own D-440 arrangement | District plan changes | Not audited separately |

Ron's advice: the physical audit's PAQ-2 (b) for the test oval, revisited with the full-size district plan (PA-40; system-review.md:1819); step 2's earlier advice was (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c) (system-review.md:959). The Q-183 card states that its answer settles PQ-111 too.

**Expansion (D-569), PQ-111.** The shield uses every CSB1 header pin (PA-25), so under (a) nothing is left on the command station for inputs added with growth except I2C; (b) leaves about 5 pins after route c and three detectors (P5-301; count UNVERIFIED, U-301). At full size the command station's output A is a RailSync feed only and B is the reversing section (P5-401), so added districts come from boosters (C.3.4) and RailSync from CS A feeds each added booster at about 4.8 mA (SR:3106 item 5). Growth supports PAQ-2 (b) on the test oval and does not change the advice; at full size the booster scheme and the detector inputs decide the command station pin plan (D.2.3).

**PQ-117, what the command station does when a district goes dead (SAFETY; Q-164).** From system-review.md:999-1006 and E.1.1.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Stop trains in and towards that district only | The interlock note's handler (turnout-interlock:494) | Least disruption | EX-RAIL has no map of which loco is in which district, so the stop may miss a train; a district with power and no DCC stops its locos only when power is removed (P5-109) | Needs a loco-to-district map first | EX-RAIL behaviour on the command station; no new connection (this report's reading, as E.1.1) |
| (b) E-stop every loco and power off the dead district's output | EX-RAIL sends an e-stop to every loco and turns that output off | Stops every loco DCC can still reach and removes power from those it cannot | Every train stops for one district's fault | Restart is a person's command (D-441) | As (a) |
| (c) Power off every output | All districts lose power | Removes power from every loco | Every train on every district stops for one district's fault | Not stated in the record | As (a) |

Ron's advice: (b) until EX-RAIL can tell which loco is in which district, then review (a) (system-review.md:1005).

**Expansion (D-569), PQ-117.** (b) and (c) need no map of which loco is in which district, so they work the same whatever the number of districts. With more districts and more trains (D-501), (b) stops every train for one district's fault and (c) also removes power from every district; (a) disrupts least but needs the loco-to-district map, which grows with every district and train. Growth makes (a) more useful once the map exists, which Ron's advice already provides for ("then review (a)"); it does not change the advice, because (b) is the option that stops every loco DCC can reach until the map exists (safety first).

#### C.3.8 Feeder wire size (decided: D-566, Q-191)

Decided 20:13 UTC 2026-12-22 (13:13 Vancouver, UTC-7): **20 AWG accepted where Cirkitt's check shows WARN** (rating UNVERIFIED), against Ron's advice of 18 AWG. 24 AWG stays a FAIL and is not used; 22 AWG (OK at its 5.00 A limit, no margin) was not picked. Conditions recorded with the decision: Cirkitt's check still reads WARN for 20 AWG; the real rating of the cable actually bought (insulation temperature, stranding, bundling with the return) is confirmed from the maker's datasheet before installation (D-527); the CEC governs in BC, which is not confirmed here (UNVERIFIED). The check's trip ceilings follow NEC 240.4(D), a US reference (Q-191 card).

**State of the check.** The check is not on main. It is in PR #242, open and ready at 388ef24 after 17 review rounds (review/pr242-review-2026-12-22.md:277); the owner's approval row at that head is still needed (D-566). PR #244 (per-wire checks, stacked on #242) is ready at 08a9ec9 (review/pr244-250-review-2026-12-22.md:117) and marks mains wires NOT CHECKED, so the check says nothing about 120 V wiring. PR #250 (S61, check thresholds as adjustable settings, stacked on #244) is ready at 0425bd6 after round 4 (review/pr244-250-review-2026-12-22.md:138); its approval also approves the recommended ranges (D-557) and comes with the owner's answer on Q-192. All three wait for the owner's own approval row at those heads (D-561 has ended); Bassam II's order for the owner is #245 945fc4f, #93 0a186a8, #243 5253c24, #242 388ef24, #244 08a9ec9, #250 0425bd6, #248 ce5f6d7, #251 4115f84 (handoff/ron.md:127); the first of these, #245, has since been approved by the owner at 945fc4f (21:59 UTC 2026-12-22 (14:59 Vancouver, UTC-7), D-572) and #93 at 0a186a8 (22:05 UTC (15:05 Vancouver, UTC-7), D-573), and both merged at 22:09:18 UTC (15:09 Vancouver, UTC-7) (D-575). After the stamp of draft 2, #243 was approved at 5253c24 at 22:21 UTC (15:21 Vancouver, UTC-7), not queued, and the settled order became #243, #248, #251, #242, #244, #250 (D-576); at 22:25 UTC (15:25 Vancouver, UTC-7) Q-192 was answered (a), and #250's head will change in a new round that needs Ron's re-review and a new owner approval (D-578). Section B (B.5) gives the review states. Card Q-192 (SAFETY, open at the stamp) decides whether a value looser than the recommended range is refused or accepted and flagged: under its option (c), short_margin can go down to 1.0, which removes the WARN band that D-566 accepts, and a 5.6 A predicted short against a 5 A trip would read OK (Q-192 card). Ron advises Q-192 (a), refusing looser values. Q-192 is set out in B.5.5 and listed in C.4.8.

**Expansion (D-569).** No effect on growth beyond D-554; the decision and Ron's advice on Q-192 are unchanged, because feeders are under 1 m each with 3 to 7 per block (L-115, L-121; SR:3209), so added blocks add feeders of the same size, and the check grades each wire against its output's trip. The decision rests on every district staying on a CSB1 output (5 A or less): a commercial booster above 5 A (C.3.4 (c), not advised, P5-407) would need the feeder size checked again.

#### C.3.9 Certified products only (SAFETY, MAJOR; Q-130, PQ-5)

**Card status.** Q-130 is the re-ask of the rest of Q-012, which was answered "Not yet" on 2026-12-20. The owner deferred Q-130 at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7): "all of it, no home-built mains wiring included, waits for Ron after Phase 5". This report is that point. Open.

**Why.** D-242 and D-327 already assume certified plug-in supplies with floating outputs, but no decision states the rule, and the supply register that would apply it does not exist (P5-20). Only the GST40A12 has its floating output confirmed from a datasheet (P5-22). The fridge barrel's donor compressor (D-377) is home-modified mains equipment.

The question: once the supply register is ready, adopt certified plug-in products only (cUL, CSA or cETL), one supply per job, a fuse per low-voltage branch and no home-built mains wiring?

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Yes, with the D-377 donor compressor as the one named exception, subject to the #172 statement | The rule applies to every supply and mains item; the compressor is allowed only as D-377 records, with the mains and refrigerant handling stated in #172 before any build | Writes down what D-242 and D-327 already assume; the exception is named, not open-ended | The compressor stays a modified mains appliance; its relay box is unnamed and its refrigerant unknown (P5-11) | The register (P5-20) lists mark, class, floating output, leakage and CAD price for each item; D-403's shared 12 V supply with a fuse per node fits "one supply per job" only if turnout control counts as one job (SR:353) |
| (b) Yes, and revisit D-377 | As (a), with the donor compressor reconsidered | No modified mains appliance in KITT | Reopens a recorded decision; the fridge design (#172) changes | Fridge cooling is redesigned |
| (c) Not yet | No rule | None recorded | The register and the first power-on list (C.2.8 step 3) have no rule to check against | None |

**Ron's advice.** (a), decided before the first power-on (SR:353).

**D-527 status.** Not stated in PQ-5. The register does not exist and G-certified-psu has no output on record (P5-20).

**Expansion (D-569).** The rule applies to every supply added for growth in the same way; it sets no ceiling. Growth does not change Ron's advice. It adds entries to the supply register (P5-20) with each added supply, and each entry's leakage feeds the GFCI register (C.3.5).

#### C.3.10 The old Pi supply (SAFETY; Q-131, PQ-4)

**Card status.** Q-131: the owner answered "Not yet" (07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7)). Open.

**Why.** D-401 adds the official 27 W supply unless the old CanaKit supply (model not recorded) passes H6. The old supply was in the fault path. A supply can power up correctly with a degraded internal insulation barrier, and no H6 step tests that (P5-12).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Buy the official 27 W supply and retire the old one | New supply, about $18.68 CAD (Q-131 card) | Removes a supply from the fault path whose isolation cannot be tested | Small cost; the 27 W product page names no certification mark and its conformity documents were not read (P5-22) | The Pi is earthed only through a 3-prong display cord, if any, because the 27 W supply has a two-pin plug (PA-56) |
| (b) Reuse the old supply if it passes H6 | H6 functional check, then reuse | No purchase | H6 cannot test internal isolation (P5-12) | Model and earthing still to be recorded |

**Ron's advice.** (a), because H6 cannot test the old supply's internal isolation (SR:348; Q-131 card).

**D-527 status.** Both possible. For (b), the old supply's model and rating are not recorded (P5-12: "model not recorded"), so whether it meets the 5 A that PA-15 requires (a 3 A supply does not work, SR:1656) is UNVERIFIED; L-1 states the check: the old unit only if the replacement Pi reads max_current 5000 with it after H6 (SR:1429).

**Expansion (D-569).** No effect on growth beyond D-554; advice unchanged, because the Pi supply feeds only the Pi and the devices on its own ports. USB devices added with growth (stations and BOS units, D-501) go on a self-powered hub with its own supply (PA-15; C.2.7), not on the Pi supply. (a) gives the known 5.1 V 5 A rating that PA-15 requires; (b) leaves that rating unknown, which also favours (a).

#### C.3.11 Summary of the power items

| Item | Card | Status | Ron's advice |
|---|---|---|---|
| Track power stop latch | Q-181 (PAQ-1) | Open, waits for this report | (a); master relay with a spare DC pole beyond the three of the build-out (D-569, C.2.6) |
| Node 12 V supply rule | Q-187 (JQ-1), Q-132 | Open; Q-132 deferred to Ron's proposal | (b), or (a) if measured under about 48 W |
| Full-size node supply location | Q-195 (PQ-406) | Open | (a) for phase 1; (b) revisited for PD-4 and PD-5 once receptacles can change; D-569 conditions: enclosure space, heat allowance and GFCI capacity for more than 7 to 9 supplies, and the layout study's Phase II receptacles when receptacles can change (cost not estimated) |
| Booster scheme | Q-195 (PQ-402) | Open | (a), P5-110 fix as a gate; growth by a fourth CSB1 (about $190 CAD, D-384, plus supply), with an enclosure position, terminal block and master relay pole reserved for it (D-569) |
| GFCI grouping | Q-129 (PQ-3) | Open ("Not yet"); GFCI on the full layout already required (D-522 L7) | (b), (c) if the register calls for it |
| Master e-stop and node supplies | Q-194 (PQ-404) | Open | (a) with JQ-2 (a) |
| Booster district restore | Q-164 (PQ-104) | Open | (b) after a bench check, otherwise (a) |
| RailSync source | Q-164 (PQ-111) = Q-183 (PAQ-2) | Open; Q-183 waits for this report (D-539) | PAQ-2 (b) for the test oval (the audit's advice); step 2 had advised (a), otherwise (c) |
| Reaction to a dead district | Q-164 (PQ-117) | Open | (b) until EX-RAIL knows which loco is in which district, then review (a) |
| Certified products only | Q-130 (PQ-5) | Deferred to this report (Q-130); Q-012 "Not yet" | (a), before the first power-on |
| Old Pi supply | Q-131 (PQ-4) | Open, "Not yet" (Q-131) | (a), replace it |
| Feeder wire size | Q-191 | Decided (D-566): 20 AWG where WARN; check in PR #242, ready at 388ef24 and waiting for the owner's approval row | Was 18 AWG |

**Expansion (D-569).** The Expansion line of each item above governs; the conditions D-569 adds are shown in the advice column. The other D-569 changes in this section are not on these cards: the hub port count of the PA-15 change (C.2.7), the reading that track added beyond the build-out is fed as a new district (C.2.5) and the proposal to repeat the D-331 nuisance-trip test as supplies are added (C.2.8).

### C.4 The fail-safes and safety considerations

#### C.4.1 Safety principles

These rules apply to every part of KITT. Each is a recorded decision or a rule in main's CLAUDE.md.

1. **Unknown counts as occupied** (D-001; CLAUDE.md:40-41). Nothing automatic enters an occupied or unknown block, in any mode. An ambiguous sensor state means STOP and alert. Unknown turnout clearance counts as fouled (CLAUDE.md:42-43). D-567 (JQ-5 (a), 20:17 UTC 2026-12-22 (13:17 Vancouver, UTC-7)): a block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent.
2. **No separation by timing** (D-222). Two trains are never kept apart by timing alone; two-train runs wait for per-block detection. In the beer chain design every release between a train and a machine is a sensor or a person (Ron's step 3 design, review/phase5-steps-3-5/step3-beer-chain-safety.svg; D-425, D-510 (2)); this extension is a design rule, not a separate decision.
3. **Every stop works without the Pi** (D-509). No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK. KITT LINK is not a safety device (CLAUDE.md:75). The CSB1 is the sole authority for track power and motion (D-001).
4. **Passive safe states** (D-540). Every machine has a passive safe state proven with power removed: a spring or weight opens the unloader plates; a brake, self-locking stage or counterweight holds the elevator, the wall lift and the fridge barrel; each is shown under rated load with 24 V removed before any motor run.
5. **People on live runs** (CLAUDE.md:56-57; docs/SAFETY.md:61-62; D-518). The full layout needs two people and e-stop access for every live test, with start and end announced. On the test oval one person is allowed and no e-stop is required; Ron reads D-441 and D-509 as applying on the test oval too (P5-502), to confirm with the owner (A.1.2). Every delivery run is a supervised live test; the person answers the checklist, ON and GO prompts (D-498).
6. **Power ban** (D-215, D-451). Nothing is powered until the conditions are met, and each power-on needs a yes from the owner or the person at the hardware.
7. **USB only to the Pi** (D-267). Nothing on the Pi's header pins; every Pi link behind an isolator.
8. **No live laps with locomotives** until the train interlock is developed (D-481).
9. **Debug mode never bypasses** the e-stop, the stop sequence or power-off on a fault (CLAUDE.md:49-50; D-510 (3)).

**Expansion (D-569).** No effect on growth beyond D-554; the principles are unchanged, because each is a rule that applies to every added train, track section, station and BOS unit and none sets a size limit. Principle 2 bears on growth in trains (D-501): a second train running needs per-block detection on every block it uses (D-222).

#### C.4.2 The layers

![Figure C3. KITT fail-safe layers: what acts, whether it works with the Pi offline, and its status](fig/C3-failsafe-layers.svg)

Figure C3: fig/C3-failsafe-layers.svg. The stage-by-stage view of the same protections along the beer chain is in review/phase5-steps-3-5/step3-beer-chain-safety.svg.

The layers, from the most direct to the one that depends most on software:

1. **Hardwired e-stops.** A person opens a circuit by hand. Master: track and station power. Station: that station's motor power (D-509, D-518).
2. **Track power stop.** Latches track power off; release cannot restore stored speeds (D-441).
3. **District latch after a trip.** A tripped district stays off until a person restores it (D-441).
4. **CSB1 Pi-alive expiry and lined-latch expiry.** EX-RAIL on the CSB1 stops every loco when the Pi stops refreshing it; a route set by the Pi expires on its own (D-441, D-400). The Pi-alive expiry stops a hand-driven train when the Pi stops; the lined-latch expiry does not (I-19, I-7).
5. **Turnout node keep-alive.** A hung node goes passive: servo, lamps and frog feed off, points on the spring, signals dark or red (D-397, D-329, D-412).
6. **Track cut-outs.** A siding section dead unless its machine is in the safe position (D-506; PQ-301 proposed).
7. **Passive safe states.** Machines hold or open with no power (D-540).
8. **Pi checks.** Occupancy from fresh detectors, a block occupied while a turnout in it is not lined, its frog is dead or its node is silent (D-567), arrival checks, leg and hand-off gates (D-001, D-213, D-222, D-425).
9. **People.** Supervision, confirmations, e-stop reach (D-518, D-498).

A train driven by hand from the CSB1 console bypasses the Pi and every Pi gate (D-425, P5-39). It is stopped only by the e-stops and the track power stop (layers 1 and 2), a district trip (layer 3), the Pi-alive expiry when the Pi stops (part of layer 4) and the track cut-outs (layer 6). A further protection outside the layers is D-438: analog (DC) mode off on every decoder, so a steady DC level on a district cannot drive a loco past every software stop (P5-5).

**Expansion (D-569).** No effect on growth beyond D-554; advice unchanged, because each layer is repeated per added item: layer 1 per added station and reach point (C.2.6), layers 2 and 3 per added CSB1 output (C.3.1, C.3.7), layer 5 per added node, layer 6 per added station siding, layer 7 per added machine and layer 9 along a longer route (Q-196, C.4.8). Layer 3 on booster districts depends on the P5-110 fix, and every district added for growth is a booster district (C.3.4).

#### C.4.3 Stops that must work without the Pi or KITT LINK

From system-review.md step 5 (SR:3673-3685).

| Stop or protection | Decision | State | Covered in |
|---|---|---|---|
| Master e-stop: drops track and station power | D-509, D-522 L5 | Drafted only as one stop in a CSB1 DC lead (POWER.md on feature/control-enclosure); main records it as a placeholder (hardware/wiring/kitt-system.toml:74-85); does not latch as drawn; phase 1 reach along the kitchen legs not shown (P5-414) | PA-1; Q-181; P5-414 |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | D-509, D-518 | Not designed: one relay per station, contacts into each Rev H J2 and J6 | P5-40, PA-30 |
| Latching track power stop, proven on the bench before the first live run | D-441 | Not built | PA-1, P5-2 |
| District latch-off after a trip; power back only on a person's command | D-441 | Not built; booster districts cannot latch or report | P5-3, P5-110; Q-164 |
| CSB1-side Pi-alive expiry; lined latches expire in EX-RAIL | D-441, D-400 | Not built; needs one standing CSB1 writer | P5-103; Q-163 |
| Turnout node keep-alive: node passive, points on the spring | D-397, D-408 | Not built; the switch part is not buildable as drawn | J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom, fail-safe | D-506, D-510 (1) | Not built | P5-13, PA-8 |
| Machine passive safe states, proven with power removed | D-540 | Not built | PA-4, PA-5 |
| Test oval today: a hand on the track power cut | Owner acceptance of 2026-12-11, not a D-id (CLAUDE.md:66-70) | The only Pi-independent stop on the test oval, for the supervised drive | docs/supervised-drive.md; P5-2, P5-4 |

Rules for KITT LINK that follow from D-509 and CLAUDE.md:75 (SR:3694-3698, rules 1 to 3): no stop is wired to the Pi or decided by KITT LINK; any e-stop state KITT LINK shows is an indication only, read from a contact on a board already on a Pi link (open on Q-197 PQ-501); KITT LINK's software stops are labelled as software stops and never presented as the e-stop.

**Expansion (D-569).** No effect on growth beyond D-554; advice unchanged, because each stop in the table is per item (per CSB1, per station, per node, per machine) and is added with that item. The master e-stop's contact count is the one fixed quantity, and C.2.6 gives the expansion-friendly sizing (a spare DC pole). Each e-stop indication added to KITT LINK under PQ-501 needs a contact on a board already on a Pi link (Q-197), so added stations bring their own.

#### C.4.4 Every interlock and fail-safe

From system-review.md step 3 (SR:2718-2745). "Pi offline" says whether it still acts when the Pi has stopped. "Hand-driven train" says whether it stops a train driven by hand from the CSB1 console.

| Id | Interlock or fail-safe | Where it acts | Pi offline | Hand-driven train | Status |
|---|---|---|---|---|---|
| I-1 | Train held at the loading spot until STATE BOTTOM follows LOADED (D-265, D-294) | Pi leg gate | No new leg starts | No | Decided; run service not built |
| I-2 | Loading siding cut-out: open unless the cart is at the bottom, open on a broken wire or failed relay (D-506) | Relay in the siding feed | Yes | Yes | Decided; relay, coil supply and second pole not designed; a welded contact is not detected (BC-306) |
| I-3 | Cart at bottom holds a train off the Pi (D-510 (1), in principle) | The D-506 cut-out, or a CSB1 input every leg checks | Yes | Cut-out: yes; CSB1 input: routes only | Method to evaluate; a CSB1 input has no pin (P5-301) |
| I-4 | Far stop beam through a siding node with a per-beam test, failing to stop (D-517) | EX-RAIL | Yes | No | Decided; node and CSB1 input not designed |
| I-5 | Timeout on the near and far beams | EX-RAIL | Yes | No | Proposed; sketch not written |
| I-6 | Arrival check: far beam, fresh BD20, RFID tag, speed 0, no unexpected block | Pi | No new step | No | Proposed; readers and BD20 paths open |
| I-7 | Lined confirmation with latch expiry, IR foul check, reservation (D-249, D-400, D-001) | EX-RAIL with a Pi-set latch | Latch expires | No | Decided; not built |
| I-8 | Every block known EMPTY by a fresh BD20; no timing separation (D-001, D-213, D-222) | Pi dispatcher and EX-RAIL reservation | Reservation only | No | Decided; a cut section reads clear (P5-305) |
| I-9 | Fridge releases only after STATE ARMED | Pi | Nothing released | n/a | Sketch only; the protocol's example releases before ARMED |
| I-10 | Fridge door interlock, thermistor range fault, compressor minimum off time (D-437) | Fridge board | Yes | n/a | Decided; not designed |
| I-11 | Unloader moves only after the Pi confirms the train stopped; plates open and clear otherwise, proven by a fail-safe sensor (D-425, D-511 (3)) | Pi and unloader board | Plates stay open | No | Decided; "train stopped" undefined (P5-306) |
| I-12 | Not-home hold at the CSB1 or the station node, checked by every leg (D-511 (4)) | EX-RAIL | Yes, if a CSB1 input | Routes only | Decided; no CSB1 pin |
| I-13 | Next leg held until S7 reads clear (D-425) | Pi | No new leg | No | Decided |
| I-14 | Gondola at top and empty before the roll-off (PA-10) | Pi | Unloader does not start | n/a | Through the Pi only |
| I-15 | Hand clear before the lift moves | Lift board | Lift stops | n/a | Open, asked of riley316 |
| I-16 | Hatch OPEN proven and fresh before entry; never closes on a train | Open (Q-155) | Open | Open | Deferred to task R-wall-hatch (D-502) |
| I-17 | Station e-stop: removes that station's motor power (D-509) | Relay per station into J2 and J6 (PA-30) | Yes | Not the train (P5-308) | Decided; not designed |
| I-18 | Master e-stop: drops track and station power (D-509) | Master relay | Yes | Yes | Decided; does not latch as drawn (PA-1, Q-181) |
| I-19 | Pi-alive expiry stops every loco (D-441) | EX-RAIL | Yes | Yes | Decided; not built |
| I-20 | No station moves after power-up or RESET until the Pi has confirmed the train state (D-510 (2)) | Station firmware | Nothing moves | n/a | Decided; the elevator firmware breaks it (PA-5, P5-304) |
| I-21 | A station debug mode never bypasses the hand and pinch protections (D-510 (3), D-504) | KITT LINK and firmware | n/a | n/a | Decided; not built |
| I-22 | Passive safe state, proven with power removed (D-540) | Each machine | Yes | n/a | Decided; no mechanism designed except riley316's plate study |
| I-23 | Every delivery run supervised; ON and GO answered by a person; on the full layout two people and e-stop access (D-518, D-498; CLAUDE.md:56-57) | People | n/a | n/a | Decided; the full-size test order does not yet state the two-person rule (review/delivery-bod-check-2026-12-22.md MAJOR 6) |
| I-24 | Unloading siding cut-out: feed closed only with the plates open and clear, a pickup key switch at RUN and the ES2 relay energised (PQ-301 (a)) | Relay in the unloading siding feed | Yes | Yes | Proposed; UNVERIFIED (BC-307, BC-309); open on Q-193 |
| I-25 (report) | A block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent (D-567, JQ-5 (a)) | Pi occupancy and EX-RAIL reservation | Reservation only | No | Decided 2026-12-22; not built |
| I-26 (report) | Analog (DC) mode off on every loco decoder (CV29 bit 2 off), re-checked after any decoder reset (D-438) | Each decoder | Yes | n/a: it stops motion from a steady DC level, not a DCC command (P5-5) | Decided; done at the first decoder programming session (C.2.8 step 15) |

I-25 and I-26 are added by this report; they are not in the step 3 table (SR:2718-2745), which was written before D-567 and does not list D-438. For I-25 the "Pi offline" and "Hand-driven train" cells follow I-8, the occupancy rule it extends; that is this report's reading. No entry in this table is recorded as built or tested.

**Expansion (D-569).** Most interlocks are per station, per siding or per block and are repeated for each one added: the station and machine interlocks (I-1 to I-6, I-9 to I-17, I-20 to I-22 and I-24) for each added station or machine, I-7 for each added turnout, I-8 and I-25 for each added block and I-26 for each added loco decoder; I-18, I-19 and I-23 are layout-wide and are not repeated (this report's reading of the table above). Advice unchanged. The ones that do not scale are those that need a CSB1 input (I-3 by its CSB1-input variant, I-4 and I-12): the command station has about 5 free pins after route c and three detectors (P5-301; count UNVERIFIED, U-301), so added stations cannot each take CSB1 inputs. How station holds and stop beams reach the CSB1 is Q-193 PQ-305 (Ron advises (b), with (a) for the remaining inputs, questions.md:23; D.2.8), set out in D.2.8 with its own expansion line; relay cut-outs need no CSB1 pin, and D.2.8 states that growth moves the remaining inputs to (a)'s I2C expander form (expander support UNVERIFIED, U-302). Each added relay cut-out (I-2, I-24) is a further single point of failure unless monitored (C.4.6).

#### C.4.5 Pinch and fall hazards

From system-review.md step 3 (SR:2780-2795). Every figure is an estimate from a model or a design note, not a measurement.

| Id | Hazard | Figures (estimate, source) | Covered by | Open |
|---|---|---|---|---|
| H-1 | Unloader plates close on a hand | Up to about 48 N for up to about 2.5 s; about 3.3 N left on power cut, freed by hand at about 3.7 N (riley316's model, #173) | D-482, D-511, D-535, D-540 | Release links left off for bench testing only (D-535) |
| H-2 | Wall lift basket crushes a hand at the pickup opening | Lead screw force up to about 460 N before losses at 0.59 N.m (P5-303) | Nothing decided for the lift; the D-540 hold can keep a trapped hand trapped | PQ-304 on Q-193 |
| H-3 | Elevator cart, belt and ramp | 150 mm/s mid-shaft (PR #189 main.py:98) | D-510 (2) | Guarding UNVERIFIED; homing at power-up (PA-5) |
| H-4 | Fridge barrel | Inside the box; motor and switches on the warm side (#172) | D-437 door interlock | Door interlock not designed |
| H-5 | Fingers between the train and station parts | 2.5 mm to the gondola and 3.3 mm to the tower legs at 193 mm track offset (#173) | None | P5-315, PQ-301 |
| H-6 | Hatch slab on a hand or a train | Slab of 356 g; about 2.4 N on a train (#173 comments, riley316) | None | R-wall-hatch (D-502) |
| F-1 | Can falls at the elevator top transfer with no car present | Rail at about 2.30 m (D-523); can about 0.37 to 0.39 kg | Pi arrival check only | PQ-303 on Q-193 |
| F-2 | Can released at the fridge outlet with the cart off the bottom | Outlet height not recorded | Pi sequence only (I-9) | P5-311 |
| F-3 | Can thrown from the car at a stop, or on a curve over people | Deceleration momentum set to 0 (myAutomation.ino:97-99) | L22 containment, required over desks, kitchen island, lounge and pool table (D-531, D-532) | Can retention on the car not designed (P5-302) |
| F-4 | Can rolls off the unloader with no gondola under it | Not quantified | Pi only | PA-10 |
| F-5 | Gondola rises with a can or a hand in it when the empty beam fails clear | Not quantified | None | PA-9: break-beam sensors read clear on a broken wire |
| F-6 | Person on a step reaching to the car at about 2.30 m at the first full-size runs | D-511 (1), D-519, D-524 | ES2 in reach (FS:701); two people | A dead siding during the pickup needs the key switch of PQ-301 (a) |

**Expansion (D-569).** No effect on growth beyond D-554 on the hazards already listed; advice unchanged, because each hazard belongs to a station or a stretch of route. Each station, lift or BOS unit added under D-501 brings its own pinch and fall hazards, to be listed in the same form before it is built, and each route section added over desks, the kitchen island, the lounge, the pool table or the arrival seating needs the L22 containment (F-3; D-531, D-532).

#### C.4.6 Single points of failure

From system-review.md step 3 (SR:2747-2763). "Fails toward" says whether the failure leaves the system safe.

| Point | What depends on it | Effect when it fails | Fails toward |
|---|---|---|---|
| Raspberry Pi 5 | Every hand-off between stations and every leg start | Nothing new starts. Machines in motion finish their step, because no firmware stops on Pi silence today | Safe once the D-545 link specs are in firmware; unsafe today |
| Powered USB hub H1 | Every J5 adapter and the BOS-1 isolator | Every machine link lost at once | As above |
| Command station CSB1 | All track power and motion | Track power off; EX-RAIL tasks lost; safe start needed | Safe, if the stop latches (PA-1) |
| Run service and dispatcher | Sequencing | No new leg | Safe |
| Far stop beam at each spot | The stop | A missed stop ends on the timeout; a receiver stuck at "beam seen" is caught by the per-beam test | Safe as designed |
| Elevator bottom switch | The elevator's IN1 input and the D-506 relay (two contacts on one actuator) | A stuck actuator reads "at bottom" on both: the cut-out closes with the cart up | Unsafe: common cause (PA-8) |
| BD20 path (hut 0 Mega or turnout Mega) | Arrival check, block EMPTY | Blocks UNKNOWN, trains held | Safe |
| CAN gateway | RFID and turnout states | UNKNOWN, trains held | Safe |
| Each station board and its 24 V supply | That station | Station stops; passive state required | Safe only with the D-540 mechanisms |
| Master e-stop relay | Track and station power | A welded contact leaves power on | Unsafe without a monitored relay |
| D-506 loading cut-out relay | The dead loading siding while the cart is off the bottom | A welded contact leaves the siding live with the cart up, undetected | Unsafe: needs a force-guided relay with a monitored auxiliary contact, or a contact read-back before each GO (UNVERIFIED, BC-306) |
| Proposed unloading cut-out relay (PQ-301) | The dead unloading siding | As above | Unsafe unless monitored (UNVERIFIED, BC-307) |
| Supervising people (two at full size) | Every live run | Run cannot continue | Safe |

Power items that add single points of failure: one 12 V supply for all four turnout nodes (all four drop together, C.3.2); one GFCI for the whole layout (a trip drops the Pi with everything else, C.3.5); one booster supply shared by two districts (whether it holds one district up during a short on the other is UNVERIFIED, SR:3109).

**Expansion (D-569).** Growth makes two of these points larger and repeats two others; the recommendations (a monitored master relay, a force-guided or read-back cut-out relay) are unchanged. Hub H1 already takes 7 to 10 devices before any station or BOS unit is added (SR:2810), so each device added with growth widens what one hub fault loses; the expansion-friendly form of PA-15 in C.2.7 (spare ports, or a second station hub H2, Q-184) also splits that common-cause loss (P5-152). One GFCI for the whole layout drops more with each added load, which C.3.5 (c) addresses. Under C.3.4 (a) each added booster repeats the shared-supply point for its pair of districts (U-420), and each added relay cut-out repeats the welded-contact point unless monitored.

#### C.4.7 What a person must confirm

From SR:2765-2778.

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | Two people: one at the pickup or station, one with e-stop reach watching KITT LINK; start and end announced | CLAUDE.md:56-57; docs/SAFETY.md:61-62 |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1) |
| Start a run | Checklist, ON and GO answered by a person; CHECKED typed | D-498; CLAUDE.md:56-58 |
| Unloading | Types TAKEN until the unloader is commissioned | D-511 (1) |
| Make the unloading siding dead before reaching in | Pickup key switch at PICKUP, if PQ-301 (a) is chosen | PQ-301 (proposed, UNVERIFIED) |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | P5-102 |
| Restore track power after a trip | A person; no automatic retry | D-441 |
| Each power-on, including a GFCI reset | The owner or the person at the hardware | D-215, D-451; P5-21 |

**Expansion (D-569).** No effect on growth beyond D-554; advice unchanged, because each confirmation is per run, per order or per power-on and does not depend on the size of the layout. Each BOS unit added under D-501 is a further place to tap a card (D-501 (1)); on a longer route the staffing rule asks more of the person with e-stop reach (Q-196, C.4.8).

#### C.4.8 Open safety cards in other sections that bear on the fail-safes

| Card | Question | Where it is set out |
|---|---|---|
| Q-193 | Unloading siding cut-out (PQ-301), can-fall protection (PQ-303), wall lift pinch (PQ-304), how station holds reach the CSB1 (PQ-305) | Beer chain section; SR:2915-2987 |
| Q-194 | Wellness reversing section (PQ-401), proof that PD-2 is live (PQ-403), master e-stop and node supplies (PQ-404, C.3.6), turnouts over desks (PQ-405) | Full-size layout section; SR:3443-3540 |
| Q-197 | KITT LINK e-stop indication (PQ-501) and the KITT LINK work before the first live run (PQ-503) | KITT LINK section; SR:3941-4047 |
| Q-180 | Rev H J5 and J3 share one connector part: a J5 serial lead fits the motor connector and would put up to 24 V motor output on the Pi side (PA-6); waits for this report (D-551) | Physical audit section; SR:1862-1872 |
| Q-187 | Servo holding and brown-out (JQ-2, JQ-3) | C.3.2 |
| Q-190 | MAJOR. Phase 1 with 6 or 8 turnouts. The owner confirmed "Wait for stakeholder report" at 20:42 UTC 2026-12-22 (13:42 Vancouver, UTC-7) (D-568), so it is an open question in this report under D-533. Partial answer shown: the owner's earlier row (20:14 UTC, 13:14 Vancouver, UTC-7), superseded by D-568, leaned to (b), 8 turnouts with T-W and T-S fixed and dead until their nodes are fitted. Ron advises 8, fixed and dead until their nodes exist (questions.md:20). Both cases are kept | Section A (A.5); E.1.5; C.3.3 |
| Q-196 | SAFETY. PQ-502: who watches the train on the full layout. (a) operator at KITT LINK and an escort who walks with the train within reach of the route e-stops; (b) one person who walks with the train (against the two-person rule); (c) operator with wired USB route cameras plus the second person. Ron advises (a). Bears on C.4.1 principle 5, C.4.7 and layer 9 | Section B (B.9); SR:3941-4047 |
| Q-192 | SAFETY. Cirkitt check settings: whether a value looser than the recommended range is refused. Under option (c) short_margin can drop to 1.0 and remove the WARN band that D-566 relies on. Ron advises (a). The answer comes with the owner's approval of PR #250, ready at 0425bd6, which also approves the recommended ranges (D-557; review/pr244-250-review-2026-12-22.md:138) | Section B (B.5.5); C.3.8 |
| Q-164 | SAFETY. Besides PQ-104 (C.3.7): PQ-111, where RailSync comes from (MAJOR, P5-127), and PQ-117, what happens on a dead district (P5-109) | C.3.7 (short tables for PQ-111 and PQ-117); Section D (D.2.3); E.1.1 |
| Q-183 | MAJOR. PAQ-2: RailSync source and the command station's spare pins; (a) 8874 shield as a dedicated RailSync output, (b) RailSync from B2's terminal. Ron advises (b) for the test oval. Answered "wait for the stakeholder report" at 06:37 UTC 2026-12-22 (23:37 Vancouver 2026-12-21, UTC-7). PAQ-2 (b) is also what would let one full-size district move to the command station (C.3.4) | Section D (D.2.3) |
| No card (JQ-6) | SAFETY. Frog relay rating, deferred to this report by D-541 (7). (a) accept the G2R-1-E for both frog relays with the switching rule (only the enable contact makes and breaks frog current; the route relay changes over only with the enable open) and the firmware delays; 16 A continuous against 6 to 10 A pulses; NC rating not listed by UL and CSA; contact wetting below 100 mA, so a periodic frog continuity check. (b) a heavier relay: no advantage found; larger coil and part. Ron advises (a) | SR:2438-2444; C.2.5 |

**Expansion (D-569).** The result for each card, as it bears on the fail-safes. Where a card's own section gives a fuller expansion line, that line governs.

- **Q-193** (Ron advises (a), (a), (a), (b) on PQ-301, PQ-303, PQ-304, PQ-305; questions.md:23). PQ-301, PQ-303 and PQ-304 are per station: each station added under D-501 needs its own cut-out relay, can-fall protection and pinch protection, and none sets a ceiling (this report's reading). PQ-305 (b) is the growth-friendly answer for station holds because relay cut-outs need no CSB1 pin (D.2.8). The choices on PQ-301, PQ-303 and PQ-304 are unchanged. On PQ-305 D.2.8 governs: Ron's advice is (b) with (a) for the remaining inputs, and growth moves those remaining inputs to (a)'s I2C expander form rather than direct header pins (expander support UNVERIFIED, U-302; the expander is not chosen or priced).
- **Q-194.** PQ-404: C.3.6 (growth adds to the case for (a)). PQ-403 (a) adds one monitor node and about 5.2 W per district without a turnout (SR:3486), which scales. PQ-401 (a) uses the command station's output B for the wellness reversing section; this report's reading is that a second reversing section added with growth would need a booster output in BOOST_AUTO ((b), UNVERIFIED) or a separate reverser ((c), no part chosen), because CS A is the RailSync feed (SR:3088-3098). PQ-405 is the case D-569 names: (b) deletes the north passing siding, which removes one passing place (SR:3518) and, on this report's reading, limits running more than one train (E.1.5, Q-194 PQ-405). Flexibility favours keeping the passing place: (a) keeps it only if a scale drawing shows it fits (UNVERIFIED, U-425); (c) keeps it only by amending a safety rule (L11), which D-569 places after safety. Ron's advice on the card is (b) unless a scale drawing shows (a) fits (SR:3522); its D-569 revision is stated in E.1.5 (Q-194 PQ-405), which governs; this section does not restate it.
- **Q-197.** PQ-501 (a): each added station's e-stop indication needs a contact on a board already on a Pi link (C.4.3), so it scales per station. Advice unchanged.
- **Q-180.** No effect on growth; advice unchanged, because the J5 and J3 connector clash is on each Rev H board and the fix is applied per board (change J5 on the D-530 order if PCBWay has not started, or control the leads, or leads plus a second isolator; Ron advises changing J5 if possible, otherwise leads plus isolator, questions.md:37). Every Rev H board added for growth needs the same fix.
- **Q-187.** JQ-2 (a) (servo powered only during a move) and JQ-3 (a) (brown-out reset at 4.3 V) are per node and set no ceiling; advice unchanged. JQ-1 is in C.3.2.
- **Q-190.** (b), 8 turnouts with T-W and T-S laid fixed and dead, leaves the two junctions where later phases join the inner loop already in the track, so the inner loop is not lifted later (questions.md:20; layout study 6.3c; SR:3080; E.1.5); with 6 turnouts M-PD1 is needed (D-568). Expansion favours (b), which is Ron's advice on the card and the earlier partial lean; advice unchanged; the question stays open under D-533. No cost is recorded for either case.
- **Q-196.** As B.9: under (a) a longer route asks only for more route e-stops within an escort's reach (L5); USB cameras ((c)) cannot reach past about 30 m from the Pi (PA-16). (a) remains the expansion-friendly option; advice unchanged.
- **Q-192.** No effect on growth; advice unchanged, because the check thresholds apply to every wire and output in the same way, whatever their number.
- **Q-164.** PQ-104 (C.3.7), PQ-111 and PQ-117 (C.3.7): advice unchanged.
- **Q-183.** PAQ-2 (b) leaves about 5 CSB1 pins after route c and three detectors (P5-301; UNVERIFIED, U-301), against none with the shield (PA-25); at full size it would also free booster 1 B, at the P5-127 safety cost (C.3.4). Expansion supports PAQ-2 (b) on the test oval (D.2.3); advice unchanged.
- **JQ-6.** No effect on growth; advice unchanged, because the frog relay rating and the switching rule apply to each turnout's relays, and every district stays on an output of 5 A or less (P5-407), so the 6 to 10 A short pulses do not rise with growth.

