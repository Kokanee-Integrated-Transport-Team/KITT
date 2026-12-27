# Fact sheet A: track power and DCC

Written 2026-12-27 for the revised report (D-824). Read only: nothing was bought, built, wired, flashed or powered (power ban, D-215 as amended by D-451). Every row names its source. A row that only a lead file gives is marked "lead, not re-read". Where two sources disagree, both are in section 7.

**Status words.** BUILT-TESTED: a source says it was tested on the bench or the track. BOUGHT: ordered or in hand by a decision row. DESIGNED: written or drawn in a design file, not built (includes the test oval system definition, which calls itself a draft). PROPOSED: a file that calls itself a proposal, or an open idea; no decision adopts it. NOT KNOWN: no source gives it.

**Fact ids.** Every sourced fact has an id: H (hardware), P (power path), L (logic), S (sequence), F (failure), C (conflict). Section 8 items (N) are gaps, not facts.

---

## 1. Scope

### 1.1 Subsystems on this sheet

1. Command station and booster (two DCC-EX EX-CSB1 boards) and their 15 V supplies.
2. Power districts on the test oval (D-440) and on the full-size layout (drafts), the programming track.
3. Track buses, terminal strips, feeders, rail gaps, the RailSync pair and the DCC taps taken from the track for the nodes.
4. Reversing sections: the wye (Fort Langley) and the lounge triangle, polarity swap.
5. Mains distribution from the wall to every supply, GFCI.
6. 24 V distribution to the beer-handling machines (elevator or track lift, fridge, unloader, wall lift) and the two hatches, up to the machine's terminal block.
7. The stop that removes track power (TRACK POWER STOP, master stop) and what it cuts.
8. Re-energizing the test oval after the 2026-12-15 fault.

Not on this sheet: the inside of the turnout node, the hut, the lifts and hatches behind their terminal blocks, signals, RFID.

### 1.2 Sources read (key, branch or PR head, path)

`main` was at `e60094dd` when read; `coordination` at `f900aa4e`.

| Key | Where | What it is | Date or head |
|---|---|---|---|
| SAF | origin/main:docs/SAFETY.md | safety rules, power ban, cleaning rule | main e60094dd |
| HWR | origin/main:docs/hardware-reference.md | hardware reference | main |
| CSB | origin/main:hardware/parts/ex-csb1.toml | EX-CSB1 part file (cites DCC-EX guide, schematic, RevB files) | main |
| BD | origin/main:hardware/parts/nce-bd20.toml | NCE BD20 part file | main |
| SYS | origin/main:hardware/wiring/kitt-system.toml | system drawing data (placeholders) | main |
| TT | origin/main:hardware/wiring/test-track.toml | test track wiring at pin level, wires W001 to W017 | main |
| WR | origin/main:hardware/wiring/README.md | wiring conventions | main |
| INS | origin/main:docs/om/installation.md | test oval installation | main |
| COM | origin/main:docs/om/commissioning.md | test oval commissioning, first power-on checks | main |
| MNT | origin/main:docs/om/maintenance.md | cleaning, power-off | main |
| FSL | origin/main:docs/full-size-layout.md | full-size layout notes | main |
| CFG | origin/main:kitt/ex-csb1/myConfig.h | command station build settings | main |
| AUT | origin/main:kitt/ex-csb1/myAutomation.ino | EX-RAIL script on main | main |
| BOM | origin/main:hardware/bom/parts.csv | old 3-line BOM | main |
| LAP | origin/main:docs/lap-test.md | lap test, "Shorts" | main |
| OV | coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md | test oval system definition, revision 4, DRAFT "do not build, buy or quote from it" (line 1) | 2026-12-24 11:05 UTC |
| FS | coordination:review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md | full-size Phase 1, draft 2, DRAFT (line 1) | 2026-12-24, older than D-733 |
| ES | coordination:review/stakeholder-report-print/study/stop-design/emergency-stop-design.md | emergency stop design, second version, "proposed" (line 1) | 2026-12-25 |
| LH | coordination:review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md | lifts and hatches, Phase 1, "proposed" (line 1) | 2026-12-25 |
| TD | coordination:review/stakeholder-report-print/study/turning/turning-design.md | turning at full length, "proposed" (line 3) | 2026-12-25 |
| P105 | PR #105 head 31f1dd9, docs/track-lift.md | track lift design | open PR |
| P160 | PR #160 head a6d956c, hardware/beer_elevator/control_board/revH/README.md | Rev H board | open PR |
| P282 | PR #282 head 16cd15d, hardware/bdt1/README.md | BDT-1 unloader and wall lift | open PR, WIP |
| P290 | PR #290 head b3e1cd3, docs/wall-hatches.md | wall hatches | open PR |
| D-n | coordination:decisions.md | host and owner decisions; latest on a topic wins | to D-824 |
| HC | coordination:review/hardware-check-2026-12-25/track.md | hardware check, track area (lead) | 2026-12-25 |
| FC | coordination:review/full-size-connections-fable-2026-12-25.md | first connection check (lead) | 2026-12-25 |
| WYE | coordination:review/stakeholder-report-print/facts/wye.md | earlier wye fact sheet (lead) | 2026-12-24 |

PRs #122, #135, #143, #189, #193, #263, #267, #280, #289 were opened for this sheet; none states a track power or 24 V fact beyond those named here (PR #122 docs/full-layout-block-control.md:403-404 defers districts and boosters to the full-size design; PR #289 and #290 give heights only).

---

## 2. Hardware

### 2.1 Command station and booster

| Id | Part | Model or part number | Qty | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| H-01 | Command station | DCC-EX EX-CSB1, kit "csb1-cp" with a 15 V 5 A supply | 1 | Test oval control panel under the table centre (OV:79-80) | BOUGHT: ordered, delivery estimated 2027-01-04 to 2027-01-12 | D-687; OV:139 |
| H-02 | Booster | Same board and kit; "booster version" is a firmware setting only | 1 | Same panel | BOUGHT: ordered. Neither order line names the booster version | D-687; OV:139 |
| H-03 | Earlier command station | EX-CSB1 | 1 | none | Lost in the 2026-12-15 fault (burn damage) | D-206; CSB:18 |
| H-04 | Processor on each board | ESP32-WROOM-32E (U103) | 1 per board | on board | from the published design | CSB:19 |
| H-05 | Track drivers | TI DRV8874: U102 = track A, U101 = track B | 2 per board | on board | from the published design | CSB:19 |
| H-06 | Output rating | 5 A per output; DRV8874 overcurrent trip 6 A minimum, 10 A typical | per output | on board | published rating | CSB:21 |
| H-07 | Track A plug J101, track B plug J103 | pluggable 2-pin 3.5 mm screw terminal, Phoenix MC 1,5/ 2-G-3,5; takes 16 to 28 AWG, 18 to 22 AWG suggested | 2 per board | board edge | published design | CSB:32, 51-59 |
| H-08 | RailSync input J110 ("Booster in") | 2-pin 3.5 mm plug; Booster-C into a TLP2361 optocoupler through 1 kohm to ESP32 IO32; input 5 to 26 V | 1 per board | board edge | published design | CSB:61-64, 131-144 |
| H-09 | Supply input J201 | barrel jack 2.1 mm pin x 5.5 mm sleeve, reverse-polarity P-MOSFET Q201; 10 to 25 V (jack, silkscreen) or 12 to 25 V (product page) | 1 per board | board edge | published design | CSB:23, 46-49, 76-84 |
| H-10 | USB J114 | USB-C to on-board WCH CH340C; USB powers the logic, not the track outputs | 1 per board | board edge | published design | CSB:22, 66-69, 146-152 |
| H-11 | Kit plugs (pack E) | 2 green track plugs, 1 black RailSync plug per kit; contents UNVERIFIED (U-43) | 3 per kit | with each board | BOUGHT with the kit; contents NOT KNOWN | OV:139 |
| H-12 | Programming output trip | 250 mA when not reading or writing CVs | CS track B | firmware | published | CSB:20 |
| H-13 | Motor shield | "EX-Motorsheild8874, Motor shield, 1, for locomotives" | 1 | none recorded | NOT KNOWN whether in hand; myConfig.h says none is fitted | BOM:3; CFG:6-9 |
| H-14 | Third output board for the swapping sections | EX-CSB1 as a second booster, a reverser board, or an EX-MotorShield8874 on the command station | 0 now | not placed | PROPOSED, not chosen | FC:168-169; TD:279-296; WYE:17 |

### 2.2 Track supplies and mains parts

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| H-15 | Track supply 1 (command station) | 15 V 5 A, in the kit; maker, model, mark and earthing not recorded (U-2, U-3) | 1 | test oval: plugged into the tap on the stop's socket | BOUGHT | D-687; OV:140, 300 |
| H-16 | Track supply 2 (booster) | as H-15 | 1 | as H-15 | BOUGHT | D-687; OV:140, 301 |
| H-17 | Old command station supply | "12 V DC (BOM), amps ?" | 1 | none | NOT KNOWN (model and rating not recorded) | SYS:58-66; BOM:2 |
| H-18 | TRACK POWER STOP, test oval candidate | POWERTEC 71755 magnetic paddle switch, 120 V 9 A, corded plug and one socket, 14 AWG SJT cord, $35.99 USD; no Canadian mark seen (U-9) | 1 | second half of the wall duplex | PROPOSED (TO BUY, part not confirmed) | OV:141, 283, 288 |
| H-19 | Two-outlet tap on the stop's socket | listed grounding tap, no cord, 15 A, Canadian mark | 1 | behind H-18 | PROPOSED (TO BUY) | OV:142 |
| H-20 | Always-on bar | 8 outlets, 15 A, own breaker, Canadian mark | 1 | first half of the wall duplex | PROPOSED (TO BUY) | OV:143, 275 |
| H-21 | Plug-in GFCI for the tool outlet | listed plug-in GFCI adapter, 15 A | 1 | wall outlet that tools use | PROPOSED (option, Q13) | OV:144, 904 |
| H-22 | GFCI devices G1 to G4 (full size) | not chosen | 4 | ahead of the electronics, track, machine strips and tool outlet | PROPOSED | LH:736-742 |
| H-23 | One GFCI ahead of the layout power panel (full size) | not chosen | 1 | ahead of the panel | PROPOSED (older draft) | FS:394, 465 |
| H-24 | Layout power panel | metal, earthed, in the enclosure | 1 | enclosure | PROPOSED | FS:396, 424 |
| H-25 | USB isolators | Adafruit 2107 (ADuM4160 data, ADuM5000 power per OV:370), low and full speed, 5 V 100 mA isolated side | 4 (CS to Pi, Pi to Mega, BOS-1, spare or CAN adapter) | in the USB leads | BOUGHT (D-686 approved; D-687 ordered from adafruit.com, "4 isolators and 4 cables"). Arrival not recorded | D-686; D-687 |
| H-26 | USB-C lead with no 5 V conductor, labelled "CS ONLY, NO 5 V" and "BENCH, NO 5 V" | made from a lead (item 17 of OV) | 2 | isolator 1 to command station J114; bench | DESIGNED; not on any order | OV:424, 451, 924 |

### 2.3 Stop hardware (track power part)

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| H-27 | Latching TRACK POWER STOP | required before the first live run; wired so release cannot restore stored speeds | 1 | test oval | Decided (D-441); not fitted | D-441; SAF:85-86 |
| H-28 | Master e-stop for layout power, one at every station | hardwired, none through the Pi | 1 master loop + stations | full size | Decided (D-509); not built | D-509; SAF:83-84 |
| H-29 | Safety relay modules SR-M, SR-T | type not chosen | 2 (of 8 in the whole design) | cupboard | PROPOSED | ES:90, 347 |
| H-30 | Track supply relays K-T1, K-T2 | Omron G7SA-3A1B, 24 V coil, force-guided | 2 | at the 15 V supply outputs | PROPOSED | ES:79-82, 91 |
| H-31 | "15 V is there" relays K-V1, K-V2 | small two-pole relay, 12 V coil with 100 ohm 3 W flameproof resistor | 2 | across each 15 V supply ahead of K-T | PROPOSED, not chosen (question 9) | ES:79-81, 93 |
| H-32 | EST (track power stop button) | red latching mushroom, 2 NC | 1 | cupboard | PROPOSED | ES:20, 27 |
| H-33 | RESET T button | not chosen | 1 | cupboard | PROPOSED | ES:75, 314 |
| H-34 | Master buttons MS1, ES5, MS2, ES6 | 2 NC each | 4 | cupboard, wellness room, lounge side, order station | PROPOSED | ES:28-31 |
| H-35 | Stop loop supply | 24 V, 1 A, Class 2, floating, always on, 1 A fuse | 1 | cupboard | PROPOSED, not chosen | ES:65, 297 |
| H-36 | Mains contactor pair K-M | type never named | 2 | ahead of track and station supplies | PROPOSED in FS; dropped by ES | FS:408, 483; ES:366 |
| H-37 | Hatch rail relays K4a, K4b | Omron G7SA-3A3B 24 V (6 poles, coil 20.8 mA), socket P7SA-14F or -14P | 2 | cupboard | PROPOSED (LH earlier had 2A2B) | ES:92; LH:292-293 |
| H-38 | Placeholder e-stop in the system file | "what it cuts: ?" | 1 | between psu_csb1 and csb1 | placeholder | SYS:95-106, 422-437 |

### 2.4 Distribution parts, test oval

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| H-39 | Terminal strip TS-MAIN | screw barrier strip, 6-way, 10 A or more, two jumper combs (3-way, 2-way) | 1 | control panel | DESIGNED (TO BUY) | OV:145, 428-437 |
| H-40 | Terminal strips TS-A1, TS-A2, TS-PROG | 4-way, 10 A or more, two 2-way combs each | 3 | control panel | DESIGNED (TO BUY) | OV:146 |
| H-41 | Tap strips | 6-way barrier strip (5 positions used), one per DCC tap, at the bus end | 8 | bus ends at the node boxes | DESIGNED (TO BUY) | OV:147 |
| H-42 | Bus joints | 8 insulated splices + 4 spare, each for three 16 AWG; solder and heat-shrink for 20 AWG to 16 AWG | 1 lot | four tees | DESIGNED (TO BUY) | OV:148 |
| H-43 | Tap fuses | fast 5 x 20 mm glass, 250 V AC, 32 mA class, inline holder, red leg of each tap | 8 + 8 spare | bus end | DESIGNED, part TO SELECT (U-46) | OV:149, 350 |
| H-44 | RailSync resistor | 1.8 kohm, 0.5 W or more, flameproof metal film | 1 + 1 spare | TS-MAIN position 6 | DESIGNED (TO BUY) | OV:150, 348 |
| H-45 | Bus wire | 16 AWG stranded, red and black | 15 m of pair | under the table | DESIGNED (TO BUY) | OV:151, 441 |
| H-46 | Plug tails | 18 AWG stranded, 0.15 m from each green plug to its strip, if 16 AWG with a ferrule does not enter the plug | 1 m of pair | panel | DESIGNED (TO BUY) | OV:152, 439 |
| H-47 | Feeder wire | 20 AWG (D-566; cable rating to be read when bought) | not counted | block feeders | Wire in hand per HC (amount not recorded, lead); rating NOT KNOWN | OV:153; D-566 |
| H-48 | Frog wire; tap and RailSync pair | 18 AWG; 22 AWG twisted pair | not counted | turnouts; taps | DESIGNED (TO BUY) | OV:153 |
| H-49 | Block detector | NCE BD20 (524-205), current transformer, one rail's feeder through the hole; up to 4 turns on a 5 A output | 6 for the oval | one per block, on the red feeder | 3 in hand per OV:154; 4 in hand by invoices per D-737; 3 more bought per D-697 (see C-12) | OV:154; BD:10-13; D-697; D-737 |
| H-50 | Insulated rail joiners | code 100 | 16 + spares (8 locations x 2 rails) | block ends | NOT KNOWN whether in hand | OV:155; INS:52-54 |
| H-51 | Closure rail bonds | 24 AWG flexible | 8 | turnouts | DESIGNED (TO BUY) | OV:156; D-567 |
| H-52 | Resistor wheelsets | Yageo RC1206FR-073K3L, 3.3 kohm 1206, four per car | 200 chips | car axles | Purchase approved (D-386); host confirmed 3.3 kohm, four per car (D-822); order NOT KNOWN | D-386; D-822 |
| H-53 | Track-power lamp (hut 0) | three LEDs on Mega D33 green, D32 red, D31 yellow, each through 220 ohm | 3 | hut 0 | owner confirmed by eye 2026-12-11 before the fault; placeholders since | TT:17-18, 69-118 |

### 2.5 Distribution parts, full size (drafts)

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| H-54 | District bus | 14 AWG pair; 16 AWG tail under 0.3 m into the board plug | per district | along each district | DESIGNED (draft, older than D-733) | FS:452 |
| H-55 | Feeders | 20 AWG under 0.3 m, one pair per section and every 1.5 m | per section | rails | DESIGNED (draft) | FS:452; D-566 |
| H-56 | Bus and feeder sizes on main | bus 12 to 14 AWG; feeders 20 to 22 AWG every few feet | n/a | full layout | written guidance | INS:176 |
| H-57 | Loop feed through the hatch relays | W1 16 AWG tail 0.5 m; W2 14 AWG pair 10 m; W3 16 AWG 2 m to K-R1, K-R2 at A and B | 1 loop | cupboard to loop | PROPOSED | LH:334-336 |
| H-58 | Lift-spot rail relays K-R1, K-R2 | Omron G7SA family (12 V coil); fed by the node's 12 V through SR contacts | 2 at A, 2 at B | node boxes at A and B | PROPOSED | LH:221-226, 336 |
| H-59 | DCC tap 1 parts in the cupboard | two 510 ohm and a fuse (about 32 mA) per node | 6 | terminal ahead of K4a | PROPOSED | LH:337 |
| H-60 | Track lift rail relay | normally open relay on the lift controller between the CSB1 output and the lift rails | 1 | track lift | DESIGNED (open PR); D-257 allows it in series | P105:204-215; D-257 |
| H-61 | Track lift DCC sense | bridge rectifier and opto-isolator across the lift rails, another across the approach rails | 2 | track lift | DESIGNED (open PR) | P105:210-212 |

### 2.6 Reversing sections

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| H-62 | Wye (Fort Langley) | three turnouts, roughed in during Phase 1 per D-727 | 3 turnouts | office loop junction | PROPOSED track plan (D-703 host; not final until matthew-wahl-FLOW agrees, WYE:4) | D-703; D-727; D-728 |
| H-63 | Lounge triangle | three turnouts | 3 turnouts | lounge | Track plan as sketched by the host (D-734); "a section that can swap its polarity (not designed)" | D-734 |
| H-64 | Short swapping sections first drawn | wye curved leg about 1.7 m; triangle side about 1.45 m (estimates) | 2 | between cuts | Found too short for FREIGHT-01 (1.84 m with 6 cars) | D-770; FC:41 |
| H-65 | Reversing districts proposed in place of the short legs | Windermere district (wellness room, 11.4 m gap to gap) and Port district (BC Rail Port Line, 30.2 m) | 2 | wellness room; Port Line | PROPOSED | TD:25-26; D-773 |
| H-66 | Gaps for those districts | W-G1, W-G2, W-G3 (Phase 1 if the triangle is used), W-G4 (Phase 2), P-G1 to P-G4 (Phase 3); both rails, opposite, about 1 mm | 8 | positions in the gap table | PROPOSED | TD:62-84 |
| H-67 | Swap device | output of the command station or booster in MAIN_AUTO; a separate automatic reversing module is the reserve | 1 per reversing district | board 1 track B (Windermere), shield output C (Port) | PROPOSED; MAIN_AUTO on this processor "beta" in 5.4.6 notes, UNVERIFIED (T3) | TD:279-310 |
| H-68 | Turn-back legs TB and TS | TB 1.7 m (Phase 2), TS 1.5 m (Phase 3), two turnouts each | 2 legs | beside the wellness room; arrival | PROPOSED; TB only if the simulation shows its worth (D-793) | TD:28; D-793 |

### 2.7 24 V distribution to the beer-handling machines and hatches

| Id | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| H-69 | 24 V machine supply | one per machine, Class 2, floating; all loads "under a 4 A Class 2 supply" | 4 (fridge, track lift, unloader, wall lift) | cupboard | PROPOSED, not chosen | LH:495, 714-726; ES:84 |
| H-70 | 24 V hatch supply | one per hatch | 2 | cupboard | PROPOSED, not chosen | LH:495; ES:84-85 |
| H-71 | Machine fuse; hatch fuse | 4 A at each machine supply (W17); 1 A at each hatch supply (W30) | 4; 2 | at the supply, ahead of K-S1 | PROPOSED | LH:360, 420, 495 |
| H-72 | Machine supply relays K-S1a, K-S1b, K-S2a, K-S2b | Omron G7SA-3A1B 24 V | 4 | cupboard, at the 24 V outputs | PROPOSED | ES:84-85, 91 |
| H-73 | Damping at each machine terminal block | 100 uF 50 V aluminium and a clamp below 38 V | 1 set per machine | machine terminal block | PROPOSED, neither chosen (ST6) | ES:87, 94 |
| H-74 | Rev H control board 24 V input | J1 screw terminal, F1 3 A slow-blow SMD fuse (Littelfuse 0452003.MRL), D1 reverse-polarity diode, C1 470 uF 35 V | 1 per board | each elevator, fridge, wall lift board | DESIGNED (open PR); 10-board order proceeds (D-551); bench only (D-264) | P160:7, 11, 19, 67 |
| H-75 | Rev H motor supply switch J2 "MOTOR SW" | 2-pin JST-XH in series with the motor supply after F1 and D1; the 5 V buck is fed ahead of J2 | 1 per board | each board | DESIGNED | P160:20 |
| H-76 | Station bus (24 V and data per D-702) | "STATION bus, one 24 V supply per machine (D-540), fused, each through its station stop" | 1 | full size | PROPOSED (older draft) | FS:412-413 |
| H-77 | 24 V along the track | "one fused pair and its own supply per machine": to explore in the report; "24 V along the track by a Red Seal electrician" listed as a wish | n/a | along the track | PROPOSED (host: explore) | D-724; D-720 |

---

## 3. Power

### 3.1 Test oval: every path from the wall (OV, DESIGNED)

| Id | Load | Supply (model, V, rating) | Fuse or breaker | Wire size mm2 (AWG) | Connector | Switching device | What removes power on a stop | Source |
|---|---|---|---|---|---|---|---|---|
| P-01 | Whole oval | Wall duplex outlet, 15 A; first half to the always-on bar, second half to the TRACK POWER STOP | building breaker (size not read); bar has its own breaker | cords (not specified) | 15 A plugs | none | n/a | OV:273-286 |
| P-02 | Command station logic and outputs | Kit supply 1, 15 V 5 A | none in the line; supply's own limit (behaviour UNVERIFIED, U-3), board reverse-polarity FET, firmware trip | supply's own lead, uncut | its barrel plug into J201 (5 A, 24 V jack per OV) | TRACK POWER STOP on the mains side | Stop pressed: both 15 V supplies lose mains; the board dies (only because its USB lead has no 5 V) | OV:283-286, 294, 300, 420, 833 |
| P-03 | Booster | Kit supply 2, 15 V 5 A | as P-02 | uncut lead | barrel plug into booster J201 | TRACK POWER STOP | as P-02 | OV:301, 447, 833 |
| P-04 | District CS-MAIN (blocks B1, B2, all four turnouts) | command station track A | firmware trip 3000 mA (KITT build `MAX_CURRENT 3000`); DRV8874 hardware trip | J101 to TS-MAIN: 1.31 (16) pair, or 0.82 (18) tail 0.15 m; two arms of 1.31 (16), 2.45 m each (E); feeders 0.52 (20) about 0.3 m (E) | green plug; TS-MAIN positions 1, 4 | DRV8874 enable and sleep pins under firmware; EX-RAIL `POWEROFF` | Stop: supply cut; script stop sequence 960 ends with `POWEROFF`; trip handler runs `POWEROFF` first | OV:91-92, 307, 421, 428-441, 652, 662, 665; TT W001-W004 (lines 122-174) |
| P-05 | Programming track CS-PROG | command station track B | 250 mA idle trip | 0.52 (20) pair, about 1 m (E) | green plug to TS-PROG | firmware; never powered by power-on sequence 950 | supply cut | OV:97, 422, 664; TT W005-W006 (lines 176-200) |
| P-06 | District A1 (B3 north main, B4 north bypass) | booster track A | firmware trip 2000 mA (`MAX_CURRENT 2000`) | 1.31 (16) pair to TS-A1; A1 bus 1.7 m (E) | green plug | firmware `SET_POWER(A, ...)` in BOOST mode | supply cut; firmware switch-off 100 ms after RailSync loss; `SET_POWER` off in the overload handler | OV:93-94, 441, 448, 687-697 |
| P-07 | District A2 (B5 south main, B6 south bypass) | booster track B | 2000 mA | 1.31 (16) pair to TS-A2; A2 bus 1.7 m (E) | green plug, **left out until D-323 is closed** | as P-06 | as P-06 | OV:95-96, 441, 449; D-323 |
| P-08 | Booster RailSync input | taken from CS-MAIN at TS-MAIN | 1.8 kohm flameproof in one leg at the strip; limits a shorted pair to about 8 mA | 0.33 (22) twisted pair, under 0.5 m | TS-MAIN positions 5, 6; black plug at J110 | none | dies with CS-MAIN | OV:397, 437, 450, 845 |
| P-09 | DCC taps to nodes (8: tap 1 from CS-MAIN arms, tap 2 from A1 or A2 bus ends) | the district bus | 32 mA fast fuse (TO SELECT, U-46) in the red leg + 2 x 510 ohm at the bus end; 13.3 to 14.0 mA in service | 0.33 (22) twisted pair, under 0.5 m | tap strip; node DCC-A, DCC-B plugs | none | dies with its district | OV:349-350, 398-399, 105-108 |
| P-10 | Frog of each turnout | turnout's curve block feeders, taken on the track side of the BD20 | the district trip | 0.82 (18) | relay sockets on the node | K-RT (route), K-FE (frog enable) | district cut; frog dead with node keep-alive lost | INS:114-121; OV:153 |
| P-11 | Turnout nodes TC-01 and TC-04 | PSU-A, MEAN WELL GST40A12 per D-633, 12 V 3.34 A | 2 A fast fuse per node at the supply end | 0.82 (18) pair, up to 3 m | barrel socket adapter to 2-way fuse block; 2-pin 5.08 mm plug at the node | none | not cut by the track stop | OV:279, 302; D-633 |
| P-12 | Turnout nodes TC-02 and TC-03 | PSU-B, as P-11 | as P-11 | as P-11 | as P-11 | none | not cut by the track stop | OV:280, 303 |
| P-13 | Pi 5 | Pi 27 W supply, 5.1 V 5.0 A | Pi's own limits | fixed USB-C lead 1.2 m | USB-C | none | not cut | OV:276, 304 |
| P-14 | Hut 0 Mega (track-power lamps) | 9 V 1 A regulated | Mega regulator | supply lead | 5.5 x 2.1 mm into the barrel jack | none | not cut | OV:278, 305, 342 |

Budgets from OV:300-301: supply 1 takes 3.00 + 0.25 + 0.15 = 3.40 A, 68 %; supply 2: 2.00 + 2.00 + 0.15 = 4.15 A, 83 % (P-15). As shipped the firmware trips at 5000 mA per output, so the booster could ask 10.15 A and the command station 5.40 A of a 5 A supply; until the KITT builds are flashed no feeder is plugged in (OV:307) (P-16). Mains load 264.5 W, 2.2 A, before display and bench PC; load on the stop 150 W, 1.25 A against 9 A (OV:292) (P-17). Short-circuit loop for CS-MAIN at 3000 mA must be 2.50 ohm or less; rail resistance UNVERIFIED (U-8) (OV:353) (P-18). Driver heat at 3 A continuous is a rise of about 79 degC at 35 degC/W: 3000 mA is a trip level, not a running level; expected running load one or two locos under 1.5 A, loco currents UNVERIFIED (OV:309) (P-19).

The stop cuts track power only; Pi, hut 0 and nodes stay up (OV:294) (P-20). Rules for 0 V domains: T1 (command station, supply 1, CS-MAIN, CS-PROG, isolator 1 device side) and T2 (booster, supply 2, A1, A2) must float and are joined only through wheels bridging a gap; no wire between the two boards' 0 V or supplies; no USB lead on the booster in service (OV:358-380) (P-21).

### 3.2 On main today (system drawing)

| Id | Fact | Source |
|---|---|---|
| P-22 | psu_csb1 "12 V DC (BOM), amps ?", placeholder | SYS:58-66 |
| P-23 | psu_csb1 to estop to csb1: "12 V DC: route ?", placeholder links | SYS:422-437 |
| P-24 | csb1 track B to track_prog, trip_a 0.25; track A to track_main, trip_a 5.0 ("about 5000 mA on the CSB1") | SYS:461, 472 |
| P-25 | myConfig.h: `MAX_CURRENT` commented out ("// #define MAX_CURRENT 2000"), so the build on main sets no trip below the firmware default | CFG:27-28 |
| P-26 | myAutomation.ino AUTOSTART runs `POWEROFF`; "AUTOSTART must never turn power on" | AUT:200-207 |
| P-27 | Wiring colour convention: red/black for track power, yellow/black for accessories | WR:222 |
| P-28 | Rail colours: red = inner rail, black = outer rail, every block; a swapped pair shorts at each gap | INS:66-68 |
| P-29 | Test oval wires W001/W002: 16 AWG, 1.15 m (E), 1.5 A planned; W003/W004 BD20 feeder 20 AWG, 0.3 m; W005/W006 20 AWG, 1 m, 0.25 A; all "planned", not installed | TT:122-200 |

### 3.3 Full-size Phase 1 track power (drafts and proposals)

| Id | Load | Supply | Fuse or breaker | Wire mm2 (AWG) | Connector | Switching device | What removes power on a stop | Status | Source |
|---|---|---|---|---|---|---|---|---|---|
| P-30 | Whole layout | Wall receptacle on circuit N17; breaker not read; "panel has room for a second circuit" | building breaker, not read | cords not specified (HC G-24, lead) | receptacle | one GFCI of KITT's, in line (FS) or four groups G1 to G4 (LH) | GFCI trip | PROPOSED | FS:392-394; LH:736-742 |
| P-31 | Command station: districts | 15 V 5 A supply 1 | none in the 15 V line (ES 3.2: a 5 A fuse would run at 83 % and open no sooner; one goes in only if the supply can hold more than 5 A) | W82 1.3 (16), 1 m | screw terminal; 2.1 mm barrel, 5 A | K-T1 and K-T2 contacts in series (plus only); K-V1 holds SR-T only while 15 V is present | SR-T drops on EST, master, hatch stop or hatch not proven open (K4a.3, K4b.3), or 15 V lost (K-V); then K-T opens | PROPOSED (ES) | ES:73-82, 95-96, 311 |
| P-32 | Booster | 15 V 5 A supply 2 | as P-31 | W83 1.3 (16), 1 m | as P-31 | K-T1, K-T2 | as P-31 | PROPOSED (ES) | ES:81-82, 311 |
| P-33 | Older version of P-31 and P-32 | same supplies | mains contactors K-M, then TRACK POWER STOP on the mains side | not given | not given | K-M (type not named) | master loop drops K-M | PROPOSED (FS, older) | FS:408-411, 483, 489 |
| P-34 | District ST (stations) | command station A | 3.0 A trip | 14 AWG bus, 8 m (E) | 16 AWG tail | firmware | as P-31 | DESIGNED (FS, older than D-733) | FS:436-438 |
| P-35 | District LP (loop) | booster A | 2.0 A | 14 AWG, 20 m (E) | as above | firmware | as P-31 | DESIGNED (FS) | FS:439 |
| P-36 | District WL (wellness) | booster B | 2.0 A | 14 AWG, 20 m (E) | as above | firmware | as P-31 | DESIGNED (FS) | FS:440 |
| P-37 | Programming track | command station B | 0.25 A | 1 m (E) | in the enclosure | firmware | as P-31 | DESIGNED (FS) | FS:441 |
| P-38 | Loop through the hatches and lift spots | "command station or booster output" | district trip 2.0 or 3.0 A (not decided, D-822) | W1 16 AWG 0.5 m; W2 14 AWG pair 10 m; W3 16 AWG 2 m; feeders 20 AWG under 0.3 m | board plug; screw terminals | K4a, K4b (hatch), then K-R1, K-R2 (each lift spot); order on the rails: board, K4a, K4b, loop bus, K-R1, K-R2, tap 2, BD20, dead section | hatch stop or hatch not open drops K4 (0.03 s) and SR-T; station stop drops K-R at that spot (0.03 s) | PROPOSED (LH) | LH:221, 334-336; ES:123-126 |
| P-39 | Reversing districts (Windermere, Port) | board 1 track B in MAIN_AUTO; shield output C in MAIN_AUTO (Phase 3) | 3.0 A trip | 14 AWG bus | not given | firmware swaps polarity at the first check after an overload | as P-31: the emergency stop cuts the supplies ahead of all outputs | PROPOSED (TD) | TD:289-296, 342-352, 447 |

Voltage drop rule, 1 V at the trip current, Drop = 2 x run x ohm/m x amps; 14 AWG 0.0083, 16 AWG 0.0132 ohm/m; 20 m of 14 AWG at 3 A gives 1.00 V (FS:452-461) (P-40). Eight relay contacts in the path to A and B: at Omron's 0.1 ohm limit they lose 2.4 V at 3 A and 1.6 V at 2 A, breaking the 1 V rule; LH advises a 2.0 A trip and measuring every contact (B1) (LH:697-710) (P-41). At Omron's limit the two K-T contacts lose 0.83 V of the booster's 15 V (LH:712; ES:303) (P-42). Nodes' 12 V supplies stay on after every stop so the nodes can report dead districts (FS:426) (P-43).

### 3.4 24 V distribution to the machines and hatches (PROPOSED: ES and LH)

| Id | Load | Supply | Fuse | Wire mm2 (AWG) | Connector | Switching device | What removes power on a stop | Source |
|---|---|---|---|---|---|---|---|---|
| P-44 | Fridge dispenser | own 24 V supply (group a) | 4 A at the supply | W84 1.3 (16) 0.5 m; W17 1.3 (16) pair 4 to 8 m | T (screw terminal with ferrule) | K-S1a then K-S2a; then at the machine its station safety relay contacts into Rev H J2 | master (SR-M) drops K-S; station stop drops J2 feed | ES:84-85, 312; LH:247, 360 |
| P-45 | Track lift | own 24 V supply (group a) | 4 A | as P-44 | T | K-S1a, K-S2a | as P-44 | ES:84-85; LH:360 |
| P-46 | Unloader | own 24 V supply (group b) | 4 A | as P-44 | T | K-S1b, K-S2b | as P-44; plates spring open | ES:84-85; LH:360 |
| P-47 | Wall lift | own 24 V supply (group b) | 4 A | as P-44 | T | K-S1b, K-S2b | as P-44; brake grips | ES:84-85; LH:360 |
| P-48 | Hatch 1 | own 24 V supply (group a) | 1 A | W30 two 2-core 0.82 (18), 12 m there and back | T | K-S1a, K-S2a, then ES3 (one pole in plus, one in minus) | master or ES3: magnet off, panel springs open; also feeds K4a, K4b coils (42 mA) | LH:288, 420, 726; ES:85 |
| P-49 | Hatch 2 | own 24 V supply (group b) | 1 A | as P-48 | T | K-S1b, K-S2b, then ES4 | as P-48 | LH:288, 420; ES:85 |
| P-50 | Stop loop | 24 V 1 A Class 2, floating, always on | 1 A | W81 0.82 (18) 0.5 m | T | none | loop supply lost acts as a master stop | ES:65, 283, 297, 310 |
| P-51 | Rev H board itself | the machine's 24 V into J1 | F1 3 A slow-blow on the board | not given | J1 screw terminal | J2 motor switch between the 24 V rail and the driver's motor supply; the 5 V buck is ahead of J2 so logic stays up with J2 open | J2 opened by SR contact 1 (station stop) | P160:19-20, 30; LH:247 |

Worst 24 V loads (E): fridge 2.0 A, track lift 3.0 A, unloader 1.6 A, wall lift 2.2 A, each hatch 0.6 A; loss in 8 m of 16 AWG 1.4 to 2.6 % (LH:716-724) (P-52). Stop circuit 0.34 A of 1 A (LH:728; ES:297) (P-53). Mains: about 460 W out, 540 W in, 4.5 A by sums; about 940 W, 7.8 A by supply plates; under 12 A allowed on a 15 A circuit; N17 shared, breaker unread (LH:734) (P-54). Older figure: about 1,135 W, 9.5 A (FS:430) (P-55). GFCI groups: G1 electronics (Pi, hut 0, stop loop, 4 x 12 V, alarm charger), G2 track (2 x 15 V), G3 machines (6 x 24 V), G4 tools; fridge on its own circuit and GFCI, not cut by any KITT stop (LH:736-742) (P-56). Every RESET M closes live 24 V onto 4 to 8 m of W17 with J2 open; the 100 uF and clamp damp a swing toward twice the supply past the board's 38 V regulator limit (ES:94) (P-57).

---

## 4. Logic connections

### 4.1 Test oval (OV, DESIGNED)

| Id | From (device, pin) | To (device, pin) | Medium (wire, bus, protocol, address) | States | Wire break or controller stop | Source |
|---|---|---|---|---|---|---|
| L-01 | Pi USB socket 1, through isolator no. 1 (Micro-B in, USB-A out) | Command station J114 USB-C (CH340C) | ordered 1 m lead, then the 0.5 m VBUS-open lead; USB full speed, 115200 8N1; DCC-EX text commands; `/dev/kitt/csb1` keyed on the socket path | n/a | Pi-alive expiry: e-stop within 0.5 to 1.0 s, all off, STOPPED (S3, F9) | OV:390, 835, 850 |
| L-02 | TS-MAIN (CS-MAIN bus) through 1.8 kohm | Booster J110 (black plug) | 22 AWG twisted pair under 0.5 m; DCC waveform about 5 mA; "present" = valid packet in the last 100 ms | packets = booster outputs may be on | firmware switches both BOOST outputs off 100 ms after the last packet (F4); intermittent pair F42 | OV:397, 689, 845, 885 |
| L-03 | Board output plugs | Rails, through strip, bus, feeders | 15 V bipolar DCC (track voltage = supply voltage is UNVERIFIED) | NMRA DCC to locos 6313, 3176, 645, 688 | dead rails stop locos | OV:396; CSB:20 |
| L-04 | CS-MAIN arm via tap fuse and 2 x 510 ohm | Node DCC-A plug, 6N137, Mega D3 | 22 AWG twisted pair under 0.5 m; 1 kohm pull-up | accessory packets: turnouts 101 to 104, signals 11 to 43 | tap A open at one node: that node reports CS-MAIN dead; after 500 ms the Pi clears 241; guard runs 963: all off (F22) | OV:398, 865 |
| L-05 | A1 or A2 bus end via fuse and 2 x 510 ohm | Node DCC-B plug, second 6N137, Mega A12 | as L-04 | valid-packet proof and "steady voltage" report only; no command taken | tap B open: F head stays at Stop; Pi clears 242 or 243 (F23) | OV:399, 866 |
| L-06 | BD20 terminal 2 LOGIC (open collector) | Node D32 or D33, 10 kohm pull-up, 0.47 uF | 4-core 24 AWG up to 1.1 m (0 V, LOGIC, V+ fused 0.5 A, loop-back) | LOW = occupied | without the loop-back an open lead reads CLEAR; with it the node reports the detector unproven (F21) | OV:402, 864; BD:42-50 |
| L-07 | Node D11 or D12 through 330 ohm | Four turns of 30 AWG through the BD20 hole, back to terminal 1 | loop-back self-test (D-378) | pulse seen = detector proven | test fails: occupied | OV:402; D-378 |
| L-08 | Pi | Hut 0 Mega USB-B through isolator no. 3 | USB 115200, `kitt_mega` lines | lamp green = track power proven on; red flashing = anything else; never "off" or "safe" | supply or USB lost: lamp flashes or dark (F30) | OV:34, 392, 812, 873 |
| L-09 | Booster J114 | nothing in service | bench PC only, through an isolator and the "BENCH, NO 5 V" lead | n/a | n/a | OV:451 |
| L-10 | Command station J110 | nothing (left empty) | n/a | n/a | n/a | OV:423 |

### 4.2 EX-RAIL latches and handlers (OV, DESIGNED)

| Id | Item | Meaning | Source |
|---|---|---|---|
| L-11 | Latch 200 | Pi alive, set by the broker; guard loop clears it each 500 ms cycle; if not set and 205 is set, sequence 964 (stop) | OV:663 |
| L-12 | Latch 201 | power proven (set by 950 only after every district latch of the stage) | OV:664 |
| L-13 | Latch 202 | STOPPED | OV:661, 665 |
| L-14 | Latch 203 | trip on the command station | OV:662 |
| L-15 | Latch 205 | power commanded | OV:664-665 |
| L-16 | Latches 241, 242, 243 | CS-MAIN, A1, A2 proven live (set by the Pi from node reports) | OV:664, 801 |
| L-17 | Latches 208, 209 (booster) | 208 ready (2 s after start); 209 trip, bars the on handler until a booster restart | OV:687, 693-697 |
| L-18 | Sequences 960, 963 to 967 | 960 stop text; 963 district lost; 964 Pi-alive expired; 965 power-on timeout; 966 operator stop; 967 guard stop | OV:665-666 |
| L-19 | Handlers 961, 962 | `ONOVERLOAD(A)` and `(B)` on the command station: `POWEROFF` first | OV:662 |
| L-20 | Booster mode | `SETUP("<= A BOOST>")`, `SETUP("<= B BOOST>")`; `config.h`: `ENABLE_WIFI false`, `BOOSTER_INPUT 32`, `MAX_CURRENT 2000`; no `ONRAILSYNCOFF` handler on purpose | OV:687, 695 |
| L-21 | `POWEROFF` acts on MAIN and PROG tracks only, not on a BOOST track; booster uses `SET_POWER` | OV:638, 655, 689 |
| L-22 | Clear stop 968 and power on 950 are two separate person's commands; after both every loco is still at stop | OV:44, 664, 670 |

### 4.3 Full size and stop circuit (PROPOSED)

| Id | From | To | Medium (wire, bus, protocol, address) | States | Break or controller stop | Source |
|---|---|---|---|---|---|---|
| L-23 | Master buttons MS1, ES5, MS2, ES6 (one NC block per channel) | SR-M channels 1 and 2 (S11-S12, S21-S22) | W80, 4 x 0.33 mm2 (22 AWG), 35 m | closed = run | broken wire = stop | ES:67-68, 309; ES:12 |
| L-24 | SR-M contacts 3, 4; K4a.3, K4b.3; K-V1, K-V2; EST.1, EST.2 | SR-T channels 1, 2 | W85, W89a, W89b, 22 AWG | closed = track may be fed | any open: K-T1, K-T2 drop; RESET T needed | ES:73-74, 313-317 |
| L-25 | RESET T | SR-T reset through the rest contacts of K-T1, K-T2 | W86b 2 x 0.33 (22) | press and release | welded K-T: reset refused | ES:75, 314 |
| L-26 | Opto across K-S1 coils; opto across K-T1 coil | Hut 0, two inputs, then USB isolator to the Pi | W87 3 x 0.20 mm2 (24 AWG), 1 m | lit = run; dark or cut wire = stop | no message can reset | ES:140-142, 315 |
| L-27 | Station stop | opto on SR contact 2 to J6 of Rev H, then J5, station bus | wire | dark = stop | stop shown | ES:138 |
| L-28 | Status contact on the master stop and on the track power stop | KITT LINK (Run Mode, e-stop states) | contact, then hut 0 or Rev H J6 over J5 | indication only | never a stop path through the Pi | D-574 PQ-501 (a); D-762 |
| L-29 | Track lift DCC sense | lift controller | opto | DCC present while the relay is open = welded relay fault, no move | power off never assumed from the relay command | P105:127-129, 210-212 |
| L-30 | Lift-spot tap 2 (behind K-R2), two 510 ohm at the rail end | zone node DCC-B plug (C3) | W5, 22 AWG pair, 0.5 m, 14 mA | DCC seen = lift section live | dark for 250 ms: node opens K-H and keeps it open until RELEASE | LH:266, 338 |
| L-31 | MAIN_AUTO set by script | `SET_TRACK(B,MAIN_AUTO)` in the start block; changing a mode switches that output off; modes and trip limits read back before any power-on | `<=>` shows the mode, not which way round the output stands | mode not as expected: power stays off | TD:305-312 |

### 4.4 Inside the EX-CSB1 (reported by HC from DCC-EX files; lead, not re-read)

| Id | From | To | Note | Source |
|---|---|---|---|---|
| L-32 | ESP32 IO25, IO14, IO0, IO34, IO19 | track A DRV8874 nSLEEP, EN/IN1, PH/IN2, IPROPI, nFAULT | IO0 is also a boot strap pin | HC rows B-01 to B-05 (lead) |
| L-33 | ESP32 IO27, IO2, IO15, IO35, IO23 | track B DRV8874 same pins | firmware MotorDrivers.h | HC rows B-06 to B-10 (lead) |
| L-34 | TLP2361 output | ESP32 IO32 (BOOSTER_INPUT) | RailSync | HC row B-23 (lead); CSB:136 |
| L-35 | USB VBUS | board 3.3 V regulator through D204 | why the no-5 V lead is needed | HC Fable correction T1-65 (lead); OV:451 |

---

## 5. Sequence

### 5.1 Test oval start-up, every session (OV 8.1, DESIGNED)

| Step | What moves or changes | What is checked | By which device | Id | Source |
|---|---|---|---|---|---|
| 1 | Feeders plugged as the stage allows (A2 out until D-323) | stop's plug in the wall, ON not pressed | person | S-01 | OV:796 |
| 2 | Always-on bar on: Pi, nodes, hut 0 boot | nothing moves, lamps dark, frogs dead | person; nodes | S-02 | OV:797 |
| 3 | ON at the TRACK POWER STOP | both boards boot STOPPED, outputs off | stop; boards | S-03 | OV:798 |
| 4 | Broker started; resets the command station by the pulse of 7.6 rule 8 | start line | person; Pi | S-04 | OV:799 |
| 5 | Broker loop (latch 200, challenge 204), speed 0 to the session cab | identity, stage, CAN listen-only | Pi | S-05 | OV:800 |
| 6 | "Clear stop" (968), then "power on" (950): CS-MAIN on; booster's on handler powers A1, A2 | each node proves CS-MAIN and its far district within 250 ms; Pi sets 241, 242; 950 sets 201; lamp green; under 1 s | person; CS; booster; nodes; Pi | S-06 | OV:801 |
| 7 | Nodes report point positions | lined, block-clear, throw-allowed latches | nodes; Pi | S-07 | OV:802 |
| 8 | First move: commissioning crawl across one boundary | position and facing proof | person; Pi | S-08 | OV:803 |

### 5.2 Power on, sequence 950 (OV:664)

| Step | Action | Check | Id |
|---|---|---|---|
| 1 | refuse if 203, 202 or 205 set | latches | S-09 |
| 2 | `LATCH(205)`; `SET_POWER(A, ON)` (track A only; programming output never) | n/a | S-10 |
| 3 | for each district latch of the stage, `ATTIMEOUT(latch, 3000)`; timeout: `START(965)` (stop) | 241, 242, 243 | S-11 |
| 4 | `LATCH(201)`; print event 10 | 202 not set | S-12 |

### 5.3 Booster (OV:693-701)

| Step | Event | Action | Id |
|---|---|---|---|
| 1 | AUTOSTART | `SET_POWER(A, OFF)`, `SET_POWER(B, OFF)`, `DELAY(2000)`, `LATCH(208)` | S-13 |
| 2 | ONRAILSYNCON | if 208 set and 209 not set: `SET_POWER(A, ON)`, `SET_POWER(B, ON)` | S-14 |
| 3 | RailSync lost | firmware switches both BOOST tracks off 100 ms after the last packet | S-15 |
| 4 | ONOVERLOAD(A) or (B) | both outputs off, `LATCH(209)`; restore at the booster reset button or the stop (D-589 PQ-104 (b)) | S-16 |

### 5.4 Stop and clear stop (OV:665, 670)

| Step | Action | Id |
|---|---|---|
| 1 | Stop 960: `LATCH(202)`, `UNLATCH(205)`, `UNLATCH(201)`, `ESTOPALL`, `ESTOP_PAUSE`, `DELAY(100)`, `POWEROFF` | S-17 |
| 2 | On a trip the order is reversed: `POWEROFF` first (handler 961/962) | S-18 |
| 3 | Clear stop 968: refuse if move lock taken, 203 or 205 set; then `ESTOPALL`, `ESTOP_RESUME`, `UNLATCH(202)` | S-19 |
| 4 | Then a person's "power on" (950) | S-20 |

### 5.5 Shutdown and cleaning (OV 8.3; SAF)

| Step | Action | Check | Id | Source |
|---|---|---|---|---|
| 1 | Stop every loco; power-off command at the Pi | "track off reported" only with every node fresh, every tap "no DCC seen", none "steady"; it means no packets, not no voltage | S-21 | OV:816 |
| 2 | Press the TRACK POWER STOP: both displays dark; hands on the track only after this | after any alarm, meter DC and AC rail to rail, both under 1 V | S-22 | OV:817 |
| 3 | Shut down the Pi, then the always-on bar | n/a | S-23 | OV:818 |
| 4 | Before cleaning or any mains tool: pull the stop's plug and the five plugs (two green on each board, booster's black RailSync plug); until U-46 closes, each node's three track-side plugs too | by eye | S-24 | OV:453, 819 |
| 4 (main text) | Unplug the track feeders at every EX-CSB1 that feeds the track: all four outputs, both units; for vacuuming unplug everything | a labelling step is needed and not decided | S-25 | SAF:89-96; MNT:25-33; D-208; D-436 |

### 5.6 Return after a master stop (ES 3.6, PROPOSED)

| Step | Action | Id |
|---|---|---|
| 1 | Remove the cause, release every button; all throttles to 0 | S-26 |
| 2 | RESET M: machines powered, still | S-27 |
| 3 | RESET 1 and 2 at the hatches: both proven open; track stays off | S-28 |
| 4 | RESET T: command station starts STOPPED, outputs off; refused while a hatch is not open | S-29 |
| 5 | RESET A and B; confirm trains and cans; "clear stop"; speed 0 to every loco; "power on" | S-30 |

Source: ES:146-154. After EST alone: steps 1, 4, 5 (ES:154).

### 5.7 Re-energizing the test oval

| Step | Gate or work | Checked by | Id | Source |
|---|---|---|---|---|
| G1 | USB isolators bought and fitted in line on every EX-CSB1 to Pi link and the Pi to Mega link; no bare USB link; each supply's 0 V confirmed floating | Ron's record | S-31 | SAF:50-57; D-451 |
| G2 | H6 check of each thing connected during the fault and powered again, passed and recorded | Ron's record | S-32 | SAF:55-56; D-215 |
| G3 | `main` passed the D-660 audit | Ron's record | S-33 | SAF:57; D-660 |
| G4 | Ron records in decisions.md that G1 to G3 are met; each power-on still needs the yes of the owner or the person at the hardware | Ron; person | S-34 | SAF:57, 66-69 |
| G5 | Full layout only: GFCI on the layout mains and the tool outlet, fitted and tested, recorded | Ron | S-35 | SAF:58-60; D-451 |
| C1 | Before steps 6 and 7 of commissioning: feeder connectors fitted, radios off (D-553), no loco on the rails until the coin test passes, south straight unpowered (D-323), latching stop and booster checks done, and an approved way to switch track power on (none approved; "do not improvise one") | person, recorded | S-36 | COM:114-157 |
| C2 | Coin test in each district; pass only if the district stays off until a person restores it; a CSB1 without the KITT configuration keeps re-powering a short | person | S-37 | COM:159-174 |
| B15 to B17 (OV) | Meter every supply output to earth, every isolator shell to shell; then Pi socket shell to each strip (more than 20 Mohm); then each board alone with no plugs, 15 V through the stop, stop test with both supplies | person | S-38 | OV:940-942 |
| B18 | Back up, flash stage 0 builds (owner's yes), through an isolator and the "BENCH, NO 5 V" lead | person | S-39 | OV:943 |
| B20 to B21 | Overload tests on every output of both boards; booster RailSync patterns | person, analyser | S-40 | OV:946-947 |
| B23 | Fit all four nodes; flash stage 1; plug in CS-MAIN only; coin test at B1 and B2 | person | S-41 | OV:952 |
| B25 | Flash stage 2; plug in A1 with no rolling stock; read AC rail to rail in B3; phase test: join the black rails across one gap through 1 kohm, read AC between reds: near 0 V = in phase, about 30 V = out (swap the RailSync pair at J110) | person, meter | S-42 | OV:954 |
| B27 | A2 only after D-323 is closed; phase remedy for A2 is at TS-A2, not J110 | person | S-43 | OV:956 |

Today none of G1 to G4 is met: isolators not fitted, no GFCI fitted or confirmed (SAF:62-63) (S-44). No decision row after D-687 records isolator arrival or the ban lifted (decisions.md read to D-824) (S-45).

### 5.8 Track lift power (P105, DESIGNED)

| Step | Action | Check | Id |
|---|---|---|---|
| 1 | LOCKED_TOP, request LOW: CHECKS | no fault, e-stop not pressed, loco stopped (Pi), no train half on | S-46 |
| 2 | POWER_OFF: open lift-section and approach relays | both DCC sense inputs read no DCC for a set time (e.g. 0.5 s), else fault | S-47 |
| 3 | UNLOCK, MOVING, LOCK at LOW; power stays off at LOW | n/a | S-48 |
| 4 | Going up: power on only at TOP, after locks confirmed, and only if the Pi asks; confirmed by DCC sense | no DCC after power-on = fault | S-49 |

Source: P105:112-142.

---

## 6. Failure cases a source states

### 6.1 Test oval (OV 9, DESIGNED)

| Id | Fault | What happens | Source |
|---|---|---|---|
| F-01 | TRACK POWER STOP pressed | train coasts as supplies drain (time U-10); keep-alive run-on not measured (U-7); both boards die; return: ON, boards restart STOPPED | OV:833 |
| F-02 | Short on CS-MAIN | driver limits in microseconds; firmware cuts after 5 ms (fault pin and current) or 100 ms (current alone); off 40 ms; overload event re-powers; handler `POWEROFF` first; all off, STOPPED | OV:842 |
| F-03 | Short on A1 or A2 | booster cuts that output, re-powers after 40 ms, handler switches A1 and A2 off; Pi clears 242/243; guard 963: all off | OV:843 |
| F-04 | RailSync pair open or shorted | firmware switches BOOST outputs off 100 ms after the last packet; a shorted pair is limited to 8 mA | OV:845 |
| F-05 | Command station 15 V fails | all off (no RailSync); restarts STOPPED | OV:846 |
| F-06 | Booster 15 V fails | restarts off; with RailSync present its one on event comes before 208 and it stays off | OV:847 |
| F-07 | Mains outage and return | magnetic stop must stay off after mains returns (U-9, steps 11, 17); boards start STOPPED anyway | OV:848 |
| F-08 | Command station main loop hangs with power on | runs on at last speed; DCC from RMT keeps rails valid; broker gets no reply to `<s>` for 1.0 s and resets the board | OV:868 |
| F-09 | Booster CPU hangs | hardware copies RailSync; DC latch possible through a train across a gap; screen can read "track off reported" with DC on a district; only cover the stop and P3 watchdog | OV:869 |
| F-10 | Booster wired out of phase | short at the first wheel across a gap; found by the phase test | OV:870 |
| F-11 | Standard lead (5 V connected) on isolator 1 | command station logic stays alive through a stop; check display dark with stop pressed | OV:874 |
| F-12 | Stop contact welds | stop has no effect; fall-back: stop's own wall plug and the five plugs | OV:878 |
| F-13 | Train straddles a gap when CS-MAIN goes off | booster output reaches the CS-MAIN bus and its own RailSync input: steady DC, ended by the 100 ms rule | OV:879 |
| F-14 | Kit supply folds back on a dead short | board browns out and restarts STOPPED; booster stays off; broker alarms "restart under load" | OV:880 |
| F-15 | Mains on the rails, one conductor | nothing flows; whole track at 120 V to earth; the next person to touch a rail and earth takes the shock | OV:898 |
| F-16 | Mains across both rails | both drivers, probably both supplies, every decoder lost; each tap passes 94 to 118 mA until its fuse opens | OV:899-900 |
| F-17 | All eighteen plugs out (stop plug, five board plugs, 3 per node x 4) | rails connect to nothing | OV:901 |

### 6.2 Stop design (ES 5, PROPOSED)

| Id | Fault | What happens | Source |
|---|---|---|---|
| F-18 | Welded K-S or K-T contact | second relay cuts; RESET refused | ES:274 |
| F-19 | Welded K4a or K4b | the other cuts the hatch output and its SR-T channel | ES:275 |
| F-20 | A 15 V supply fails and returns | K-V drops SR-T; track stays dead; RESET T needed | ES:284 |
| F-21 | Very short dip of a 15 V supply, or K-V welded | K-V may not drop; command station restarts STOPPED: a program's work (weak, ST4) | ES:285 |
| F-22 | Loop supply lost | as a master stop | ES:283 |
| F-23 | Both contact blocks off a button, or button jammed | that button is dead: weak, test press only | ES:280 |
| F-24 | RONALD sends an old speed after a return | a train starts after power on: weak, rule 3.7 | ES:288 |
| F-25 | K-T closes a live 15 V supply onto about 330 uF on the board with nothing to limit the surge | relay switches 6 A at most | HC finding 2 (lead); ES ST1 (ES:351) |

### 6.3 Reversing (TD, PROPOSED)

| Id | Fault | What happens | Source |
|---|---|---|---|
| F-26 | Swap later than 5 ms | the neighbour output (A) trips first | TD:325 |
| F-27 | Swap shares a 5 A supply with the output it is shorted against | supply may sag, command station may restart: UNVERIFIED (T3) | TD:327 |
| F-28 | Overload not caused by a gap (inrush at RELEASE, power-on with a train on a gap) | district swaps; with another train rightly on a gap, a short follows and all track stops | TD:330-333 |
| F-29 | Hatch 2 fast cut | a train standing over W-G3 or W-G4 feeds the room from output A after K4 has cut it; hatch judged by the slower all-track cut | TD:446 |

### 6.4 Not covered, as sources state

| Id | Not covered | Source |
|---|---|---|
| F-30 | The oval does not protect a person from mains on the rails; floating protects equipment only | OV:54, 894 |
| F-31 | Steady DC of one polarity on a district is not seen; no screen text means "safe to touch" | OV:60 |
| F-32 | A booster main-loop stall over 100 ms inside the on handler can leave outputs on with a dead input | OV:703 |
| F-33 | A stop does not free a trapped hand; the fridge's 120 V stays on | ES:16 |
| F-34 | Isolators protect the Pi and boards, not people | SAF:66; D-451 |
| F-35 | No file gives a start-up order or delay between the 12 V, 15 V and 24 V supplies | FC:75 (lead) |
| F-36 | KITT LINK is not a safety device; never used to decide power is off | SAF:73 |

---

## 7. Conflicts between sources

| Id | Topic | Source A (older) | Source B (newer) | Standing |
|---|---|---|---|---|
| C-01 | Where the stop cuts | OV:283-294 (2026-12-24): mains side, corded paddle switch | FS:408-411 (2026-12-24): mains contactors K-M + TRACK POWER STOP; ES:42-50 (2026-12-25, newest): at the 15 V and 24 V supply outputs through K-T and K-S, ES:342 says use the track part on the test track first | None adopted by a decision. D-761 puts the ES drawing in the report but "the design behind it stays a proposal" |
| C-02 | "Leads never cut" vs relays in the leads | OV:140, 300: supply leads uncut | ES:79-82, 311: K-T in each 15 V line, screw terminal then barrel plug | Open; follows C-01 |
| C-03 | Trip currents | SYS:472 trip_a 5.0; CFG:27-28 no MAX_CURRENT (firmware default 5000 mA, OV:307) | OV:307: 3000 mA command station, 2000 mA booster; LH:710 advises 2.0 A for the loop; D-822 (newest): "track trip current not settled (3.0 or 2.0 A stays a decision)" | Not decided (D-822) |
| C-04 | Supply voltage | SYS:60-61 and BOM:2: 12 V | D-687 (newest): kits with 15 V 5 A supplies; CSB:23 allows 10 to 25 V | 15 V is what is bought; main files not updated |
| C-05 | RailSync source | D-412: "The booster takes its RailSync feed from a dedicated command-station output" | OV:397, 437: from the CS-MAIN bus at TS-MAIN with 1.8 kohm; D-589 PQ-111 (newer than D-412): where RailSync comes from waits for the stakeholder report | Open (D-589) |
| C-06 | District presence detector | D-440: 6N137, 1 kohm 1 W, CSB1-side reader | OV:349: two 510 ohm per tap at the bus end plus fuse, on each node (OV notes D-440's single 1 kohm was not current-limited at its source) | OV design not decided; D-440 wording stands |
| C-07 | Phase 1 track feed | FS:432-448 (older): three outputs ST, LP, WL on two boards | D-733 (newer): Phase 1 is the Windermere loop only; LH:334 one "command station or booster output"; ES:50: "three track outputs on two boards"; TD:289-296: board 1 A = everything outside the districts, board 1 B = Windermere MAIN_AUTO, board 2 = programming and spare | No decision; D-582 PQ-402 (boosters) and D-577 wait for the report |
| C-08 | Wellness route reversing | D-554 (matthew-wahl-FLOW): wellness route is a reversing section with an auto-reverser | D-699 (host, newer): junction faces eastbound, no reversing section, no polarity swap in the hatches; "not final until matthew-wahl-FLOW agrees" (D-663 item 4) | Open between owners |
| C-09 | Which leg of the wye swaps | D-395: "the wye tail is the reversing section"; D-703: one leg must be a reversing section | TD:25 (newest proposal): isolate the whole wellness room part and the whole Port Line instead (D-773 first result) | Proposal; no decision adopts TD |
| C-10 | Feeders per block | INS:64-65 (main): each block one red and one black feeder | FS:452: one pair per section and every 1.5 m; FC:50: a detected sub-bus of 16 or 14 AWG per block | Open |
| C-11 | Feeder turns through the BD20 | INS:73-74 (main) and OV:402: feeder passed once (8 mA) | HC G-13 (lead): the wheelset plan uses four turns (1.9 mA) | Open; BD20 hole size not published (BD:15) |
| C-12 | BD20 count in hand | OV:154: 3 in hand | D-737: 4 by invoices; D-697: 3 more bought (arrival not recorded) | D-737 is the newest count of what is in hand |
| C-13 | Unplug rule, number of plugs | SAF:91-94, MNT:25-28: all four outputs' feeders at both units | OV:453 (newer design): five plugs, the booster's black RailSync plug as well, and node track-side plugs until U-46 | Main text is the rule in force; OV not merged |
| C-14 | Firmware retry after a short | LAP:473-474: the CSB1 re-powers a short every 10 s | OV:842: off 40 ms then re-power (v5.6.6 source); HC table 4 (lead): first retry 40 ms | Different firmware facts; OV is read at the source tag |
| C-15 | Bus wire | OV:151 16 AWG; CSB:32 plugs take 16 to 28 AWG | FS:452 and LH:335 14 AWG (does not fit the plug: tail needed) | Both use a 16 AWG tail at the plug |
| C-16 | Hatch relays | LH earlier: G7SA-2A2B | ES:92 and LH:292-293 (current): G7SA-3A3B | Current LH text agrees with ES |
| C-17 | GFCI groups | FS:465: one device | LH:736-742: four groups; FC:49: two or three | Open |
| C-18 | Test oval track power before GFCI | D-327/D-331 (older): GFCI on tools outlet and layout | D-451 (newer): GFCI required for the full layout only, not before the test track's first power-on | D-451 |
| C-19 | Swapping section lengths | D-770: 1.7 m wye, 1.45 m triangle | D-773, TD:25: whole districts of 11.4 m and 30.2 m | Proposal only |

---

## 8. Not known (and who finds out)

| Id | Not known | Who finds out |
|---|---|---|
| N-01 | Maker, model, earthing, short-circuit behaviour, plug polarity and leakage of both 15 V kit supplies (U-2, U-3) | host (labels on arrival), coordinator records |
| N-02 | Which board of the order is the booster, shipped board revision, firmware version (U-1) | host at arrival (OV step 17) |
| N-03 | Contents of pack E (plugs) (U-43) | host at arrival |
| N-04 | Whether the track voltage equals the supply voltage | bench measurement after the power ban (coordinator) |
| N-05 | Trip current, 3.0 or 2.0 A (D-822) | host decision |
| N-06 | Where the stop cuts (mains, supply outputs) and the stop part; which design is adopted | host decision; stop designer |
| N-07 | Safety relay type, buttons, loop supply, K-V relay (ES:347) | stop designer |
| N-08 | RailSync source (D-589 PQ-111) | host decision (report) |
| N-09 | Phase 1 full-size track feed drawing: which output feeds the Windermere loop, where TS-MAIN, RailSync and tap 1 leave relative to K4 (HC G-03, lead) | coordinator |
| N-10 | Booster use in Phase 1 (D-582 PQ-402) | host decision (report) |
| N-11 | Swap device: MAIN_AUTO on the EX-CSB1, flip time, effect on the shared supply (TD T3); or a separate module (type) | bench test after the power ban; coordinator |
| N-12 | The "new proposed triangle" option named by the host on 2026-12-27 and its track geometry, gaps and feed (D-824: source asked of the host) | host |
| N-13 | Loco currents, keep-alive fitted or not, run-on distance (U-7) | bench, host |
| N-14 | Rail resistance (U-8) | coin test |
| N-15 | BD20 hole size, supply current, release time (BD:15) | bench step 19a |
| N-16 | Tap fuse part (U-46) | coordinator (datasheet) |
| N-17 | Wall circuit N17 breaker size and what shares it | host (panel label) |
| N-18 | 24 V supply models for each machine and hatch; leakage and inrush | lift designer, hatch designer |
| N-19 | Whether the 24 V runs along the track (D-724: explore) and who installs (D-720: Red Seal electrician wish) | host |
| N-20 | Whether the EX-MotorShield8874 on the BOM is in hand, and whether it was on the board at the fault | host |
| N-21 | Cupboard location; district bus lengths depend on it (FC:29) | host |
| N-22 | Start-up order and delays between supplies (FC:75) | coordinator |
| N-23 | Mains cords, strips, terminals and colours (HC G-24, lead) | coordinator, electrician |
| N-24 | Phase rule check method on the full layout; place of gaps for Phase 1 if the triangle is not used (TD:97 says cut now and bridge) | coordinator after measuring |
| N-25 | Whether the isolators have arrived | host |
| N-26 | Display cord 2 or 3 prong (earth path of domain P) | host |
| N-27 | Rev H fuse pad match (P160:67) and 24 V supply model ("to be confirmed by the owner", P160:30) | lift designer (riley316), host |
| N-28 | How the lounge triangle's swapping section is proven live (tap assignment) (WYE:57, 91; FC:70) | coordinator |
| N-29 | Whether the test oval's four plugs or five plugs is the cleaning rule (C-13) | host decision |

---

## 9. Proposed connection diagrams (plain text)

Line codes: `===` power (DC or mains), `~~~` track (DCC), `---` logic or data. `[ ]` = device. Status in brackets.

### 9.1 Test oval track power (OV, DESIGNED; nothing built)

```
WALL DUPLEX 15 A
 |=== half 1 ===[ALWAYS-ON BAR 15 A]===[Pi 27 W]===[Pi 5]
 |                                 ===[9 V]======[HUT 0 MEGA: lamps G/R]
 |                                 ===[PSU-A 12 V GST40A12]=2 A=[TC-01][TC-04]
 |                                 ===[PSU-B 12 V GST40A12]=2 A=[TC-02][TC-03]
 |=== half 2 ===[TRACK POWER STOP 120 V 9 A, latching] (part not confirmed)
                   |=== tap ===[15 V 5 A supply 1]===J201[COMMAND STATION EX-CSB1]
                   |=== tap ===[15 V 5 A supply 2]===J201[BOOSTER EX-CSB1]

[COMMAND STATION] J101 ~~16 AWG~~[TS-MAIN]~~west arm 2.45 m~~[B1 feeder 20 AWG, red via BD20]~~B1 rails (T1,T4)
                                       ~~east arm 2.45 m~~[B2 feeder, red via BD20]~~B2 rails (T2,T3)
                                       ~~1.8 kohm, 22 AWG tw < 0.5 m~~J110[BOOSTER]  (RailSync)
                                       ~~fuse + 2 x 510 ohm~~DCC-A of TC-01..04
                  J103 ~~20 AWG 1 m~~[TS-PROG]~~programming track
                  J114 ---USB-C, no 5 V wire---[ISOLATOR 1]---USB---[Pi]
[BOOSTER]         J101 ~~16 AWG~~[TS-A1]~~A1 bus 1.7 m~~B3, B4 (via BD20s)  ~~tap 2~~DCC-B TC-01, TC-02
                  J103 ~~16 AWG~~[TS-A2]~~A2 bus~~B5, B6 (PLUG OUT until D-323)  ~~tap 2~~DCC-B TC-03, TC-04
                  J114 (nothing in service)
[BD20 x6] ---4-core 24 AWG--- node D32/D33 (LOGIC), D11/D12 loop-back
[TC nodes] ---CAN Cat5e--- [CAN adapter, listen-only] ---USB---[ISOLATOR 2]---[Pi]
```

### 9.2 Full-size Phase 1 track power with the stop (ES and LH, PROPOSED)

```
N17 RECEPTACLE (breaker not read)
 |=== G2 track GFCI ===[15 V supply 1]=+=100 ohm=[K-V1 coil]
 |                                      +=K-T1=K-T2=W82 16 AWG 1 m=J201[COMMAND STATION]
 |                   ===[15 V supply 2]=+=100 ohm=[K-V2 coil]
 |                                      +=K-T1=K-T2=W83=J201[BOOSTER]
 |=== G1 electronics ===[24 V loop supply 1 A]===[SR-M]===[SR-T]===K-T and K-S coils
 |=== G3 machines ===[24 V x6]=fuse=K-S1=K-S2=W17/W30=> machines, hatches (see 9.4)
 |=== G4 tools ===[TOOL OUTLET]

[MS1]-[ES5]-[MS2]-[ES6] ---2 channels--- SR-M --contacts 3,4--+
[K4a.3][K4b.3][K-V1][K-V2][EST] ---2 channels--- SR-T <-------+ ---coils--- K-T1, K-T2
RESET T --- K-T rest contacts --- SR-T reset
opto across K-T1 coil --- hut 0 --- isolator --- Pi (indication only)

[board output] ~~W1 16 AWG 0.5 m~~[K4a]~~[K4b]~~W2 14 AWG 10 m~~ loop bus
     loop bus ~~W3 16 AWG 2 m~~[K-R1]~~[K-R2]~~tap 2~~[BD20]~~ dead section at A (and at B)
     ahead of K4a: fuse + 2 x 510 ohm ~~22 AWG 4 to 12 m~~ tap 1 of nodes A, B, 17, 18, huts
```

### 9.3 Reversing districts (TD, PROPOSED)

```
[BOARD 1] A ~~ plain MAIN ~~ everything outside the districts (Nelson Line, lifts' feed side)
          A ~~ RailSync (if a booster is used; never from a swapping output)
          B ~~ MAIN_AUTO ~~|W-G1|W-G2|W-G3|W-G4|~~ WINDERMERE DISTRICT (wellness room, 11.4 m, hatches 1 and 2, A and B inside)
[SHIELD]  C ~~ MAIN_AUTO ~~|P-G1|P-G2|P-G3|P-G4|~~ PORT DISTRICT (BC Rail Port Line, 30.2 m)   (Phase 3)
[BOARD 2] programming track; spare, or booster for the Port district
Every gap: both rails, opposite, beyond the frog. Stop cuts both 15 V supplies ahead of all outputs.
Short legs first drawn (wye 1.7 m, triangle 1.45 m): too short; cut, unfed and locked only.
```

### 9.4 24 V distribution (ES and LH, PROPOSED)

```
[24 V fridge]    =4 A=[K-S1a]=[K-S2a]=W17 16 AWG 4-8 m=TB(100 uF + clamp)=J1[Rev H]=F1 3 A=J2(SR-1,K-P,K-RUN)=motor
[24 V track lift]=4 A=[K-S1a]=[K-S2a]=W17=TB=J1[Rev H]...
[24 V unloader]  =4 A=[K-S1b]=[K-S2b]=W17=TB=J1[board]...           (plates spring open with no power)
[24 V wall lift] =4 A=[K-S1b]=[K-S2b]=W17=TB=J1[Rev H]...           (brake grips with no power)
[24 V hatch 1]   =1 A=[K-S1a]=[K-S2a]=W30 18 AWG=ES3 (+ and - poles)=magnet; SR1; K4a, K4b coils
[24 V hatch 2]   =1 A=[K-S1b]=[K-S2b]=W30=ES4=magnet; SR2
SR-M contact 1 --- K-S1a, K-S1b coils;  SR-M contact 2 --- K-S2a, K-S2b coils
RESET M --- rest contacts of all four K-S --- SR-M reset
opto across K-S1 coils --- hut 0 (indication only)
```

---

Count of sourced fact ids on this sheet: H-01 to H-77 (77), P-01 to P-57 (57), L-01 to L-35 (35), S-01 to S-49 (49), F-01 to F-36 (36), C-01 to C-19 (19): 273.
