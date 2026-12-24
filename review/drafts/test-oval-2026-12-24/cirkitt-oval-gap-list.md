> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# What Cirkitt's wiring files lack for the test oval (P5-511)

Written by Ron XXIII's side session, 05:05 UTC (22:05 Vancouver 2026-12-23, UTC-7) 2026-12-24. One Fable agent tried to refute it (D-527); its corrections are in. Read-only work on main at `53ca07caf6237050ec15b414fa2ca8941d1fe7ad`. No PR, no repo file changed, no hardware or power.

Scope: only what `hardware/wiring/*.toml` and `hardware/parts/` need before Cirkitt can check the decided oval. Whether the oval works electrically is the separate whole-system check (`out-2026-12-24\test-oval-system.md`), not this list.

Paths: `sys` = `hardware/wiring/kitt-system.toml`, `tt` = `hardware/wiring/test-track.toml`, `inv` = `hardware/wiring/inventory.toml`, `part/` = `hardware/parts/`, `coord:` = the coordination branch. "Holder" below means: enter the item with `status = "placeholder"` and leave the unknown field out.

## 1. Short answer

- Cirkitt still models one CSB1 feeding one oval. **It cannot check the decided oval today.** On main it gives FAIL 0, WARN 0, OK 2, CANNOT CHECK 43, NOT CHECKED 4 on the link checks. One of the two OKs is for the Mega running on the Pi's USB power, which D-242 ends; 17 of 17 wires are placeholders and 25 of 29 links have no wires.
- Most of the structure can be entered now: both CSB1, their two supplies (15 V 5 A), the four track outputs, RailSync, four turnout nodes, two node supplies, the CAN chain and the isolators.
- The values that turn CANNOT CHECK into a verdict mostly cannot be entered yet: wire gauge, length, load current and trip settings.
- **Do not trust an OK on the oval yet.** With both booster outputs at a 5 A trip on one 5 A supply, Cirkitt says OK, because it compares each output on its own (section 5, T1). A Pi joined straight to a CSB1 with no isolator gives no finding at all (T2).

## 2. Entries on main that are now out of date

| # | Where | Says | Should say | Set by |
|---|---|---|---|---|
| S1 | `sys:61` psu_csb1 | 12 V | The new supplies are 15 V 5 A, one per CSB1. Keep the old 12 V unit only as an inventory item awaiting H6 | D-687 (order confirmation) |
| S2 | `sys:125`, `:201` | One CSB1 feeds the whole oval from track A | Command station feeds one main district and PROG; booster feeds two districts | D-440 |
| S3 | `sys` power link pi to mega, `into = "usb"` | The Mega runs from the Pi's USB. Main keeps it on purpose as the pre-fault state (`sys:439`) | Data only; the Mega has its own supply | D-242 |
| S4 | `sys` links psu_csb1 to estop to csb1 | One stop in one supply lead | The stop must cover both units and latch; its form is open | D-440, D-441, Q-181 |
| S5 | `tt:32`, `:45`, `:137` | Which rail is gapped or detected is not recorded | Both rails are gapped at every block boundary; the BD20 is on the red feeder; red is the inner rail | D-213, D-214, `docs/om/installation.md:52`, `:66` |
| S6 | `inv:384` to `:456` det_b2 to det_b6, and `docs/om/installation.md` BD20 table | BD20s land on the hut 0 Mega, D25 to D29 | On the turnout Megas, reported on CAN | D-587 PQ-115 (a), D-456 |
| S7 | `inv:1319` to `:1366` rfid_1 to rfid_4_8 | Grove 125 kHz or ID-12LA readers on hut 0 | 12 PN532 V3 on the turnout Megas' Serial1 to Serial3 | D-341, D-409, D-585 |
| S8 | `inv:1397`, `:1410`, `:1446`, `:1515` to `:1541`, `:1750`, `:1768`; `sys` turnouts, ir, pca, signals | Turnout sensing, DCC input, servos and signals on hut 0 | On one node per turnout | D-305, D-387, D-395, D-408 |
| S9 | `inv:1750`, `:1768` | Servo and position sensor not chosen, planned | 8 Adeept AD002 servos and 16 microswitches (5 A 250 V) in hand | D-687, D-567 JQ-4 |
| S10 | `inv:98` csb1_2 | One replacement item; roles recorded "after H3" | Two items, both ordered. Roles are already decided; only revision, firmware and trip settings wait for H3 | D-440, D-687 |
| S11 | `part/ex-csb1.toml:81`, `:136`, `:144` | Jack 25 V; RailSync "not used by KITT" | The audit gives the jack as 24 V, 5 A; the booster uses RailSync | PA-2, PA-59, D-440 |

| S12 | `sys:69` psu_acc | The turnout nodes' supply is still open | Two GST40A12 for the nodes, two nodes each. How each 0 V is arranged is still not decided (`installation.md:165`) | D-633 |
| S13 | `sys` bd20 device and its two links | `status = "known"` | Holder: the B1 detector is not wired (`inv:371`). Already raised as AUD-A3-V4 | `inv` bd20_b1 |
| S14 | `sys` USB links from the Pi, and the 5.0 A trips | `status = "known"`, no isolator | Holders: isolators go in line, and the trip figure came from the destroyed unit. Already raised as AUD-A3-02 | D-327, D-451 |

## 3. The gaps

### 3.1 Track power

| # | Missing | Decision that sets it | Enter now | Waits for |
|---|---|---|---|---|
| G1 | The booster as its own device | D-440 | Yes: second CSB1, `dcc_source = true` on both, part `ex-csb1` | Board revision and firmware: read at H3. Which unit is the "booster version" is UNVERIFIED (D-687) |
| G2 | Two CSB1 supplies | D-687, D-327 (floating) | Yes: two devices, `supply_v = 15.0`, `supply_a = 5.0`, as holders with the order as source | Reading the labels. Floating 0 V: UNVERIFIED, and there is no field for it (T3) |
| G3 | Districts | D-440; names D-567 JQ-8, D-589 PQ-123 | Three districts plus PROG as separate track devices. B1 and B2 (so T1 to T4) go on the command station's main district (D-567) | **Which of B3 to B6 is on A1 and which on A2: not decided** (`installation.md:63`); the rule for gaps is D-581. Final names: CS-MAIN and CS-PROG are only examples in the decisions |
| G4 | The four track outputs and trips | D-440, D-441 | Four DCC links, each with its `output` (the terminal). PROG `trip_a = 0.25` is on main already | District trips. 5.0 A is the DCC-EX default, not a KITT setting. PA-2 proposes 2.25 A or less per booster output; the KITT build that would set it is not written, and D-553 (2) leaves it unflashed at first power-on |
| G5 | RailSync, command station to booster | D-440, D-412 | A `logic` link, holder. This is the form Cirkitt expects for a booster's signal input (tested) | Source terminal: PQ-111 waits for the stakeholder report (D-589). The two options are the main district's terminal or an EX-MotorShield8874 (Q-183); no shield is in the order, and `sys:140` still has one as a holder. Wire to pin 1 or 2, and the series resistor of PA-24: bench |
| G6 | The [[districts]] table | D-630; schema in `cirkitt_test.py:82` | Name, `station = "command"` or `"booster"` | `detectors` lists need G3 and G16. Until the table exists the Test panel refuses every detector step, which is the safe side |
| G7 | Track per block | D-213, D-214 | Six blocks, each with a red (inner) detected rail and a black (outer) rail. Proposal: use RAIL_1 for red throughout | Which CSB1 terminal feeds red: not decided. It must match across both units (D-412 phase check) |
| G8 | Feeder connectors, one at each of 4 outputs | D-327 (3), D-436 | Four holders, once a connector part file exists (section 4) | Model and rating not chosen. Question Q1 in section 7 |
| G9 | Bus and feeder wires | D-566 (20 AWG is the thinnest accepted, reads WARN) | The wires, as holders | Gauge bought, length and colour: measure on the table. The drawing's 14 AWG bus and 22 AWG feeders are not a decision, and 14 AWG does not fit the CSB1 terminal (16 to 28 AWG) |
| G10 | South straight B5, B6, T3, T4 | D-323; `docs/om/commissioning.md:147` | Add B5 and B6 with a note: no power until the shorts are fixed and recorded. T3 and T4 are fed with blocks B2 and B1, so the note there is: no drive or lap through them | H-B5B6-shorts (hands-on) |
| G11 | Load currents: `draw_a` on both CSB1 and on each district | none | Nothing | Measurement of each loco and car set, or a maker's figure per loco. Today no figure is recorded |
| G12 | One presence detector per district (3) | D-440, D-589 PQ-116 | Three 6N137 circuits as holders; `part/optocoupler-6n137.toml` exists | Its 5 V supply and its reader are not designed (PA-26) |

### 3.2 Pi, USB and isolation

| # | Missing | Decision | Enter now | Waits for |
|---|---|---|---|---|
| G13 | Isolators in line: Pi to command station, Pi to hut 0 Mega, Pi to CAN gateway | D-327, D-400, D-451, D-686 | Split each USB link in two around an isolator device. Four Adafruit 2107 are ordered: command station, Mega, BOS-1, and one spare or for the gateway (D-686) | Isolation rating UNVERIFIED (PA-14); speed switch set and read on the board |
| G14 | No USB link from the booster to the Pi | D-451, `docs/om/commissioning.md:127` | A note on the booster | Cirkitt has no rule for it (T2) |
| G15 | USB leads: Pi to isolator (4 Micro USB ordered), isolator to CSB1, isolator to Mega | D-687; PA-1 for the open VBUS wire | Inventory items. The two old cables stay "inspect under H6" | The CSB1 lead (audit asks for VBUS open): not chosen (D-686) |
| G36 | Pi supply | D-401 | 27 W unit: `supply_v = 5.1`, `supply_a = 5.0` (audit P-2), holder | Whether the old unit passes H6 instead; the Pi's own draw |

### 3.3 The hut 0 Mega

| # | Missing | Decision | Enter now | Waits for |
|---|---|---|---|---|
| G16 | What hut 0 still reads | D-408, D-587 | Its lamp and temperature bar stay. Its BD20 wires (W007, W008) move to a node | Which node reads which block: D-456 says the box nearest the block's feeder; the six are not assigned |
| G17 | Its own supply, psu_mega | D-242, D-327 | Already a holder on main. Take `into = "usb"` off as the power path | Input, voltage and model: not decided (Q-132 deferred). `installation.md:142`: the 5V pin is not used until the owner decides. The load is not measured |
| G18 | Its load: `draw_a` | none | Nothing | Measurement. It matters: at an assumed 0.2 A, Cirkitt puts the regulator at 65 % of its rating on 7.5 V, 104 % on 9 V and 182 % on 12 V |

### 3.4 The four turnout nodes

Working assumption: one Mega 2560 per turnout. **D-539 leaves Mega or Nano, and one per turnout or per pair, to the report.** Enter it marked as such, so a change replaces one file.

| # | Missing | Decision | Enter now | Waits for |
|---|---|---|---|---|
| G19 | Four Megas, MEGA-NODE-TC-01 to -04 | D-408, D-444, D-456 | Four places, part `arduino-mega-2560` | Mega or Nano (D-539). Shield model not identified (item J) |
| G20 | Node supplies: two GST40A12, two nodes each | D-633, D-634 | Two devices, 12 V, 3.34 A | Which two nodes share one. Both are approved; no order is recorded for either |
| G21 | Three 5 V bucks per node | Ron's item J design (J-1, J-11), not an owner decision | Twelve holders, 5 V, 1.5 A (OKI-78SR) | Each buck's input current: Cirkitt does not work it out, so `current_a` is needed on each feed (tested) |
| G22 | Keep-alive timer and switch | D-395, D-397; J-1 | Holder only | Timer part not chosen; relay is a design proposal |
| G23 | CAN: MCP2515, ISO1042, R1SX, two jacks, terminators, gateway SH-C30G | D-397, D-400 | The chain T1 to T4 as holders; D50 to D53 and D2 as drawn | Order of the chain, lead lengths; jack does not fit perfboard (audit L-44); gateway current UNVERIFIED. **Cable pinout, link spec and the isolated CAN supply (so the R1SX too) wait for the report** (D-584, JQ-14 to JQ-16) |
| G24 | DCC tap to D3 through a 6N137 | D-412, with D-567 | All four taps from the command station's main district, since T1 to T4 are in B1 and B2 | Output pull-up value (330 ohm to 4 kohm) not chosen |
| G25 | Readers, 12 | D-409, D-585 PQ-110 | Three per node on Serial1 to Serial3 | Clone board levels UNVERIFIED; shield header for D14 to D19 UNVERIFIED; reader current: measure |
| G26 | Servo on D9, power only during a move | D-579, D-687 | Four holders | AD002 voltage and stall current: maker's figures not read here. Switching part and its pin UNVERIFIED (D-579) |
| G27 | Two microswitches per turnout, D30 and D31 | D-567 JQ-4, D-687 | Eight holders | Contact reliability at logic current: bench. D31 must be separated from the frog relay gate (PA-19) |
| G28 | IR beams, 3 per node, one enable each | D-416, D-585 PQ-108 | TSSP4038 and TSAL6200 as holders | Enable pins (D25 to D27 is a proposal); gate part not chosen |
| G29 | Frog relays and feeds, red and black | D-395, D-397; `installation.md` frog feed | Holders fed from the track side of B1's and B2's BD20 | Relay choice: D-541 (7) waits for the report. Peco frog changes first (D-567 JQ-7) |
| G30 | Lamps and their driver | D-305, D-320 | Nothing at pin level | Driver: KQ-1 waits for the report (D-585). Lamp count follows PR #263 |
| G31 | Six BD20s on nodes, with self-test wire and presence wire | D-378, D-587, D-213 | Six holders; three units are owned (D-341) and B1's still needs its powered H6 test | Buying more follows the bench check (D-378). Pins D32, D33 and the presence pin are not assigned |

| G35 | A clock on each node for the street lamps | D-555 | Four holders; the item J sheet covers the DS3231 | One is ordered, four nodes need one. Address, setting and bus use UNVERIFIED (D-555) |

### 3.5 Stops and later parts

| # | Missing | Decision | Enter now | Waits for |
|---|---|---|---|---|
| G32 | Latching TRACK POWER STOP over both units | D-441, D-440 | One holder in both supply leads | Its form: Q-181 waits for the report |
| G33 | Booster reset button | D-589 PQ-104 | Nothing | Its pin and wiring are not designed |
| G34 | Zone node, arm and dead section, north bypass only | D-642, D-652, D-653, D-662 | Nothing | The loading and unloading spots are not chosen (D-642); the design is being redrawn (D-662) |

## 4. Part files

Nineteen parts load from main today. With the 12 item J sheets added, all 32 (with one test stub for the isolator) load on main at 53ca07c. The sheets' own format check was last run on an older main (030fe21).

| State | Parts |
|---|---|
| On main | ex-csb1, arduino-mega-2560, raspberry-pi-5, nce-bd20, optocoupler-6n137, diode-1n4148, resistor, led, psu-dc, track-section, rail-section |
| Written, not on main (`coord:review/part-sheets-item-j/`) | OKI-78SR, G2R-1-E, G2R-2, ISO1042, R1SX-0505, MCP2515, PN532 V3, TBD62083APG, TSSP4038, GST40A12, GST60A12, DS3231 |
| In open PR #268 (c21b613), generic, no ratings | servo-hobby, microswitch-spdt, ir-foul-sensor, ir-foul-emitter |
| **No file anywhere** | USB isolator, CAN gateway, sensor shield, RJ45 jack, terminal strip, feeder connector, fuse and holder, 2N7000 and P-MOSFET, capacitor, keep-alive timer, stop switch and relay, Pi 27 W supply |

- The isolator file must have the id `adafruit-usb-isolator-2107` exactly: the wiring rules look for that name (`cirkitt_erc.py:102`). Its Pi-side pin must be named `USB_UP`.
- The Pi supply must have the id `raspberry-pi-psu-27w` (`cirkitt_erc.py:86`), or its wires read ERROR.
- TSSP4038 would exist twice: the item J sheet has the datasheet facts, the #268 file does not. Keep one.

## 5. Where Cirkitt would mislead, or stay silent, once the data is in

Found by running a throwaway model of the oval against main's code. Gauges, lengths and loads in it were made up for the test and are not proposals.

| # | What happens | Why it matters | Known? |
|---|---|---|---|
| T1 | Booster outputs at 5 A and 5 A on one 5 A supply: "supply vs trip current" reads **OK** on both. The check looks at one output at a time | This is the PA-2 case (about 10 A through a 5 A jack). Only "supply load" adds the outputs, and it uses running current, not the trip | Partly: AUD-A3-V3 and PA-2 name the missing jack rating. That the rule compares one output at a time (`cirkitt_checks.py`, `check_trip_vs_supply`) is the new part |
| T2 | Pi joined straight to a CSB1 by USB, command station or booster, no isolator: **no finding** | It is the path of the 2026-12-15 fault, and D-451 forbids it | Partly: one rule exists (#251), but it fires only when a track output, or a supply across two grounds, sits on the shared ground. The bare link itself is never a finding. See P5-512 |
| T3 | 0 V of the command station wired to 0 V of the Mega: **no finding**. No field says a supply floats | `installation.md` forbids that wire | P5-512 |
| T4 | Booster placed with RailSync not connected: **no finding** | A1 and A2 would be dead | New |
| T5 | A 12 V supply feeding a buck: CANNOT CHECK until each feed's `current_a` is typed in | Applies to both node supplies | By design |
| T6 | A DC wire is not graded against its fuse or supply | Applies to every 15 V and 12 V lead | AUD-A1-01 |
| T7 | A part's pin limits (`i_max_a`, `v_max`) are recorded but no check reads them | The 5 A jack limit has no effect even when recorded | P5-512 |
| T8 | A hot Mega regulator gives the advice "a regulated 5 V supply on USB" | It is the first of two options given, and it conflicts with D-242 (USB for data only) | New |
| T9 | The inventory accepts board names mega, hut1 to hut99, lift, enclosure. MEGA-NODE-TC-01 is refused | Node pins cannot be assigned under their D-444 tag | New |
| T10 | The Test panel only knows detectors on the hut 0 Mega | D-587 moves the BD20s to the nodes | Noted in the code (`cirkitt_test.py`, `detector_channel`) |

T1 and T2 should be fixed, or stated on the report, before anyone reads an OK on the oval's track power as a pass.

## 6. Suggested order

1. Part files: the isolator, the booster's jack limit in ex-csb1, the feeder connector, and the item J sheets the oval uses.
2. Data PR 1, track power and isolation: S1 to S5, S10, S11, S13, S14, G1 to G8, G10, G13 to G15. All as holders; no gauge, length or load invented.
3. T1 and T2 in the checks.
4. Data PR 2, nodes: S6 to S9, S12, G16, G19 to G31, G35, after the report settles D-539, or marked as the working assumption.
5. After H3 and the table measurements: trips, gauges, lengths, loads. Only then does Cirkitt give verdicts.

Every change to `sys` also needs the drawings regenerated (`link_system --write`), because a test compares them.

## 7. Questions

For Ron:
- **Q1.** The CSB1's track outputs already use a pluggable 3.5 mm screw terminal (`part/ex-csb1.toml`, J101, J103). Does unplugging that count as the D-327 (3) feeder connector, or is a separate one meant? Main's text says it is "not fitted yet".
- **Q2.** `inv:98` says the D-440 data PR comes after H3. Section 6 enters the structure before H3 and only the read values after. Is that acceptable?

For the owner or host, none of them new cards from me:
- Which of B3 to B6 go on A1 and which on A2.
- The hut 0 Mega's supply: input and voltage (Q-132, deferred).
- Already waiting for the report: RailSync source (PQ-111), the stop's form (Q-181), lamp driver (KQ-1), frog relay (D-541 (7)), Mega or Nano (D-539), CAN pinout, link spec and isolated supply (D-584).

## 8. Not verified

- Nothing was measured, and no part in hand was looked at. No maker's page was read for this list; ratings are quoted from the audit, the part files and the item J sheets.
- 15 V 5 A comes from the order confirmation in D-687, not from a label.
- AUD- findings are quoted from the audit of main; AUD-A1-01 was not run again here.
- The full test suite was not run. Cirkitt was run on Windows with stand-ins for three Linux modules.
