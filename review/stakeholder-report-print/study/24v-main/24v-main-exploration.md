# One 24 V main supply for the machines: exploration study (not a decision)

Written 01:40 UTC 29 December 2026 (18:40 Vancouver 28 December, UTC-7) on `coordination` at a3046bcd, for D-826 item 3. Paper only. Nothing here is decided, bought, built, wired or powered; the power ban (D-215 as amended by D-451) stands. No page was edited. The page source files cited as P202 and P204 are working-tree edits by another session, not committed at a3046bcd; where a fact also has a primary source, the primary source is cited.

Rules used: every number names its source (file and line, or file and section), or reads "not known: <role>". (E) = estimate in the source. "Analysis" marks a conclusion of this study drawn from the sourced facts, with the reasoning given; it is not a fact from a source and not checked by a second reader.

Short keys:

| Key | File |
|---|---|
| ES | `review/stakeholder-report-print/study/stop-design/emergency-stop-design.md` (stop design, second version, 25 December, proposed; identical to `review/emergency-stop-design-2026-12-25.md`) |
| LH | `review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md` (lift and hatch design, 25 December, proposed) |
| TE | `review/drafts/host-questions-2026-12-25/track-electrics.md` (track electrics paper, section 3 "A 24 V line along the track") |
| TEC | `review/drafts/host-questions-2026-12-25/check-signals-track-electrics.md` (check of TE) |
| HC-T | `review/stakeholder-report-print/study/hardware-check/track.md` |
| A, E, F, G, H | `review/stakeholder-report-print/rev100/facts/A-track-power.md`, `E-load-lift-fridge.md`, `F-unload-order.md`, `G-hatches-layout.md`, `H-control-safety-software.md`, each read with its `.corrections.md` |
| ARMS | `review/stakeholder-report-print/study/arms-design/barrier-arms-design.md` |
| SAF | `origin/main:docs/SAFETY.md` at e60094dd |
| DEC | `decisions.md`, by D-number (line in brackets) |
| P204 etc. | `review/stakeholder-report-print/rev100/pages/<page>/sources.md` (report pages derived from the files above; working tree, not committed) |
| OV | `review/drafts/test-oval-2026-12-24/test-oval-system.md` |

---

## 1. What the host decided and intends

1. **D-825 (1)** (DEC line 622), host marks on the 219-page sample: "24v MAIN ???? BUCK CONVERTOR" on "1 power supply, 12 V" (sample page 184) and "24V MAIN AND BUCK CONVERTOR" on the 12 V and 24 V supply rows (sample page 187) (`rev100/host-marks-219.md`:115). Recorded as a host design call: one 24 V main supply with buck converters in place of the separate 12 V supplies. Ratings and models: not known (P204).
2. **D-826 (3)** (DEC line 623), host's answer to "Does the 24 V main also replace each machine's own 24 V supply?": "that would be the intent. nned to explore this." Recorded as: intended by the host, not designed; the stop, fusing and 0 V separation for one supply are to be explored before it is decided.
3. **Earlier host instruction, D-724** (DEC line 521): "24 V along the track, one fused pair and its own supply per machine: **explore in the report**." D-826 is newer and states a different intent (one supply for all). Both ask for exploration; neither decides.
4. **D-720** (DEC line 517), a wish, not decided: "24 V along the track by a Red Seal electrician".

Status for this study: the 12 V part (huts and nodes on bucks from the main) is a host design call (D-825). The machine part is intent only (D-826). This study covers the machine part and the parts of the 12 V call that touch it.

---

## 2. What the existing designs assume

All rows are PROPOSED (ES, LH) unless marked. D-761 (DEC line 558) puts the stop drawing in the report and keeps the design behind it a proposal.

### 2.1 Supplies, ratings and Class 2 status

| Load | Supply as designed | Rating | Class 2 (power-limited) | Fuse | Source |
|---|---|---|---|---|---|
| Fridge, track lift (loading lift at A), unloader, wall lift | one 24 V supply per machine, floating | 3.5 to 4.2 A | stated: "Class 2" | 4 A at the supply, ahead of K-S1 | LH:106, LH:360; A H-69, H-71 (A lines 169, 171); ES:84 |
| Same machines, lift designer's own list | Mean Well LRS-75-24, 24 V 75 W, $15.89 CAD, "likely enough for the loading lift and the unloader (not checked against the load)"; not ordered | 75 W | not stated | not stated | E corrections (PR #189 comment 8124401935, 27 December) |
| Unloader and wall lift (BDT-1, PR #282 v3) | one LRS-75-24 feeding both Rev H boards through a 24 V star-point terminal strip; "24 V DC supply, 3 A or more" | 3 A or more | not stated | Rev H F1 only; fuse per branch at the strip NOT KNOWN | F lines 133, 138, 169, 170; F 8 item 3 (line 379) |
| Hatch 1, hatch 2 | one 24 V supply per hatch, floating; candidate Mean Well GST90A24-P1M, 24 V 90 W, $46.36 CAD | "1 A or more now, 3 A with a later motor" | LH:107 does not state Class 2; sheet H line 224 lists all six 24 V supplies as Class 2 (citing ES); ES:84 does not state it. **Unclear: coordinator** | 1 A on W30, sized for the hand-pulled hatch with no motor; hatches are motorized (D-795), so the hatch load and fuse are not known: hatch designer | LH:107, LH:420; G-051 (G line 128); A corrections (H-70, H-71, P-48, P-49) |
| Stop loop (SR-M, SR-T, K coils, lamps, optos) | 24 V, floating, always on | 1 A; load 0.34 A (E) | stated: "Class 2" | 1 A | ES:65, ES:297 |
| Turnout huts, zone nodes A and B, hatch nodes 17 and 18 | MEAN WELL GST40A12, 12 V 3.34 A, floating; two nodes per supply on the oval (D-633); four supplies at full size | 12 V 3.34 A (40 W) | not stated | 2 A fast per node at the supply end | A P-11 (A line 197); D-633 (DEC line 430); LH:105, LH:733; G-059 |
| Hut 0 | own floating 9 V | 9 V 1 A (oval draft) | not stated | Mega regulator | LH:214; A P-14 |
| Command station and booster (track) | two kit supplies, 15 V 5 A, bought | 15 V 5 A each | not stated | none in the 15 V line unless the supply can deliver more than 5 A | A H-15, H-16; ES:95 |
| FLOW panel at the track lift | own 24 V to 5 V converter, 1.5 A or more, on 0V-TLIFT | 1.5 A or more | n/a | 1 A on W39 | LH:91, LH:366 |
| Each Rev H board | the machine's 24 V into J1; F1 3 A slow-blow (Littelfuse 0452003.MRL), D1 SS54 Schottky in series, U1 TI LMR51430 buck 24 V to 5 V, 3 A | n/a | n/a | F1 3 A slow on the board | E lines 96, 101, 102; A H-74 |

- No supply in the 24 V design is chosen. riley316: "The 24 V supplies are not in hand" (E line 79). Leakage and inrush of every 24 V supply: not known: lift designer, hatch designer (A N-18, line 516).
- No decision row in DEC (searched to D-826) makes Class 2 a requirement. It is a requirement of the proposals (LH:106, ES:297, TE:139). TEC:132 adds that Class 2 "comes from the supply, not only from the fuse": the supply must be marked Class 2, with a Canadian mark and a floating output; the electrician confirms.
- HC-T:552 and HC-T:607: the LH range 3.5 to 4.2 A reaches just over the Class 2 limit at 4.2 A (limit in 2.7 below). HC-T:609: behind a Class 2 supply a 4 A fuse cannot open; the supply's own limit is the protection.

### 2.2 What K-S1, K-S2 and the master stop cut, and where

1. Each 24 V supply, then its fuse, then a working contact of K-S1, then one of K-S2, then W17 (machines) or W30 (hatches) (ES:84; LH:360, LH:420, LH:441). Groups: **a** = fridge, track lift, hatch 1; **b** = unloader, wall lift, hatch 2 (ES:85).
2. K-S1a, K-S1b, K-S2a, K-S2b: Omron G7SA-3A1B, 24 V coil, force-guided; a welded working contact keeps its rest contact open and RESET M is refused (ES:91; A H-72). Each relay has three working contacts, so each group of three supplies uses all three (ES:84-85, 91).
3. SR-M contact 1 drives K-S1a and K-S1b; contact 2 drives K-S2a and K-S2b; RESET M passes the rest contacts of all four (ES 3.2, lines 65 to 71).
4. "Only the plus is switched. Supplies float." (ES:96).
5. The master leaves the 24 V supplies energized inside the cupboard as far as K-S, and leaves the huts, zone nodes, stop circuit, RONALD and the fridge 120 V on (ES:28).
6. Second way to cut track: the master cuts hatch 1's 24 V; K4a and K4b, whose coils hang on hatch 1's 24 V, drop and open the hatch output and SR-T (ES:52; LH:292; ES:297, "K4a and K4b hang on hatch 1's 24 V: 42 mA").
7. Hatch stops ES3 and ES4 break both poles of that hatch's 24 V, "one pole in plus, one in minus" (ES:26, ES:111; LH:288). Three optos prove both poles at each press; their tap lies behind K-S2 (LH:297 to 301; LH section 12 §A6).
8. Station stops ES1, ES2a, ES2b act on the station safety relay: contact 1 in the Rev H J2 motor feed, contact 2 in the brake feed, contacts 3 and 4 in the clear lines to the rail relays K-R1, K-R2 (ES 3.3). They do not cut the branch supply; the Rev H logic stays up because its buck sits ahead of J2 (A P-51; E line 157).
9. Contact data used by the design: G7SA "6 A at 30 V DC; 1 A inductive at 24 V DC" (LH:110). ES uses 6 A for its contact check (ES:303). Which of the two ratings applies to a branch with a motor driver behind it is not stated: coordinator.
10. Machine 24 V lost: brake grips, plates open, rails there dead; RESET needed (ES:286). Removing 24 V does not hold a load; each machine needs its spring, brake or counterweight (TE:172; D-540, DEC line 337). The brakes are not chosen or fitted (E line 48).

### 2.3 Fuses

| Place | Rating | Source |
|---|---|---|
| Each machine supply, ahead of K-S1 | 4 A | LH:360; A H-71 |
| Each hatch supply (W30) | 1 A, for the hand-pulled hatch; motorized hatch fuse not known: hatch designer | LH:420; A corrections; G-285 (G line 488) |
| Stop loop | 1 A | ES:65 |
| Each Rev H board | F1 3 A slow-blow, on the board | E line 101; A H-74 |
| Machine card wiring (W18) | 1 A fuses | LH:361 |
| FLOW panel converter (W39) | 1 A | LH:366 |
| Brake feed (W20) | 1 A | E line 160 |
| Each node on the 12 V | 2 A fast, at the supply end | A P-11; G-199 |
| BDT-1 star point, per board branch | NOT KNOWN: lift designer | F line 379 |

TEC:131: starting at 4 A, "check that it does not blow when a motor starts"; 5 A is too large for the Class 2 limit unless the supply is itself a marked Class 2 type.

### 2.4 Floating 0 V, per machine and per node

1. LH:451: "Named 0 V, none joined to another, to the rails or to earth: node A, node B, node 17 and node 18 (these two share one supply), huts, 0V-FRIDGE, 0V-TLIFT (also the FLOW panel and its converter), 0V-UNL, 0V-WLIFT, hatch 1, hatch 2, station bus, CAN bus, stop loop, hut 0, 0V-CALL (...), track."
2. LH 3.4 (line 188): on the machine card "The node's 0 V touches the card only on the far side of optos and contacts, 5 mm (0.2 in) from the rest."
3. LH 3.5 (line 192): "One contact never serves two different 0 V. That sets the count."
4. LH:661: if the bus isolation of one card fails, "two failures needed to join two 0 V".
5. TE:141: "Machines stay isolated from each other (FS 3.1). A shared 0 V would undo that."
6. D-327 (2) (DEC line 629), decided: USB isolators CSB1 to Pi and Pi to Mega "with the CSB1 and Mega supplies floating (DC 0 V not earthed)". SAF:50 to 55: the power ban ends only when, among other conditions, "each supply's 0 V is confirmed floating".
7. SAF:77 (checklist): "Track power and lift power circuits are independently isolatable."
8. D-242 (DEC line 690), decided: every Arduino gets its own supply; USB for data only. D-333 (DEC line 130), decided: on the layout "the whole board runs from its own 24 V supply (D-242)" for Rev H. Whether a converter from a shared main counts as "its own supply" under D-242 and D-333 is not stated; both rows answered a question about USB power from the Pi. Not known: owners. The track electrics paper reads these rows against a shared line: TE:232 lists "D-333, D-242, D-540 and FS 3.1 (separate supplies) against one shared 24 V line"; TE:10 recommends "one fused pair per machine, each from its own supply. Not one shared 24 V line."; TE:135: "Do not build one shared 24 V line for all." TE is a proposed paper; its reading of D-242 and D-333 is not an owner ruling.
9. Status of the 0 V rules. The per-machine and per-node 0 V separation (items 1 to 5) is proposed: LH and TE are proposed papers, and D-761 (DEC line 558) keeps the stop design a proposal. No row in DEC (searched to D-826) or in SAF decides it. The decided rows that touch 0 V and supplies are narrower: D-327 (2) (CSB1 and Mega supplies floating), SAF:50 to 55 (each supply's 0 V confirmed floating; it does not say whether supplies may be joined), D-242 and D-333 (own supply). Section 4 lists which of these each arrangement touches.

### 2.5 Hatch branches

- Hatch circuit: hatch 24 V, 1 A fuse, ES3 or ES4 (plus and minus poles), then the hatch safety relay supply, and the OPEN button, K-MAG and the holding magnet (LH 4.2, line 288). Holding magnet 24 V, 0.25 A or less (LH:104; G-037).
- K4a and K4b coils (20.8 mA each) on hatch 1's 24 V (G-196; ES:297).
- Motor: NEMA 17 stepper through Rev H J2, current at or under 1.2 A (assumed in PR #290) (G-032; A corrections). Motor feed fuse, wire and card: not designed (G-197; G-306): coordinator.
- Curtains and contact edge controllers: supply and wiring not designed (G-198, G-307): coordinator.
- With no 24 V, the spring opens the panel as written; a drive with no spring was proposed on 27 December (PR #290 revision 10): type B stays where it was, type A tends to fall shut; not decided: owners (P204).

### 2.6 The 12 V node supplies

- Not cut by any stop: "they report dead rails. A faulty turnout could still move" (ES:339, question 4; A P-43). TE:171: "Never put controllers, readers, signals or CAN nodes on the stopped 24 V. They must stay alive to report."
- Full size: four GST40A12 (huts, hatch nodes, node A, node B) loaded 0.56, 0.56, 1.2 and 2.7 A (E), the last at 80 % (LH:105, LH:733).
- D-825 (1) replaces them with bucks from the 24 V main. Buck place (at each hut or central): not set (P204).

### 2.7 Class 2 limit as stated in the repo

TE:139: "Canadian Class 2 wiring is limited to about 100 VA per supply [C1], about 4 A at 24 V." TEC:131: the commentary "limits a circuit of 20 to 30 V to 100 VA. At 24 V that is about 4.17 A". HC-T:607: "Class 2 ends at 100 VA, 4.17 A at 24 V." Source [C1] is a commentary on the 2024 Canadian Electrical Code, section 16; "the code itself was not read" (TE:243; TEC:131). **The code rule is not cited in the repo: coordinator to cite it with the electrician before the limit is used for a decision.**

---

## 3. What changes with one supply

### 3.1 What the master stop then cuts

| Cut place | Effect with one main | Source or reasoning |
|---|---|---|
| Main supply input (120 V side) | ES rejected the 120 V side as too slow: 0.1 to 2 s, "supplies hold about 2 J". With the huts on the same main, an input cut also darkens every hut, which ES question 4 keeps on. Not usable unless the huts have another source | ES:46; ES:339 |
| Main supply output, one cut for all machines | One pair of contacts would switch the sum of all machine branches. Known sum 8.8 A (E) for the four machines, hatches not known; the G7SA rating used by the design is 6 A at 30 V DC. A G7SA pair cannot take the sum; another force-guided contactor would be needed: not designed, price not known. The hut bucks must tap the main ahead of this cut | LH:716 to 723 (8.8 A = 2.0 + 3.0 + 1.6 + 2.2, arithmetic); LH:110; ES:303; TE:171 |
| Each branch, as now | One working contact of K-S1 and one of K-S2 per branch, as in ES:84-85. Per-contact current stays the branch current (3.0 A (E) at most among known loads). Six branches use all twelve working contacts of the four G7SA-3A1B; a seventh branch (for example a separate feed for the hatch curtains) needs more contacts | ES:84-85, 91, 303 |

Analysis: the per-branch cut is the only one of the three that keeps the stop design downstream of the supply unchanged.

### 3.2 Can a fault on one machine branch take down the others?

- Today: "One fault stops one machine, not all" (TE:140), because each machine has its own supply.
- With one main: a short on one branch draws from the main until that branch's fuse opens. If the main limits its current or shuts itself down first, every branch and every hut on the main loses power. TE:162: "A small supply may shut itself down before the fuse blows (J-13 found this for the 12 V supplies). That is safe but hides which branch failed."
- Analysis: the main must deliver enough current to open the largest branch fuse quickly while the other branches keep their voltage. Neither the main nor the branch fuses are chosen, so whether this holds is not known: coordinator (selection), bench test after the power ban (TE:162, "Test with a deliberate short once power is allowed").
- A sag of the main reaches every Rev H. A restarted board must come back stopped (ES 4.2, rule 9); "the elevator program reviewed on 2026-12-24 breaks rules 1, 7, 9 and 10" (ES:231). A main sag also reaches the huts if they are on it: a silent node makes its blocks read occupied and no train is sent (OV:42, section 1.2 item 3).
- Back-feed: TE:176 says a braking motor "can push power back into the line. On a shared line it reaches the other machines". On Rev H, D1 (SS54) sits in series between F1 and VIN (E line 102; F corrections, PR #160 board.py:83-88), and ES 4.3 states that with J2 open "the two diodes block every way out", so the energy stays on that board (ES:253, "Why 10a"). With J2 closed the drawings show the path toward J1: LH:247 draws "MOTOR 24 V - F1 3 A - D1 - J2.1 - SR-1 - K-P - K-RUN -(M)- diode 3 A - (22 ohm, bypassed after 0.1 s) - J2.2", so on a machine with the LH machine card D1 and a second 3 A diode sit in series between the driver supply and J1. Where J2 is a plain link (BDT-1 v3, "J2 MOTOR SW link in series with the driver motor supply", F line 172) only D1 is in that path. Not tested: diode leakage and the 38 V limit of the Rev H regulator (ES:94) are to be checked: coordinator. Loads without a series diode (a hatch board not yet designed, the curtains) are not known.

### 3.3 Is Class 2 power limiting lost?

- Yes for any single main above the limit. Limit as stated in the repo: about 100 VA at 20 to 30 V, about 4.17 A at 24 V (2.7 above; code rule not cited: coordinator). The known machine sum is 8.8 A (E) at 24 V, about 211 W, before the hatches and huts (LH:723; 8.8 x 24 = 211.2, arithmetic). A main for all machines is therefore not Class 2.
- P204 `page.html` (working tree, derived from TE section 3) states the same: "One main above 100 W is not Class 2; each branch depends on a fuse sized to its cable." Primary sources: the limit TE:139 and TEC:131; the load LH:716 to 723.
- Consequence (TE:139): the 24 V would no longer be in the low-energy class, and it "would run on timber or MDF shelves (D-523)". The branch fuse becomes the fire protection of each cable, sized below the current rating of the thinnest wire behind it (TE "Fusing", lines 160 to 162). Separation from 120 V (TE:124, rule 16-212 as cited there) applies in any case.
- Whether a branch fed through an electronic fuse or an isolated converter of 100 VA or less can count as Class 2: not in the sources; coordinator to cite.

### 3.4 The 0 V separation the stops and isolators rely on

- A non-isolated buck converter has its input and output 0 V joined (general property of the topology; no part is chosen, so the chosen part's data sheet must confirm). Fed from one main, every hut and node on a non-isolated buck shares the main's 0 V. This joins node A, node B, nodes 17 and 18 and the huts, which LH:451 names as separate. The oval design already joins two nodes on one GST40A12 (D-633), so the reason for separating the nodes from each other is not stated in the sources read: coordinator.
- If the machines also take the main directly, 0V-FRIDGE, 0V-TLIFT, 0V-UNL, 0V-WLIFT, hatch 1 and hatch 2 become one 0 V, against LH:451 and TE:141.
- Analysis, single faults that the separate 0 V now stops (reasoning from the wiring in LH; to be checked by a second reader):
  1. **Station stop bypass.** The J2 loop runs VIN, J2.1, SR contact 1, K-P, K-RUN, J2.2 (ES 3.3; E line 158). With separate floating supplies, a conductor from another machine's 24 V touching the motor side of J2 finds no return path. With one common 0 V, the same single touch feeds that machine's motor driver from the other branch and bypasses its station stop. Wires that cross between machines exist: W22 takes the fridge's 24 V through contacts on the track lift (LH:372); W11 takes the machine's 24 V into the node box (LH:345).
  2. **Rails at A or B fed after a station stop.** The clear lines run node 12 V, T1, SR-3, S-CLR1, K-H, K-R1 coil, node 0 V (LH:224). If node 0 V and machine 0 V are one, a single touch of machine 24 V onto a clear line behind SR-3 can pull K-R1 in and feed the rails at that spot. With separate 0 V it cannot. LH 3.4 keeps the node's 0 V 5 mm from the rest of the card for this kind of reason (LH:188; the reason is not stated there).
  3. **Hatch pole proof.** The two-pole hatch stop and its opto proof (LH §A6) assume the hatch minus is reached only through pole 2. With a minus common to other branches, any other path from the hatch loads' 0 V to the main 0 V bypasses pole 2. As read, opto 2 would then stay lit at a press and report the pole bridged (FAULT), so the fault is seen at the next press (LH:1005); until that press, ES3 or ES4 breaks one pole only. The hatch cannot be reset until it is cleared. Not checked by test.
  4. **Master stop bypass.** Only the plus is switched (ES:96). With a common 0 V, these stay live on the same 0 V after a master stop: the main ahead of K-S (ES:28), the hut and node 12 V on non-isolated bucks, never cut (ES:339), and the stop loop if it is fed from the main. One touch from any of these onto a conductor behind K-S2 (W17, W30, or on the machine card, where node wiring and the machine 24 V sit together: LH:188, LH:224, LH:345) feeds that machine with K-S1 and K-S2 open. With separate floating supplies the same touch has no return path (LH:451). On one fault the master stop then no longer removes power from that machine.
- LH:661 "two failures needed to join two 0 V" becomes zero failures between machines on a common 0 V.

### 3.5 USB isolator assumptions

- D-327 (2): isolators with floating supplies "so a rail fault cannot reach the Pi or the display" (DEC line 629). Four Adafruit 2107 bought (D-686, D-687; A H-25); isolation rating not on the shop page (H N6).
- D-695 (DEC line 492): Rev H boards used behind a separate rated USB isolator; J5 (ISO7742DWR) counts as functional isolation only.
- ES 4.1 (line 210): on Rev H "USB-C is for loading the program only, with the 24 V off: its ground is the board's 0 V, and with 24 V on the board pushes about 4.6 V back into the computer." Without an isolator "the supply no longer floats". TE:177: "Rule: no USB lead in while 24 V is on, except through an isolator."
- Analysis: with separate supplies, one bare USB lead earths one machine's 0 V. With one common 0 V, the same mistake earths the 0 V of every machine, and of every hut on a non-isolated buck, through the computer. The station bus uses an isolated RS-485 interface per card (LH:93); it still separates the machines from the Pi's adapter, but no longer separates the machines from each other.

### 3.6 Earthing and GFCI

- Earth the panel, metal shelf brackets, hangers and catch trays; "Do not earth the rails or the CSB1's 0 V" (TE:125). None of the named 0 V is joined to earth (LH:451).
- The main's output must float. Whether a chosen main's output is floating, and its leakage, are not known until a model is chosen: coordinator, then a meter check (SAF:50 to 55 asks for each supply's 0 V confirmed floating before power).
- GFCI: a GFCI trips at 4 to 6 mA; four GST40A12 may leak about 1.5 mA; 24 V supply leakage not known (LH:744). TE:182 to 183: separate 24 V supplies make leakage worse; "One shared 24 V supply would save 5" of the 18 supplies in the draft. A main lowers the supply count; its own leakage is not known.
- GFCI grouping: LH 7.4 puts the stop loop and the 12 V supplies on G1 and the six 24 V supplies on G3 (LH:738 to 740). With the huts, the machines and perhaps the stop loop on one main, a trip of the main's GFCI takes all of them at once. Grouping is open (A C-17; D-746 proposes two or three groups).

### 3.7 Inrush at RESET M

- ES:94: every RESET M closes a live 24 V onto 4 to 8 m of W17 while J2 is open; the swing can approach twice the supply, past the 38 V limit of the Rev H regulator; 100 uF 50 V and a clamp below 38 V at each terminal block damp it. ST1 and ST6 test this (ES section 7).
- With separate supplies each supply charges one branch. With one main and per-branch K-S, RESET M closes all branches onto the main at the same instant. The summed inrush and its effect on the main are not known: coordinator; ST1 and ST6 to be repeated on the chosen arrangement.

---

## 4. Arrangements

Arrangements A and B keep the proposed per-machine 0 V separation and the stop circuit. Still open for both: whether a converter from a shared main is a machine's "own supply" under D-242 and D-333 (owners; TE:232 reads them as against a shared 24 V line; 2.4 item 8), the node 0 V joined by non-isolated bucks (LH:451; 3.4), and Class 2 per branch (LH:106; 3.3). C and D also give up the proposed per-machine 0 V separation, and are listed because the host's note and the lift designer's own wiring point toward them. The proposed separation is not decided (2.4 item 9); each arrangement below lists the decided rows it touches. In all four, the hut and node bucks take the main, so the main's output is one of the supplies whose 0 V must be confirmed floating before power (D-327 (2); SAF:50 to 55).

### Arrangement A: main for huts and nodes only; machines keep one supply each

The D-825 call as recorded (12 V supplies replaced by bucks), with the machines and hatches as in ES and LH.

- **What it cuts:** as ES today: per machine supply, fuse, K-S1, K-S2 (ES:84-85). The main feeds only loads that no stop cuts (huts, nodes), tapped with no K-S (ES:339; TE:171).
- **What fails safe:** a machine fault stops one machine (TE:140). Main lost: huts dark, blocks read occupied, no train sent (OV:42); K-R at A and B drop with node 12 V, so the rails there are dead (LH:224). Machines stay powered and still under their own stops.
- **What it needs that is not designed:** hut buck model and place (P204); whether the huts' 0 V may be joined through non-isolated bucks or isolated converters are needed (3.4; LH:451): coordinator; main model and rating (load in section 5).
- **Does not meet:** the host's intent of D-826 (3) for the machines.
- **Decided rows touched:** D-327 (2) and SAF:50 to 55 (the main and each buck output confirmed floating). D-242 and D-333: not touched for the machines, which keep their own supplies; whether a node's buck from the main is that Arduino's "own supply" under D-242: not known: owners.
- **Parts and prices:** main: price not known. Bucks: price not known. Machine supplies as now: LRS-75-24 $15.89 CAD each (lift designer's list, not checked against the load); hatch candidate GST90A24-P1M $46.36 CAD each (G-051). Replaced: GST40A12-P1J, about $27 CAD each (finances.md F-11, currency UNVERIFIED).

### Arrangement B: one main, one isolated converter per machine and per hatch

The main replaces the six mains-powered 24 V supplies. Each branch gets its own isolated DC-DC converter (24 V in, 24 V out, output floating), so each machine and each hatch keeps its own 0 V. Downstream of each converter the ES and LH circuits stay as drawn.

- **What it cuts:** each converter output through its fuse, K-S1 and K-S2, one working contact each, as ES:84-85. The huts tap the main ahead of every converter and are not cut.
- **What fails safe:** a branch fault is limited by its converter; the main and the other branches stay up if the converter's input is fused and the converter limits its output (to be confirmed on the chosen part). Main lost: every machine stops in its passive state (ES:286; D-540; brakes not yet chosen or fitted, E line 48); hatch 1's 24 V goes, so K4a and K4b drop and all track is dead through SR-T (ES:52; LH:740); huts dark as in A. If the stop loop is also fed from the main, losing the main acts as a master stop (ES:283).
- **Class 2:** each branch could be power-limited if its converter is 100 VA or less (repo limit, 2.7) and is a marked Class 2 source; whether such a converter exists and counts: not in the sources; coordinator to cite.
- **What it needs that is not designed:** converter type per branch (24 V in, floating 24 V out, rating per branch from section 5); input fuse per converter; main rating with converter efficiency; whether the stop loop stays on its own supply or takes a converter from the main (ES:65; LH:451 keeps "stop loop" separate); inrush at RESET M (3.7); start-up order between the main, the converters and the huts (A N-22, F-35: no file gives one).
- **Decided rows touched:** D-242 and D-333 (whether a converter from the shared main is each machine's "own supply": not known: owners; section 6 row 2); D-327 (2) and SAF:50 to 55 (the main and each converter output confirmed floating).
- **Parts and prices:** main: price not known. Isolated converters: price not known. K-S relays, fuses and terminal blocks as ES: price not known for G7SA-3A1B.

### Arrangement C (gives up the proposed per-machine 0 V separation, LH:451, TE:141; not decided): one main, common 0 V, a fuse or electronic fuse per branch

The literal reading of "one 24 V main and buck converters" for the machines: one main, a fuse or electronic fuse per branch, the branch plus switched by K-S1 and K-S2 per branch, all branches on the main's 0 V.

- **What it cuts:** each branch plus, as now. The minus stays common.
- **What fails safe:** loss of the main as in B. A branch short depends on its fuse opening before the main sags (3.2).
- **Why it does not meet the proposed design:** it joins every machine 0 V (LH:451; TE:141); the single faults of 3.4 (station stop bypass, rails fed after a station stop, hatch minus pole bridged, master stop bypass) are no longer stopped by the separate 0 V; Class 2 is lost (3.3); one bare USB lead earths every machine (3.5).
- **Master stop (Analysis, to be checked by a second reader):** with the minus common and only the plus switched (ES:96), one touch from an always-on plus (main ahead of K-S, node 12 V, stop loop if fed from the main) onto a branch behind K-S2 feeds that machine after a master stop (3.4 item 4). On one fault the master stop then no longer removes power from that machine.
- **Decided rows touched:** D-242 and D-333 (one shared supply for all machines; TE:232 reads these rows as against a shared 24 V line; not known: owners); D-327 (2) and SAF:50 to 55 (the main confirmed floating).
- **What it would need:** an owner SAFETY decision that sets aside the proposed per-machine 0 V separation; then a redesign of every wire that crosses between machines or between a node and a machine (W11, W22, the clear lines, the K-P chains, LH 4.1 and 4.3) so that no single touch can feed a protected side; switching of both poles per branch at the master may help, needs six working contacts per group and is not designed; fuse or electronic fuse type per branch: not chosen.
- **Parts and prices:** main, electronic fuses, contactors: price not known.

### Arrangement D (gives up the proposed per-machine 0 V separation within each group, LH:451; not decided): one main, one isolated converter per stop group

Two isolated converters from the main, one for group a (fridge, track lift, hatch 1) and one for group b (unloader, wall lift, hatch 2), matching the K-S groups of ES:85. The BDT-1 v3 wiring already shares one LRS-75-24 between the unloader and the wall lift at a star point (F lines 133, 138, 169).

- **What it cuts:** as B, with the K-S contacts per branch behind each group converter. Stop wiring as in C within each group: station stops, the hatch minus pole and the master cut lose their single-fault protection between machines of one group (3.4). Hatch 1 must not share group a's converter (3.4 item 3).
- **What fails safe:** a fault in one machine can stop the other machines of its group; the other group stays up.
- **Why it does not meet the proposed design:** machines of one group share a 0 V (LH:451); the single faults of 3.4 apply within each group (W22 runs the fridge's 24 V through the track lift, both in group a: LH:372; ES:85). Class 2 (repo limit 100 VA, about 4.17 A at 24 V, 2.7): group a 5.0 A (E), 120 VA, for fridge and track lift alone, before hatch 1 (LH:723; arithmetic); group b 3.8 A (E), 91 VA, for unloader and wall lift, before hatch 2 (LH:723; arithmetic), over the limit with a motorized hatch on the same converter (stepper at or under 1.2 A assumed, G-032; motorized hatch load not known: hatch designer). The BDT-1 designer's own figure for the pair is "24 V DC supply, 3 A or more" (F line 169) on the LRS-75-24, 75 W.
- **Decided rows touched:** as C, per group (D-242, D-333; D-327 (2); SAF:50 to 55).
- **What it would need:** an owner SAFETY decision accepting a shared 0 V per group; the hatch on its own converter (the two-pole hatch stop needs its own minus, 3.4); the BDT-1 branch fuse at the star point (F line 379: not known: lift designer).
- **Parts and prices:** price not known.

### Summary

| | A | B | C | D |
|---|---|---|---|---|
| Meets the host intent (machines from the main) | no | yes | yes | yes |
| Proposed per-machine floating 0 V (LH:451; not decided) | yes | yes | no | no |
| ES stop circuit unchanged | yes | yes | wiring unchanged; station stops, hatch minus pole and master cut lose single-fault protection (3.4) | same as C within each group; hatch 1 must not share group a's converter |
| One fault can defeat another machine's stop (Analysis, 3.4) | no | no | yes | yes, within the group |
| One branch fault stops one machine | yes | yes, if the converter limits | depends on fuse and main | within the group |
| Class 2 per branch | as now (supplies not chosen) | possible, not confirmed | no | group a no (5.0 A (E) before hatch 1); group b 3.8 A (E), 91 VA, before hatch 2, over the limit with a motorized hatch; not known: hatch designer |
| Owner decision needed first | not known: owners (D-242 for the node bucks; node 0 V joined, LH:451) | yes, on D-242 and D-333 (section 6 row 2) | yes (SAFETY) | yes (SAFETY) |

---

## 5. Loads

### 5.1 Loads the sources give

| Load | Current | Status | Source |
|---|---|---|---|
| Fridge | 2.0 A (E): motor 1.0, board 0.3, brake 0.5, relays 0.2 | estimate | LH:723 (7.3); E line 169 |
| Track lift (loading lift at A) | 3.0 A (E): motor 1.0, board and lamps 0.8, FLOW panel 0.3, brake 0.5, relays 0.4 | estimate | LH:723; E line 167 |
| Unloader | 1.6 A (E): motor 1.0, board 0.2, relays and sensors 0.4 | estimate | LH:723 |
| Wall lift | 2.2 A (E): motor 1.0, board and lamps 0.4, brake 0.5, relays 0.3 | estimate | LH:723 |
| Four machines | 8.8 A (E) | sum of the above | LH:723; arithmetic |
| Each hatch, hand-pulled version | 0.6 A (E); 0.61 A for hatch 1 with K4a and K4b | superseded by D-795 (motorized from the start); motorized load not known: hatch designer | LH:420, LH:723, LH:726; A corrections lines 17 to 20 |
| Unloader and wall lift together (BDT-1 designer) | "24 V DC supply, 3 A or more" | designer's statement | F line 169 |
| Wall lift motor | run 0.5 A RMS, homing 0.3 A, hold 0.15 A with a can aboard | estimates | F line 111 (PR #282 wall_lift_v2/README.md:71) |
| Unloader and wall lift motors | NEMA 17 taken as 17HS19-2004S1, 2.0 A rated; label not read | not confirmed | F lines 62, 99 |
| Motor phases, driver setting | 1.2 A or less | design limit | E line 159 (LH 4.3 W21) |
| Elevator driver current | "still to be set" | not set | E line 44 (PR #189 README:5) |
| FLOW panel | 1.1 A at 5 V full white (E); 0.3 A at 24 V on W39 | estimate | E line 55; LH:366 |
| Elevator LED chain (202 LEDs) | code limit 1200 mA from the board's 5 V buck | firmware limit | P701 (main.py:85-89) |
| Brake, each (fridge, track lift, wall lift) | 24 V, 0.5 A or less; not chosen | requirement | E line 48; LH:80 |
| Holding magnet, each hatch | 0.25 A or less | requirement | LH:104; G-037 |
| K4a and K4b coils on hatch 1 | 42 mA | Omron data | ES:297; G-196 |
| Hatch motor | stepper at or under 1.2 A | assumed in PR #290 | G-032; A corrections |
| Stop loop | 0.34 A (E) of 1 A | estimate | ES:297 |
| Turnout hut | 1.34 A at 12 V (E) | estimate | LH:733 |
| Zone node | 0.56 A at 12 V (E) | estimate | LH:733 |
| Zone node with barrier arms | 0.75 A at 12 V; 1.7 A with both servos stalled (E; stall current unknown); fuse 2 A | estimate; newer than LH | ARMS:254 |
| Hatch node | about 0.6 A at 12 V (E) | estimate | LH:733 |
| Four 12 V supplies at full size | 0.56, 0.56, 1.2, 2.7 A (E) | estimate | LH:733 |
| Turnout nodes, oval, four-node worst case | about 58.7 W on two GST40A12 | estimate | D-633 (DEC line 430) |
| Rev H per board, upper bound | F1 3 A slow | fuse rating, not a load | E line 101 |

### 5.2 Loads the sources do not give

- Motorized hatch 24 V load (motor, magnet, board, sensors): not known: hatch designer (A corrections; D-795).
- Hatch curtains and contact edge controllers: not known: coordinator (G-198, G-307).
- Brake currents of the parts to be chosen: not known: lift designer (E line 48; D-754).
- Motor currents measured on any machine: none (F line 47: "no force, current, speed or time measured"; TE:158: "Motor currents are not recorded (P5-44)").
- Fan at the BDT-1: 24 V or 5 V, conflict (F line 355): not known: lift designer.
- Number of huts and nodes at full size, and so the 12 V total through the bucks: not known: coordinator (Phase 1 per D-733; LH:105 counts four supplies for Phase 1).
- Inrush and leakage of every 24 V supply: not known: lift designer, hatch designer (A N-18).
- Simultaneity of the machine loads (whether all motors may run at once): no source gives a rule: coordinator.
- Converter or buck efficiency: no part chosen: coordinator.

### 5.3 Method to size the main once the loads are known

1. For each 24 V branch, take the worst continuous current from the designer of that machine, plus brake, board, lamps, relays and sensors, as LH 7.3 does. Replace each (E) by a measured value once the power ban allows a bench measurement.
2. For each converter or buck on the main, input current = output power / (efficiency x lowest input voltage). TE:156: "A buck converter draws more current when the voltage falls."
3. Main continuous rating: the sum of the branch currents of 1 and 2, unless the coordinator records a simultaneity rule with its source; then a margin set by the coordinator (the design reports load percentages such as 68 %, 83 % and 80 % without a stated rule: A P-15; LH:733).
4. Check the main can open the largest branch fuse quickly without the other branches dropping (3.2), and that its behaviour in a short is read from its data sheet (TE:162).
5. Check the inrush of RESET M (3.7) against the main's start-up and the K-S contact rating (LH:110).
6. Check each branch cable for voltage drop against KITT's limits: fail above 8 %, warning not above 5 % (TE:144, D-578); W17 16 AWG over 8 m loses 1.4 to 2.6 % at the LH loads (LH:723 to 724).
7. Mains: main input power by its efficiency, added to the other loads on circuit N17, against 12 A allowed on a 15 A circuit (LH:734); N17 breaker not read (A N-17). The mains sums of LH:734 were made for six 24 V and four 12 V supplies and are to be recalculated (P202).
8. Do not size from the Rev H F1 rating: 3 A is a fuse, not a measured motor current (TE:158).

---

## 6. What must be decided, by whom, and in what order

| Order | Decision or input | By | Depends on |
|---|---|---|---|
| 1 | Adopt the proposed per-machine 0 V separation (LH:451, TE:141; not decided, 2.4 item 9), or set it aside. Settles whether only A and B remain, or C and D are open | owners (SAFETY); D-333 was given by matthew-wahl-FLOW, D-826 by the host | this study |
| 2 | Whether a converter from a shared main counts as a machine's "own supply" under D-242 and D-333 | owners | 1 |
| 3 | Cite the Class 2 rule from the code itself, and whether each 24 V branch must be Class 2; which ratings make an isolated converter or electronic fuse count | coordinator, with the electrician | none |
| 4 | Branch loads: hatch motor load and fuse; brake parts; measured motor currents; BDT-1 fan voltage; branch fuse at the BDT-1 star point | hatch designer; lift designer (riley316) | power ban for measured values |
| 5 | Hut and node count at full size; buck place (central or at each hut); whether the huts' 0 V may be joined | coordinator | 1 |
| 6 | Arrangement A, B (or C, D if 1 allows) | host, on the stop designer's advice (D-756: the host takes the stop design, Ron writes it) | 1 to 5 |
| 7 | Where the master cuts for the chosen arrangement; whether the stop loop stays on its own supply; the hatch second way through hatch 1's 24 V (ES:52) kept | stop designer (coordinator), host decides | 6 |
| 8 | Main model and rating, converter or buck models, branch fuses, GFCI grouping (A C-17) | coordinator proposes, host approves purchase | 3, 4, 6, 7 |
| 9 | Installation, earthing, separation from 120 V, Class 2 marking checks | electrician (D-720 wish: Red Seal) | 8 |
| 10 | Bench tests on the chosen parts: deliberate short per branch (TE:162), ST1 and ST6 inrush (ES section 7), floating check of the main and each converter output (SAF:50 to 55) | coordinator records; person at the hardware with the owner's yes | power ban lifted (D-215, D-451) |
| 11 | Update pages 202, 204, 301, 302, 701, 710, 801, 901 to the chosen arrangement (not done by this study) | coordinator | 6 to 8 |

Open items that no role has taken yet: the reason for keeping the nodes' 0 V apart from each other (3.4); a test of back-feed into a shared line with J2 closed, through the series diodes LH:247 draws (3.2); which G7SA rating, 6 A at 30 V DC or 1 A inductive at 24 V DC, governs a branch with a motor driver (2.2 item 9); the start-up order between supplies (A N-22).
