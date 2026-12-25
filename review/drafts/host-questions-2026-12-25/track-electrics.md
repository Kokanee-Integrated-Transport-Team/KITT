# Track electrics: programming, mains on the rails, a 24 V line, reader leads

Written 2026-12-24 for Ron XXIII. Paper only: nothing was built, bought, powered, posted or changed. The power ban stands (D-215, D-451).
Marks: **(E)** = estimate. **UNVERIFIED** = not checked by me at a source, or not measured. "FS" = the draft paper `review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md`. "OVAL" = `review/drafts/test-oval-2026-12-24/test-oval-system.md`. "SR" = `system-review.md`. FS and OVAL are drafts, not decisions.

## Short answers

1. **Programming:** plan one drive-on programming siding by the control enclosure, switched by relays, with dead track between it and the main. Do not use the firmware's JOIN. On the test table keep the loose 1 ft piece.
2. **120 V on the rails:** nothing decided or merged makes the CSB1 survive 120 V across both rails. Only unplugged feeders do that. The best cure is that no mains-powered tool ever comes near the track.
3. **24 V line:** yes along the same path, but as one fused pair per machine, each from its own supply. Not one shared 24 V line.
4. **Reader wire:** design for 1 m. Allow up to 2 m only after a bench test. Beyond that, put a small CAN node beside the reader.

## 1. Programming without a ladder

### Recommendation
Build a **drive-on programming siding** for all settings that need the programming output. Use programming on the main only for small trims such as sound volume. Reasons:
- The records already need values **read back from the decoder**: CV122 of loco 645 (D-373, D-491, D-494) and CV29 of every loco (D-438). On the CSB1, only the programming output can read.
- KITT's own throttle rules refuse writes on the main to CV 1-8, 17-25, 29 and 65-95 (`docs/throttle-design.md` on main).

### What each way can do

| | Programming output (service mode) | Programming on the main (POM) |
|---|---|---|
| Which loco hears it | **Every** decoder on that piece of track. The packet has no address | Only the loco with that address |
| Write settings | Yes, all, address included | Most. The current standard allows all settings [N1]; many decoders still refuse address changes on the main [W1]. How KITT's decoders behave: UNVERIFIED |
| Read settings | Yes. The decoder answers with a current pulse of at least 60 mA for about 6 ms [N3], made by its motor, so the loco jolts | **No, on the CSB1.** Reading needs RailCom, and in version 5.6.6 the RailCom switch for this chip is an empty function that always says no [F1] |
| Proof that a write worked | Yes, by answer or read-back | None. The command sends its packets and gives no result [F2] |
| Trains elsewhere | Can stand or run if the track is truly separate | Can stand or run |
| Main danger | A loco or car bridging the joint; two locos on the piece | Wrong address typed; address 0 reaches every loco |

UNVERIFIED: the firmware version of the two CSB1 on order. I read 5.6.6 because the oval draft is based on it.

### The track manager and JOIN
- The CSB1 has two outputs. A is the main, B is programming (D-440). Only one output can be in programming mode at a time [D1].
- **JOIN** (`<1 JOIN>`) sends the main signal to output B as well, so the siding becomes part of the main and a train can drive on and off. The two outputs must be wired in phase [D2].
- What the source code adds [F1, F3]:
  - JOIN powers both outputs and lifts the 250 mA programming limit.
  - If any program sends a read while joined, the firmware silently un-joins, reads, then joins again. The track under a train changes meaning without anyone asking.
  - The 250 mA limit is also lifted **during** each read or write, so it is no full protection for a badly wired decoder.
- KITT's documents block JOIN in the throttle and in every permission mode (`docs/throttle-design.md`, `docs/permission-modes.md` N8). **Keep that.** Relays do the same job where a person can see and test them.

### What goes wrong at the joint
A loco takes power from several wheels. Standing across the joint, it connects the programming output to the main. Then:
- two different signals fight each other through the loco, so an output trips, and a trip stops and latches (D-441);
- programming packets can reach every loco on that main section and **rewrite all of them**. This is my inference from the packets having no address; not tested.
Switching the main off does not remove the second risk, because the rails are still connected.
The NMRA standard recommends an isolated section for this reason [N3].

### How the section is isolated and switched (proposal, not in the records)
```
main ==o== toe of turnout
        \
         ||  S1 guard  ||  S2  ||  S3  ||  bumper + end catch
        each || = both rails cut (as D-214 for blocks)
```
- Three pieces of about 0.30 m each (E). The longest loco drawn, the SD40-2, is 0.24 m by calculation from the prototype length (UNVERIFIED on the models).
- Each piece has relays that break both rails and pick one of: **dead**, main, or programming.
- **At rest everything is dead.** A broken wire or a dead controller gives dead track.
- The "main" and "programming" relays must not be able to close together (forced contacts, opening before closing).
- To program: drive in on "main", stop, switch all to dead, then connect **only** the piece under the loco. The piece next to it stays dead and is longer than a loco, so one loco can never join programming to the main.
- Before switching: a beam at the entry gap is clear, the tag reader has read exactly one expected loco, and speed is 0.
- First rule set: do it only with every train stopped and the main off, as the oval draft has it (OVAL 7.6 rule 15). Relax later if wanted.
- The map must show a train on this track (D-376).

### Two locos on the programming piece
- A write goes into **both**. Both then have the same address, and they answer to one throttle from then on.
- A read mixes two answers. It usually fails. It can also return a wrong value that looks right [my reading of F1].
- This matters for 645 and 688, which run coupled (D-693). With S2 and S3 switched separately, one loco stands on each and only one piece gets the programming output. The stop must be accurate to a few centimetres (E); bench test needed.
- A can car with resistor wheels (D-702) only draws a small steady current. It must not bridge the joint either. The loco has to enter the siding first.

### Where it could sit
- **Full size, first choice:** a dead-end spur at the east end of the south leg, inside the loop, next to enclosure place E2 (pool table room, corridor wall). The straight there is about 8 m (E, FS 2.3). The feed from the enclosure is then a few metres. The points face trains running clockwise (westbound there), so the loco of a beer train goes in first (FS 2.4 puts the loco at the clockwise end).
- Length: turnout 0.26 + clearance 0.11 + three pieces 0.90 + end 0.10 = **about 1.4 m (E)**. Lay it from the start, as D-712 does for the later joins.
- If the enclosure goes to E1 (print area, still open, D-543), move the spur to the straight nearest to it.
- **Second choice, no new turnout:** give the loading siding's dead section a third setting, "programming". It must connect **before** the cart cut-out relay so D-506 still works. Cheaper in track, but it mixes programming with a safety circuit and blocks loading. Not advised first.
- **Test table:** keep the separate 1 ft piece in the middle (OVAL 3). You reach it by hand. No track plan change before the host has measured (D-698). A loose three-piece strip of about 1 m (E) can prove the relays and the sequence without touching the oval.

### What it costs or loses
One more turnout with its own node (one controller per turnout, D-387), about six relays (E), one beam, one reader, one detector, about 1.4 m of shelf, firmware and tests.
**It does not end every ladder job.** Putting a loco on the track, derailments, wheel and rail cleaning, and a dead decoder still need hands at 2.3 m. The track lift that could have brought a train down was dropped (D-524).

### Already decided
Programming track on the command station's output B (D-440, D-582). It stays there at a spot "near the enclosure" (`docs/full-size-layout.md`). Decoder programming uses DecoderPro (D-004). The automatic reader needs a person's YES for every read (`docs/link-monitor.md`, merged with D-694).

### Still open
- "Never climb a ladder" is not in the register. L11 (D-522) says everything is reachable from a stepladder. The two must be settled.
- FS 3.3 puts the programming track inside the enclosure with a 1 m lead. A loco must then be lifted down from 2.3 m. That fails the no-ladder rule.
- Space for the spur, relay contact ratings, and how a loco with a stored-energy capacitor reads: not checked.

## 2. If 120 V reaches the rails

### Recommendation
Make one hard rule: **only battery or hand tools at the track. No corded tool, vacuum or lamp within reach of the rails.** This removes the actual cause of 2026-12-15 (D-206, D-319). Keep every existing layer behind it. Add a **hand-operated track disconnect switch** at reachable height that opens every wire going to the rails, with a visible OFF position.

### Two different accidents
- **Case A: one live wire touches one rail.** With floating supplies and the USB isolator, almost no current flows. The CSB1 probably survives. But the rails now sit at 120 V, silently, and **the next person who touches a rail and something earthed gets the shock** (OVAL 9.3).
- **Case B: live and neutral touch the two rails.** A powered brush head has both. The current runs rail to rail through the CSB1 output. Peak is 170 V against a 15 V board. **The CSB1, the locos on the track and probably its supply are lost.** Isolation and GFCI do not help.

### What protects what

| Measure | People | CSB1 | Pi | Status |
|---|---|---|---|---|
| Track feeders unplugged first (D-208, D-327, D-436) | No, the rails can still be live | **Yes, both cases.** The only sure one | Yes | Rule decided. The board's RailSync plug and the DCC taps must come off too (OVAL 6.2, 9.3) |
| GFCI on the outlet the **tool** uses (D-327) | **Yes for shock to earth**, trips at 4 to 6 mA [G1]. **No for a person across live and neutral** | No in case B; perhaps in case A if it trips in time | Little | Decided, not fitted |
| GFCI on the **layout** supply (D-331, D-451) | Only for faults on that circuit. **Does nothing if the tool is on another outlet** | No | No | Required for full size, not fitted |
| Floating supplies (D-327, D-451) | **No.** It hides case A | Case A yes, case B no | Helps | Decided. To be measured on each supply |
| USB isolators (D-327, D-451, D-686) | **No** | Case A only, together with floating supplies | **Yes** | 4 ordered. The data chip is rated 5,000 V for 1 minute [A1], the power chip 2,500 V (OVAL 4.7). Which is on the delivered board: UNVERIFIED |
| Fuse in the track feeder | No | Not reliably; the board can fail first | No | Not decided |
| Surge diode on the output | No | No, it burns out on steady mains | No | Not proposed: no design (SR, protection study 4b) |
| CSB1 current trip, TRACK POWER STOP, master stop | No | **No.** The stop cuts the supply; the rails stay wired to the board (SR 4c) | No | n/a |
| BD20 detectors, KITT LINK, Cirkitt | No | No | No | "KITT LINK is not a safety device" (`docs/SAFETY.md`) |

### What the three PRs really give
- **#261 (merged, D-711):** a check on **drawings**. Cirkitt finds mains wires even when labelled wrongly, and reports an ERROR if mains is drawn onto a part pin rated below 125 V (D-658). It does not approve mains wiring: mains rows read "NOT CHECKED".
- **#278 (merged, D-707):** also drawings. A Pi drawn straight to a CSB1 or Mega with no USB isolator can no longer read OK. Two outputs on one supply are added up. It does not check that an isolator is fitted, or its rating.
- **#267 (NOT merged; open at ae45ca0 when I read it):** the wellness room hatch design. I found no mains protection for the track in it (searched, not read in full). Its relays cut both rails near an unsafe hatch, for trains, not for 120 V.
- **So: none of the three protects a person or a board.** They only make a bad drawing harder to miss.

### How to make 120 V on the rails practically impossible
1. **No corded tools at the track** (above). Amends D-436, which allows them with the feeders unplugged. Needs the host's yes.
2. **Distance.** No 120 V cable on the track shelf (FS 3.1 says none in phase 1). All 120 V parts stay inside one earthed metal panel, wired only by the Red Seal electrician.
3. **Watch the high outlets.** Four KITT outlets are drawn at 2.40 m; the rail is at 2.30 m (layout study; D-523). They are the nearest mains to the track. Ask the electrician about covers, or about leaving them unused where track passes.
4. **Certified supplies only**, with a Canadian mark, plug-in, output floating. This is what separates 120 V from 15 V in normal use. The formal rule is still deferred (Q-130). Meter each one.
5. **Separation.** 120 V and low voltage never share a cable, tray or box. The Canadian code requires separation or a barrier (rule 16-212 [C1]). The electrician gives the distance.
6. **Earthing.** Earth the panel, metal shelf brackets, hangers and catch trays, so a loose live wire trips a breaker. FS 3.1 advises this; to be confirmed by the electrician. **Do not earth the rails or the CSB1's 0 V:** that recreates the path that burned the last board (D-327).
7. **GFCI** on the layout circuit and on **every** ordinary outlet a person could use near the track. Test monthly.
8. **Fridge compressor.** It is the one mains machine at the track, with a named exception to certified use (D-377). Own circuit, own GFCI, earthed cabinet, nothing of it above the rail.

### Costs and open points
The disconnect switch is a new part (type: multi-pole, rated for 120 V or more, contact gap to be chosen by the electrician). It needs a design. A DCC tap or RailSync wire that bypasses it defeats it. Open: certificate and floating output of the two 15 V supplies (OVAL U-2), whether today's outlets are GFCI (D-319), GFCI leakage with about 18 supplies on one device (FS 3.5).

## 3. A 24 V line along the track

### Recommendation
Run 24 V along the track path, but **one supply and one fused pair per machine**, starting in the control enclosure. Put a buck converter (24 V down to 5 V) at the user where needed; the Rev H machine board already has its own. For a far place such as D by the offices, use a thicker pair or a supply near it. **Do not build one shared 24 V line for all.**

Why:
- **It matches the records.** Each Rev H board runs from its own 24 V supply (D-333), each Arduino has its own (D-242), and D-344 forbids power from the Pi.
- **Fire energy.** Canadian Class 2 wiring is limited to about 100 VA per supply [C1], about 4 A at 24 V. Six machines with 3 A fuses could ask for 18 A, 432 W. One line for that is no longer the low-energy class, and it would run on timber or MDF shelves (D-523).
- **One fault stops one machine**, not all.
- **Machines stay isolated from each other** (FS 3.1). A shared 0 V would undo that.

### The sums
Loss = 2 x length x wire resistance x current. The factor 2 is there and back. Copper values from the usual table, from memory: 16 AWG 0.0132, 14 AWG 0.0083, 12 AWG 0.0052, 10 AWG 0.0033, 8 AWG 0.0021 ohm per metre. KITT's check fails a DC line above 8 % and never lets the warning start above 5 % (D-578). For 24 V that is 1.2 V and 1.9 V.

| Run (one way) and load | 16 AWG | 14 AWG | 12 AWG | 10 AWG | 8 AWG |
|---|---|---|---|---|---|
| 12 m, 3 A | 0.95 V, 4 % | 0.60 V | 0.38 V | 0.24 V | 0.15 V |
| 20 m, 3 A | 1.58 V, 7 % | 0.99 V, 4 % | 0.63 V | 0.39 V | 0.25 V |
| 30 m, 3 A | 2.37 V, 10 % | 1.49 V, 6 % | 0.94 V, 4 % | 0.59 V | 0.37 V |
| 95 m, 3 A, fed at one end | 7.5 V | 4.7 V, 20 % | 3.0 V, 12 % | 1.9 V, 8 % | 1.2 V, 5 % |
| 95 m, 6 A, fed at one end | not usable | 9.4 V, 39 % | 5.9 V, 25 % | 3.7 V, 16 % | 2.3 V, 10 % |
| 47.5 m each way, 3 A per side, fed in the middle | 3.8 V | 2.4 V, 10 % | 1.5 V, 6 % | 0.93 V, 4 % | 0.59 V |

- All rows put the whole load at the far end: the worst case. 95 m is the figure given in the question; I did not find it in the records.
- A buck converter draws **more** current when the voltage falls, so real losses are a little worse.
- **Wire size:** 16 AWG to 12 m, 14 AWG to 20 m, 12 AWG to 30 m, 10 AWG beyond, at 3 A.
- 3 A is the Rev H board fuse, not a measured motor current. Motor currents are not recorded (P5-44).

### Fusing
- One fuse per branch, **at the supply end**, above the machine's load and below what the thinnest wire behind it can carry. Start value: 4 A or 5 A in front of the board's own 3 A slow fuse (E).
- A small supply may shut itself down before the fuse blows (J-13 found this for the 12 V supplies). That is safe but hides which branch failed. Test with a deliberate short once power is allowed.

### Keeping it apart
- **From the DCC bus:** separate cable, different plug family that cannot be swapped, cross at right angles, about 50 mm apart where parallel (E). If 24 V touches the rails it feeds steady DC into the CSB1's 15 V output and, on a loco with analog mode on, can make it **drive off** (D-438 is there for that).
- **From 120 V:** own tray or a barrier (rule 16-212).
- **From the CAN cable:** never in the same cable (D-397 rule 3 says this for 12 V).

### Emergency stops
- Each station's stop breaks **that machine's motor 24 V directly**, not through the Pi (D-509, D-518). The master stop drops the track supplies and all station supplies on the 120 V side (FS 4).
- Never put controllers, readers, signals or CAN nodes on the stopped 24 V. They must stay alive to report. They have their own 12 V.
- Removing 24 V does not hold a load. Each machine needs its spring, brake or counterweight (D-540).
- Motion must not restart when the button is released (D-510; PA-5 found the elevator firmware does this today).

### Back-feed
- A lowering or braking motor can push power back into the line. On a shared line it reaches the other machines and can raise the voltage. Separate supplies stop this.
- Never join two supply outputs. A buck converter can pass current backwards if its output is powered from elsewhere, for example by USB: the Rev H small controller has no blocking diode there (L-15). Rule: no USB lead in while 24 V is on, except through an isolator.

### What the records say about supplies
- **D-503** is about USB, not 24 V: BOS-1's USB link goes behind an isolator until it moves to the station bus.
- **D-542:** no receptacle changes in the fit-out for now. This **favours** low-voltage pairs from the enclosure over a plug-in supply at each machine.
- **GFCI leakage:** many supplies on one GFCI can trip it. The 12 V supply leaks up to 0.75 mA at 240 V by its datasheet (P5-21); trip is 4 to 6 mA. FS 3.5 plans to split onto two GFCIs above 2 mA. Separate 24 V supplies make this worse: that is the price of this advice.
- The layout's 120 V supply count is 18 in the draft (FS 3.1), 6 of them for stations. One shared 24 V supply would save 5.

### Who installs
The 120 V side: Red Seal electrician only (host, today). Low-voltage work also has rules on who may do it. Vancouver runs its own electrical permits, apart from the provincial authority [C2]; I did not find its low-voltage rule. **Ask the electrician.** Letting the electrician do the 24 V too is a good idea.

## 4. How far a tag reader may be from its controller

### Recommendation
- **1 m of wire from reader to controller: design limit.** Up to **2 m only after the bench test** passes on the real cable. Over 2 m: not directly.
- For a far spot, put a **small reader node beside it**: controller, up to three readers on leads under 1 m, isolated CAN, 12 V feed.

### What the records chose
- Readers go on the turnout Megas, on a "short lead" (D-409 rule 5). Same reader at full size (D-446). Numbered by block (D-445).
- They use the **serial port (HSU)**, not SPI (D-585). So at most three readers per Mega and no spare port.
- Purchase tentatively approved (D-410); bench lot first (D-547); 15 readers ordered (D-687).
- The full-size question (PQ-112) **waits for the stakeholder report** (D-547). Ron's advice there is the same as mine: reader nodes on CAN.
- D-652 already uses such a node at each beer siding.

### The limits

| Connection | Practical limit | Why |
|---|---|---|
| **HSU (serial, 115,200)** | **1 m; 2 m if tested; about 3 m has no margin left** | Sum below |
| SPI | about 0.5 m | Fast clock on several wires; one bad lead silences the CAN chip on the same bus (P5-118). The levels do not fit a 5 V Mega (J-14) |
| I2C | under about 1 m here (E) | The bus allows 400 pF, a few metres at best [I1]. A hung bus stops everything on it. All these readers share one address (from memory, UNVERIFIED), so one per bus |

**The HSU sum (E).** The reader only pulls the line down; a 4.7 kohm resistor pulls it up (J-15). Cable has about 110 pF per metre, so the rise is late by about 0.5 microseconds per metre, or 0.06 of a bit. The Mega runs 2.1 % fast, which eats 0.20 of a bit over one character, and its sampling another 0.125. Of the half bit available, about 0.18 is left: **3 m uses all of it.** 1 m uses a third, 2 m two thirds. Electrical noise from the DCC bus is not in this sum.
A slower speed does not rescue a long lead: the reader is said to start at 115,200 after each power-up (OVAL U-32, UNVERIFIED).

### For a far reader: two ways

| | Reader node on CAN (advised) | Line driver on the serial wire (RS-422) |
|---|---|---|
| Reach | CAN chain about 180 m allowed for 20 nodes, about 65 m planned (layout study 6.7) | Hundreds of metres at this speed by standard practice; 1,200 m is TI's conservative rule for slow data [R1] |
| Parts | One more controller, isolated CAN part and hut | A driver at **both** ends, 5 V at the reader |
| Problem | More nodes, about 5 W each (SR) | Needs a free serial port. A turnout Mega with three readers has none. A cut cable takes the reader and may disturb the node |
| Fault effect | A dead node goes silent and its sections read occupied | Must be detected by time-out |

Use the line driver only when a node has a free port, one single reader sits 2 to 10 m away (E), and a node would be wasted.

### Rules for every lead
Four-core shielded, screen joined to 0 V **at the controller end only**, 4.7 kohm pull-up at the Mega, lead leaves the reader at a right angle, kept off the rails and DCC feeders, plug that cannot shake loose. A reader fault must never change a signal or a turnout (D-409 rule 3).

### Open
FS table D9 says "to 2 m" while SR J-15 says about 1 m. Change D9 to 1 m, or 2 m after test. The number of reader nodes is not settled.

## Clashes with decisions
- **D-522 L11** (reachable from a stepladder) against "never a ladder" (today, not in the register).
- **D-436** allows corded tools with feeders unplugged; section 2 proposes none at all.
- **D-333, D-242, D-540 and FS 3.1** (separate supplies) against one shared 24 V line.

## Sources
Records: `decisions.md`, `system-review.md` (SR), `review/phase5-step2-communications-2026-12-22.md`, `review/full-size-layout-study-2026-12-22.md`, `review/pr261-final-review-78f5bb6-2026-12-24.md`, `review/pr278-review-21cc47d-2026-12-24.md`, `docs/` at origin/main 52f7dcc9.
- [F1] DCC-EX 5.6.6 source, read today: `DCCACK.cpp`, `TrackManager.cpp`, `MotorDriver.h` (250 mA), `DCCWaveformRMT.cpp` (RailCom). https://github.com/DCC-EX/CommandStation-EX/tree/v5.6.6-Prod
- [F2] Same, `DCC.cpp` and `DCCEXParser.cpp` (`<w>`, `<r cab cv>`). [F3] Same, `TrackManager.cpp` `setJoin`, `DCCEXParser.cpp` `<1 JOIN>`.
- [D1] https://dcc-ex.com/mkdocs-test/reference/trackmanager/trackmanager/ [D2] https://dcc-ex.com/reference/software/command-summary-consolidated.html
- [N1] NMRA S-9.2.1, 2025-01-24, 2.3.7.3 (copy hosted by Princeton). [N3] NMRA S-9.2.3, 2012: https://nmra.com/sites/default/files/standards/sandrp/DCC/S/S-9.2.3_2012_07.pdf
- [W1] DCCWiki FAQ on extended addresses on the main; seen only in search results, page refused to load.
- [G1] IAEI, UL 943 article: https://iaeimagazine.org/magazine/2017/09/05/its-time-we-update-ul-943-again/ (search result). Live-to-neutral limit: a secondary source, and how the device works.
- [A1] https://www.analog.com/en/products/ADuM4160.html (search result).
- [C1] Commentary on the 2024 Canadian Electrical Code, section 16: https://electricalindustry.ca/latest-articles/guide-to-the-canadian-electrical-code-part-section-16-class-1-class-2-circuits/ (search result; the code itself was not read). [C2] Technical Safety BC pages (search result).
- [I1] NXP P82B715 pages (search result). [R1] TI SLLA272D (search result).
