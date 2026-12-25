# Hardware check, area track power and mains: every part and every wire

2026-12-25, for Ron XXIII (D-759). On paper only: nothing was powered, bought, flashed or connected (D-451). Facts only, no verdicts. 66 parts, 233 connection rows.

**How to read it**
- (E) = estimate, no length and no current is measured. UNVERIFIED = no source found. "From memory" is said where it applies.
- Phase 1 = wellness loop first (D-733), counts of D-739, two trains (D-738). Full = all three phases. "x2" = the same wire on two places; a row stands for one wire.
- DCC is an alternating square wave of about the supply voltage, here +/-15 V. That the track voltage equals the supply voltage is the project's working value, to be measured.
- Wire: mm2 (AWG). n/a = does not apply.

**Sources:** [OV n] test-oval-system.md. [FS n] full-size-phase1-system.md. [LH n] lift-design/lift-and-hatch-design.md. [ES n] stop-design/emergency-stop-design.md, version of 01:36. [AR n] arms-design/barrier-arms-design.md, 01:36. [FC n] the first check, full-size-connections-fable-2026-12-25.md, track list. [PA n] physical-audit-2026-12-22.md. D-n decisions.md.
**Makers' papers opened today:** [DX] DCC-EX board guide. [KC] DCC-EX board design files (schematics, in part). [CS] DCC-EX firmware 5.6.6 source. [DRV] TI DRV8874. [TLP] Toshiba TLP2361. [BD] NCE BD20 manual. [GST] MEAN WELL GST40A. [G7] Omron G7SA. [ESU] LokPilot 5 manual, 8th edition. [LS] ESU LokSound 5 page. [STX] SoundTraxx TSU-21PNEM8 page. [PX] Phoenix Contact product page (search extract). Links are in table 1.

The machines, hatch circuits, stop buttons and node boxes are in the other tables; here they start at the supply and end at the first terminal of the machine or node.

## Table 1. Every piece of hardware

| id | part | exact type | qty Phase 1 | qty full | supply | worst current | logic level or signal | status | datasheet | read |
|---|---|---|---|---|---|---|---|---|---|---|
| T1-01 | Command station | DCC-EX EX-CSB1 (files RevB; shipped revision UNVERIFIED), ESP32-WROOM-32E, 2 x TI DRV8874 | 1 | 1 | 15 V DC on J201 (board 10 to 25 V; jack part 24 V, 5 A max) | 3.40 A (3.00 main + 0.25 programming + 0.15 logic E) | 3.3 V; RailSync input isolated | ordered (D-687), due 2027-01-04 to 01-12 | https://dcc-ex.com/mkdocs-test/support/ex-csb1/ex-csb1-full-guide/ and https://github.com/DCC-EX/EX-CSB1 | guide read today; design files read in part today (part values, driver net names), pad nets from the earlier audit [PA P-10] |
| T1-02 | Booster | same board, booster firmware settings | 1 (needed only if the loop is split or the reverser is built; no Phase 1 output is assigned, see G-04) | 1 | 15 V DC on J201 | 4.15 A (2 x 2.00 + 0.15 E) | 3.3 V; RailSync in through TLP2361 | ordered (D-687) | as T1-01 | as T1-01 |
| T1-03 | Third output board for the wye leg and the triangle side | EX-CSB1 as booster 2, or a reverser board, or EX-MotorShield8874 on T1-01 | 0 (sections laid, unfed, locked) | 1 (2 outputs) | own 15 V supply | UNVERIFIED | 3.3 V | not chosen. A "motor shield" is in the expense list; its type is not recorded (G-06) | https://github.com/DCC-EX/EX-MotorShield8874 | not read today; figures from [PA P-12] |
| T1-04 | Track driver on the board (U102 = A, U101 = B) | TI DRV8874PWPR | 2 per board | 2 per board | 4.5 to 37 V (VM = 15 V) | hardware trip 6 A min, 10 A typ; firmware as built 5.0 A, planned 3.0 or 2.0 A | inputs VIH min 1.5 V, VIL max 0.8 V, 100 kohm pull-down; board fits 100 kohm more on nSLEEP (R104) | on the board | https://www.ti.com/lit/ds/symlink/drv8874.pdf | read today (SLVSF66A) |
| T1-05 | RailSync optocoupler on the board (U104) | Toshiba TLP2361, R115 1 kohm 0402, D106 Schottky across it | 1 per board | 1 per board | 2.7 to 5.5 V side at 3.3 V | input 2 to 6 mA recommended, 10 mA absolute, threshold 1.3 mA max at 105 C | output to IO32, low 0.4 V max at 3.2 mA | on the board | https://toshiba.semicon-storage.com/us/semiconductor/product/isolators-solid-state-relays/detail.TLP2361.html | read today (2026-03 sheet) |
| T1-06 | Supply for T1-01 (kit brick) | 15 V 5 A DC; maker, model, mark, prongs, earthing not recorded | 1 | 1 | 120 V AC in, 15 V out | 5 A rating; inrush and leakage UNVERIFIED | none | ordered | none known | not read: no sheet named (oval U-2, U-3) |
| T1-07 | Supply for T1-02 (kit brick) | as T1-06 | 1 | 1 | as T1-06 | 5 A | none | ordered | none known | not read |
| T1-08 | Supply for T1-03 | 15 V 5 A, floating | 0 | 1 | 120 V AC | 5 A | none | not chosen | none | not read |
| T1-09 | Old command station supply | 12 V DC, model and amps not recorded | 0 | 0 | 12 V | UNVERIFIED | none | in hand; to be checked before reuse (H6) | none | not read |
| T1-10 | Barrel socket to screw adapter, supply side | 5.5 x 2.1 mm, 5 A or more | 2 | 3 | 15 V | 4.15 A | none | on no list (G-05) | none | not read |
| T1-11 | Barrel plug lead, board side | 5.5 x 2.1 mm plug, 5 A or more, 1.3 mm2 (16 AWG) | 2 | 3 | 15 V | 4.15 A | none | on no list (G-05) | none | not read |
| T1-12 | Track output plug (green), 2-pole 3.5 mm | Phoenix Contact MC 1,5/ 2-ST-3,5 (1840366) or the kit copy | 4 (2 per board) | 6 | DCC 15 V | 8 A rated; 28 to 16 AWG | none | ordered with the kit, contents UNVERIFIED (U-43) | https://www.phoenixcontact.com/en-us/products/pcb-plug-mc-15-2-st-35-1840366 | maker product page read as a search extract today |
| T1-13 | RailSync plug (black) | same family | 1 per board | 1 per board | DCC 15 V | 8 A rated | none | ordered with the kit, UNVERIFIED | as T1-12 | as T1-12 |
| T1-14 | RailSync series resistor | 1.8 kohm, 0.5 W or more, flameproof | 1 + 1 spare | 2 + 1 (one per booster) | DCC 15 V | 5.2 mA, about 45 mW | none | to buy, part not chosen | none | not read |
| T1-15 | Barrier strip for the main output (TS-MAIN) | 6-way, 10 A or more, two combs | 1 as in the oval; no Phase 1 drawing shows it (G-03) | 1 | DCC 15 V | 3.0 A | none | to buy, not chosen | none | not read |
| T1-16 | Barrier strips for the other outputs | 4-way, 10 A or more | 1 (programming) to 3 | 4 | DCC 15 V | 2.0 A | none | to buy, not chosen | none | not read |
| T1-17 | Track power stop relays K-T1, K-T2 | Omron G7SA-3A1B 24 V with socket P7SA-10P or -10F | 2 | 2 (three supplies need the spare third pole) | coil 24 V DC | coil 15 mA; contact 6 A at 30 V DC resistive, 1 A at 24 V DC inductive, 0.1 ohm max | none | proposed [ES 3.2] | https://assets.omron.eu/downloads/latest/datasheet/en/j120_g7sa_relays_with_forcibly_guided_contacts_datasheet_en.pdf | read today |
| T1-18 | Machine supply relays K-S1a, K-S1b, K-S2a, K-S2b | as T1-17 | 4 | 4 for six supplies; more places need more | coil 24 V DC | coil 15 mA; contact up to 3.0 A used | none | proposed [ES] | as T1-17 | read today |
| T1-19 | Mains contactors K-M | type never named | 0 or 2: [ES] drops them, [FS] and [LH] still draw them (G-01) | 0 or 2 | 120 V AC | UNVERIFIED | none | not chosen | none | not read |
| T1-20 | Corded track stop switch of the oval | paddle switch, 120 V 9 A, one socket | 0 if [ES] is accepted | 0 | 120 V AC | 1.25 A | none | to buy, not confirmed (oval U-9) | none read by me | not read |
| T1-21 | Hatch rail relays K4a, K4b | Omron G7SA-3A3B 24 V by [ES] (third pole for SR-T); G7SA-2A2B by [LH]; 14-pin socket for the first | 2 | 2 or more (hatch zone of Phase 2 is separate) | coil 24 V DC | coil 20.8 mA (3A3B) or 15 mA (2A2B); rail contacts 2.0 or 3.0 A; 0.1 ohm max each | none | proposed [ES], [LH] | as T1-17 | read today |
| T1-22 | Lift rail relays K-R1, K-R2 | Omron G7SA-3A3B 12 V by the arm design [AR] (third poles for servo feed and yellow lamps); G7SA-2A2B 12 V by [LH] | 4 (2 at A, 2 at B) | 4, plus 2 for every further lift place that is built | coil 12 V DC | coil 41.7 mA (3A3B) or 30 mA (2A2B); rail contacts 2.0 or 3.0 A | none | proposed [LH] | as T1-17 | read today |
| T1-23 | 15 V present relays K-V1, K-V2 with 100 ohm 3 W flameproof resistor | small two-pole relay, 12 V coil | 2 | 3 | 15 V DC | 0.03 A | none | proposed [ES], not chosen | none | not read |
| T1-24 | Occupancy detector | NCE BD20 (524-205) | 5 blocks, up to 7 with bypass and dead sections (E) | 16 blocks, plus wye leg, triangle side and hatch zones: 18 to 21 (E) | 5 to 12 V DC on terminal 4, for its LED and relay outputs only | feeder 5 A booster: 4 turns at most; LOGIC 10 mA at 12 V; RELAY 150 mA; own draw not published | open collector, 0.7 V or less when tripped, 0.5 mA load | 4 in hand (D-737), 3 more released (D-697), arrival not recorded | https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199 | read today (4 pages). Hole size, board size, release time and supply current are not in it |
| T1-25 | Detector loop-back wire | 30 AWG enamelled or wire-wrap, 4 turns, with 330 ohm | 1 per BD20 | 1 per BD20 | 5 V pulses | 15 mA peak | 5 V | to buy | none | not read |
| T1-26 | DCC tap: resistors | 510 ohm, 0.5 W, flameproof, two per tap | 10 to 12 taps (6 tap 1, 4 to 6 tap 2) | 40 taps for 20 nodes | DCC 15 V | 14 mA; 0.10 W each | none | to buy, not chosen | none | not read |
| T1-27 | DCC tap: fuse and holder | about 32 mA fast, 250 V AC, 674 ohm or less hot | 6 by [LH] (tap 1 only); 10 to 12 by [OV] (every tap) | 20 or 40 | DCC 15 V | 14 mA service | none | not chosen (oval U-46) | none | not read |
| T1-28 | DCC tap: optocoupler, at the node | 6N137, 1N4148 reverse diode, 1 kohm pull-up, 0.1 uF | 1 per tap | 1 per tap | 5 V node side | LED 13.3 mA; needs 5 mA, 15 mA max recommended (one maker) | output low 0.6 V max at 13 mA; high by 1 kohm to 5 V | to buy | hardware/parts/optocoupler-6n137.toml (onsemi, Vishay) | project part file read; maker sheets not re-read |
| T1-29 | Loop or district bus | 2.1 mm2 (14 AWG) stranded pair, red and black | 10 m to the far point (E); loop about 16 m | 94 m of track in 3 districts (E) | DCC 15 V | 2.0 or 3.0 A | none | to buy; insulation and rating not chosen | none | not read |
| T1-30 | Bus tail and detected sub-bus | 1.3 mm2 (16 AWG) stranded pair | 0.5 m tail, 2 m each at A and B; other blocks not listed (G-08) | one sub-bus per block, about 6 m average (E) | DCC 15 V | 2.0 or 3.0 A | none | to buy | none | not read |
| T1-31 | Feeders | 0.52 mm2 (20 AWG), under 0.3 m, every 1.5 m | about 11 pairs for 16 m (E) | about 63 pairs for 94 m (E) | DCC 15 V | up to the trip (3.0 A) | none | 20 AWG wire in hand (amount not recorded); rating to be read (D-566) | none | not read |
| T1-32 | Frog wire | 0.82 mm2 (18 AWG) | 3 per turnout with a hut | 3 per turnout | DCC 15 V | trip current | none | to buy | none | not read |
| T1-33 | Frog relays K-RT, K-FE | Omron G2R-1-E DC5 | 4 (2 huts; 6 turnouts laid, 2 in use) | 32 | coil 5 V DC | coil 106 mA; contact 16 A at 30 V DC | none | 10 approved; purchase not recorded | review/part-sheets-item-j/omron-g2r-1-e-dc5.toml | project sheet read; maker sheet not re-read |
| T1-34 | Insulated rail joiners or cut gaps | code 100 | 2 per boundary; boundary list for Phase 1 not written | 2 per boundary | DCC 15 V across a gap; up to 30 V between opposed districts | none in normal use | none | joiners in hand: number not recorded | none | not read |
| T1-35 | Track and turnouts | code 100 flex; large turnouts, live frog (SL-E88, SL-E89 in the oval list) | 16 m in use; 6 turnouts laid, 2 in use | 94 m; 16 turnouts | DCC 15 V | trip current | none | 24 m flex and 6 large turnouts in hand (D-737) | none read | rail resistance UNVERIFIED (U-8) |
| T1-36 | Programming track | 0.3 m piece, or the later drive-on siding | 1 | 1 | DCC 15 V | 0.25 A trip at rest; limit lifted during a read or write | none | in hand (oval piece) | none | n/a |
| T1-37 | Swapping section of the wye (curved leg) | both rails cut at both ends, about 1.7 m between cuts | 0 in use (rough-in place to be confirmed, G-07) | 1 | DCC 15 V | 2.0 A | none | not designed | none | n/a |
| T1-38 | Swapping section of the triangle (straight side) | both rails cut at both ends, about 1.45 m | 0 in use | 1 | DCC 15 V | 2.0 A | none | not designed | none | n/a |
| T1-39 | Resistor axle | 1206 chip 3.3 kohm 1 % 0.25 W (Yageo RC1206FR-073K3L) on metal wheelsets | 28 axles: 7 cars x 4 (E) | 152 axles: 38 cars x 4 (E) | DCC 15 V | 4.55 mA, 68 mW each | none | 200 chips and glue approved (D-386), order not recorded | none | not read |
| T1-40 | Locomotive 6313 (BEER-01) | Athearn 72191, SD40-2, SoundTraxx Tsunami2, exact decoder type not recorded | 1 | 1 | DCC, 7 to 22 V for most Tsunami2 types | not measured; motor stall rating 1 or 2 A by type | function outputs 100 mA each by type | in hand; CV29 = 34 on record (M-15) | https://soundtraxx.com/products/tsunami2-digital-sound-decoders/ | two product pages read today (one in full, others as search extract); the model's own decoder type is not known |
| T1-41 | Locomotive 3176 (BEER-02) | InterMountain 49371S-01, SD40-2, ESU LokSound, version not recorded | 0 (Phase 2) | 1 | DCC; range not on the page | not measured; LokSound 5 gives up to 1.5 A to the motor | function outputs | in hand | https://www.esu.eu/en/products/loksound/loksound-5/ | page read today; which LokSound is fitted is UNVERIFIED |
| T1-42 | Locomotives 645 and 688 (FREIGHT-01) | Rapido 33030, M420 A and B, each with ESU LokPilot 5 (21-pin socket) | 2 | 2 | DCC; range not found in the manual text | not measured; decoder 1.5 A motor, 2.0 A total, 3.0 A short term | function outputs 250 mA each | in hand; 645 recorded as LokPilot 5 (M-15), 688 by the invoice (2 decoders) | https://www.esu.eu/en/products/lokpilot/lokpilot-5/ and manual 51211, 8th edition | manual table read today |
| T1-43 | PASS-01 locomotive | none on the roster | 0 | 1 | DCC | UNVERIFIED | none | future purchase (D-704) | none | n/a |
| T1-44 | Speakers | 6313: Tsunami2 amplifier 2 W into 8 ohm (one type read); 3176: LokSound 5 3 W into 4 to 32 ohm; 645, 688: decoders without sound | 1 (6313) in use | 2 and PASS-01 | from the decoder | UNVERIFIED | none | fitted by the maker or not: not recorded for any loco | as T1-40, T1-41 | pages read; speaker parts UNVERIFIED |
| T1-45 | Keep-alive capacitor in a loco | optional for LokPilot 5 (runs on 2 s, maker) and LokSound 5; Tsunami2 types have a plug or wires for one | not recorded for any loco | not recorded | from the decoder | charge current UNVERIFIED | none | UNVERIFIED (U-7) | ESU manual 6.11.2; SoundTraxx product page | read today |
| T1-46 | Lit passenger cars | 16 for PASS-01 | 0 | 16 | DCC | 20 to 100 mA each (E, from [FS]) | none | future purchase | none | n/a |
| T1-47 | Wall receptacle, circuit N17 | feeds four receptacles at 2.40 m; breaker size not read | 1 | 1 or 2 circuits | 120 V AC | 4.5 A (E) Phase 1, 7.8 A by labels; 12 A allowed on 15 A | none | drawn in the fit-out, not built | full-size-layout-study-2026-12-22.md | project file read |
| T1-48 | Fridge receptacle, own circuit and GFCI | not in the fit-out (D-542) | 1 | 1 | 120 V AC | fridge label not recorded | none | not provided | none | n/a |
| T1-49 | GFCI devices G1 to G4 | Class A, trips at 4 to 6 mA | 4 by [LH]; 1 by [FS] | 3 or more | 120 V AC | 12 A | none | not chosen (needed for the full layout, D-451) | none | trip range from the audit, not from a maker sheet |
| T1-50 | Power panel or outlet strips | metal panel by [FS], 8-outlet bar by the oval; [LH] names neither | 1 | 1 | 120 V AC | 12 A | none | not chosen | none | not read |
| T1-51 | Tool outlet on its own GFCI | G4 | 1 | 1 | 120 V AC | tool | none | not chosen | none | not read |
| T1-52 | Power bar in hand | model and rating not recorded; present at the fault of 2026-12-15 | 0 | 0 | 120 V AC | UNVERIFIED | none | in hand; to be checked (H6) | none | not read |
| T1-53 | 12 V node supply | MEAN WELL GST40A12-P1J, 12 V 3.34 A, C14 inlet, floating (output to earth part rated 0.5 kV AC) | 4 (huts 1, hatch nodes 1, zone A 1, zone B 1) | 11 (8 for 16 huts, 1 hatch, 2 zones), more if C, D or option places get zone nodes | 90 to 264 V AC in; 12 V out | 2.7 A worst (two huts), 1.7 A (zone node with two stalled arm servos, E); inrush 35 A at 115 V cold; leakage 0.75 mA max at 240 V | none | 1 approved, 1 decided (D-633, D-634), no order recorded | https://www.meanwell.com/Upload/PDF/GST40A/GST40A-SPEC.PDF | read today |
| T1-54 | C13 cord | 3-wire, Canadian mark | 4 (plus one for each other C14 supply) | 11 | 120 V AC | 1 A | none | on no Phase 1 list; 2 on the oval list | none | not read |
| T1-55 | Barrel socket to screw adapter, 12 V | 5.5 x 2.1 mm, 3.34 A or more | 4 | 11 | 12 V | 2.7 A | none | to buy, not chosen | none | plug current rating not printed for P1J [part sheet] |
| T1-56 | 12 V fuse block and fuses | 5 x 20 mm, 2 A fast | 6 fuses (2 huts, 2 hatch nodes, 2 zone nodes) | 20 fuses | 12 V | 1.34 A | none | to buy, not chosen | none | not read |
| T1-57 | 24 V machine supply | Class 2, floating, 3.5 to 4.2 A | 4 (fridge, track lift, unloader, wall lift) | 4, plus the further places | 24 V DC | 2.0, 3.0, 1.6, 2.2 A (E) | none | not chosen | none | not read; inrush and leakage UNVERIFIED |
| T1-58 | 24 V hatch supply | floating, 1 A now, 3 A with a motor | 2 | 2 | 24 V DC | 0.6 A (E) | none | not chosen | none | not read |
| T1-59 | 24 V machine fuse | 4 A, at the supply | 4 (hatches 1 A: 2) | 4 and 2 | 24 V | 3.0 A | none | not chosen | none | not read |
| T1-60 | Stop loop supply | 24 V, 1 A, Class 2, floating, always on | 1 | 1 | 24 V DC | 0.34 A (E) | none | not chosen | none | not read |
| T1-61 | Pi supply | 27 W USB-C, 5.1 V 5 A | 1 | 1 | 120 V AC | 5 A | none | approved; see the control table | https://www.raspberrypi.com/documentation/ | not re-read (audit P-2) |
| T1-62 | Hut 0 supply | 9 V, 1 A, regulated, 5.5 x 2.1 mm | 1 | 1 | 9 V DC | 0.10 A | none | not chosen | none | not read |
| T1-63 | Alarm battery charger | 13.6 V float, floating output, 0.3 A | 1 | 1 | 120 V AC | 0.3 A | none | not chosen (new in [LH]) | none | not read |
| T1-64 | USB isolator for the command station | Adafruit 2107 (ADuM4160 data, ADuM5000 power) | 1 | 1 | 5 V from the Pi | 0.10 A on the isolated side; up to about 0.29 A drawn (search figure) | USB full speed | ordered (4) | https://www.adafruit.com/product/2107 | not read today (audit P-4) |
| T1-65 | USB-C lead without a 5 V wire, command station | A to C, VBUS open | 1 | 1 | data only | none | USB levels | on no order (the ordered cables are Micro USB) | none | not read |
| T1-66 | Input damping at each 24 V terminal block | 100 uF 50 V and a clamp below 38 V | 4 to 6 | as machines | 24 V DC | surge only | none | proposed [ES 3.2], not chosen | none | not read |

## Table 2. Every connection


### M. Mains, 120 V AC

Cord colours and strip terminals are not in any file. Every wire here is drawn in no wiring file: only a tree exists ([FS] 3.1, [LH] 7.4). Wire size: "cord" = the maker's own or a 14 AWG cord to be chosen.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| M-01 | Receptacle N17, line | GFCI G1 to G4 line side, line (x4) | power | 120 AC | 4.5 (E) in all, 7.8 by labels | n/a | group dead | live | cord, UNVERIFIED | [LH 7.4]; breaker unread [FS 3.2] |
| M-02 | Receptacle N17, neutral | GFCI G1 to G4 line side, neutral (x4) | power | 120 AC | 4.5 (E) in all, 7.8 by labels | n/a | group dead | live | cord, UNVERIFIED | [LH 7.4]; breaker unread [FS 3.2] |
| M-03 | Receptacle N17, earth | GFCI G1 to G4 line side, earth (x4) | ground | 120 AC | 0; fault current only | n/a | protection lost and nothing shows it | live | cord, UNVERIFIED | [LH 7.4]; breaker unread [FS 3.2] |
| M-04 | G1 load side, line | electronics strip, line | power | 120 AC | about 1.6 (E) | n/a | Pi, huts, stop loop, hut 0 dark: full stop, hatches open | live | UNVERIFIED | [LH 7.4] |
| M-05 | G1 load side, neutral | electronics strip, neutral | power | 120 AC | about 1.6 (E) | n/a | Pi, huts, stop loop, hut 0 dark: full stop, hatches open | live | UNVERIFIED | [LH 7.4] |
| M-06 | G1 load side, earth | electronics strip, earth | ground | 120 AC | 0 | n/a | protection lost, not shown | live | UNVERIFIED | [LH 7.4] |
| M-07 | G2 load side, line | track strip, line | power | 120 AC | 1.25 (150 W) | n/a | both boards off, all track dead | live (K-M if fitted: open) | UNVERIFIED | [LH 7.4]; load [OV 4.1] |
| M-08 | G2 load side, neutral | track strip, neutral | power | 120 AC | 1.25 (150 W) | n/a | both boards off, all track dead | live (K-M if fitted: open) | UNVERIFIED | [LH 7.4]; load [OV 4.1] |
| M-09 | G2 load side, earth | track strip, earth | ground | 120 AC | 0 | n/a | protection lost, not shown | live (K-M if fitted: open) | UNVERIFIED | [LH 7.4]; load [OV 4.1] |
| M-10 | G3 load side, line | machine strip, line | power | 120 AC | about 2.6 (E, 11.2 A at 24 V, 87 %) | n/a | machines rest, hatches open, loop dead | live (K-M if fitted: open) | UNVERIFIED | [LH 7.3, 7.4] |
| M-11 | G3 load side, neutral | machine strip, neutral | power | 120 AC | about 2.6 (E, 11.2 A at 24 V, 87 %) | n/a | machines rest, hatches open, loop dead | live (K-M if fitted: open) | UNVERIFIED | [LH 7.3, 7.4] |
| M-12 | G3 load side, earth | machine strip, earth | ground | 120 AC | 0 | n/a | protection lost, not shown | live (K-M if fitted: open) | UNVERIFIED | [LH 7.3, 7.4] |
| M-13 | G4 load side, line | tool outlet, line | power | 120 AC | tool | n/a | tool off | live | UNVERIFIED | [LH 7.4], D-327 |
| M-14 | G4 load side, neutral | tool outlet, neutral | power | 120 AC | tool | n/a | tool off | live | UNVERIFIED | [LH 7.4], D-327 |
| M-15 | G4 load side, earth | tool outlet, earth | ground | 120 AC | 0 | n/a | tool shell not earthed, not shown | live | UNVERIFIED | [LH 7.4], D-327 |
| M-16 | Electronics strip, line | GST40A12 C14 inlet, line (x4; full x11) | power | 120 AC | 1.0 typ each at 115 V; inrush 35 each | n/a | two nodes dark: full stop | on when plugged in; output after 1 s | C13 cord, 0.82 (18) or more, UNVERIFIED | [GST p.2, p.3]; leakage scaled from 0.75 mA at 240 V |
| M-17 | Electronics strip, neutral | GST40A12 C14 inlet, neutral (x4; full x11) | power | 120 AC | 1.0 typ each at 115 V; inrush 35 each | n/a | two nodes dark: full stop | on when plugged in; output after 1 s | C13 cord, 0.82 (18) or more, UNVERIFIED | [GST p.2, p.3]; leakage scaled from 0.75 mA at 240 V |
| M-18 | Electronics strip, earth | GST40A12 C14 inlet, earth (x4; full x11) | ground | 120 AC | leakage up to about 0.4 mA each (E) | n/a | output still floats, shell not earthed, leakage goes elsewhere | on when plugged in; output after 1 s | C13 cord, 0.82 (18) or more, UNVERIFIED | [GST p.2, p.3]; leakage scaled from 0.75 mA at 240 V |
| M-19 | Electronics strip, line | Pi 27 W supply, line | power | 120 AC | UNVERIFIED | n/a | Pi off: nodes and boards stop trains by rule | on when plugged in | plug-in brick | [PA P-2] (US type A, 2 pins) |
| M-20 | Electronics strip, neutral | Pi 27 W supply, neutral | power | 120 AC | UNVERIFIED | n/a | Pi off: nodes and boards stop trains by rule | on when plugged in | plug-in brick | [PA P-2] (US type A, 2 pins) |
| M-21 | Electronics strip, line | stop loop 24 V supply, line | power | 120 AC | 0.1 (E, 24 V x 0.34 A) | n/a | master stop, all off | on when plugged in; relays wait for RESET | UNVERIFIED (earth pin by type) | [ES 6] |
| M-22 | Electronics strip, neutral | stop loop 24 V supply, neutral | power | 120 AC | 0.1 (E, 24 V x 0.34 A) | n/a | master stop, all off | on when plugged in; relays wait for RESET | UNVERIFIED (earth pin by type) | [ES 6] |
| M-23 | Electronics strip, line | hut 0 9 V supply, line | power | 120 AC | under 0.1 (E) | n/a | status lamps dark | on when plugged in | plug-in brick | [OV 4.1] |
| M-24 | Electronics strip, neutral | hut 0 9 V supply, neutral | power | 120 AC | under 0.1 (E) | n/a | status lamps dark | on when plugged in | plug-in brick | [OV 4.1] |
| M-25 | Electronics strip, line | alarm battery charger, line | power | 120 AC | under 0.1 (5 W) | n/a | battery runs down; who sees it is not said | on when plugged in | UNVERIFIED | [LH 7.4] |
| M-26 | Electronics strip, neutral | alarm battery charger, neutral | power | 120 AC | under 0.1 (5 W) | n/a | battery runs down; who sees it is not said | on when plugged in | UNVERIFIED | [LH 7.4] |
| M-27 | Track strip, line | 15 V brick 1 and 2, line (x2; full x3) | power | 120 AC | 0.63 each at 75 W; inrush UNVERIFIED | n/a | that board off; its tracks dead | on when plugged in | the brick's own cord | [OV 4.1]; prongs not recorded (U-2) |
| M-28 | Track strip, neutral | 15 V brick 1 and 2, neutral (x2; full x3) | power | 120 AC | 0.63 each at 75 W; inrush UNVERIFIED | n/a | that board off; its tracks dead | on when plugged in | the brick's own cord | [OV 4.1]; prongs not recorded (U-2) |
| M-29 | Track strip, earth, if the brick has it | 15 V brick 1 and 2, earth, if the brick has it (x2; full x3) | ground | 120 AC | 0 | n/a | by type of brick | on when plugged in | the brick's own cord | [OV 4.1]; prongs not recorded (U-2) |
| M-30 | Machine strip, line | 24 V machine supply, line (x4) | power | 120 AC | up to 0.7 each (E, 3.0 A machine); inrush UNVERIFIED | n/a | machine rests, brake grips or spring opens | on when plugged in | UNVERIFIED | [LH 7.3] |
| M-31 | Machine strip, neutral | 24 V machine supply, neutral (x4) | power | 120 AC | up to 0.7 each (E, 3.0 A machine); inrush UNVERIFIED | n/a | machine rests, brake grips or spring opens | on when plugged in | UNVERIFIED | [LH 7.3] |
| M-32 | Machine strip, earth, by type | 24 V machine supply, earth, by type (x4) | ground | 120 AC | 0 | n/a | protection lost | on when plugged in | UNVERIFIED | [LH 7.3] |
| M-33 | Machine strip, line | 24 V hatch supply, line (x2) | power | 120 AC | 0.15 each (E) | n/a | hatch opens, loop dead | on when plugged in | UNVERIFIED | [LH 7.3] |
| M-34 | Machine strip, neutral | 24 V hatch supply, neutral (x2) | power | 120 AC | 0.15 each (E) | n/a | hatch opens, loop dead | on when plugged in | UNVERIFIED | [LH 7.3] |
| M-35 | Machine strip, earth, by type | 24 V hatch supply, earth, by type (x2) | ground | 120 AC | 0 | n/a | protection lost | on when plugged in | UNVERIFIED | [LH 7.3] |
| M-36 | Fridge receptacle (own circuit), line | own GFCI, then fridge compressor, line | power | 120 AC | UNVERIFIED | n/a | fridge off, beer warm | live; no stop of ours cuts it | cord of the fridge | [FS P25], [LH 7.4] |
| M-37 | Fridge receptacle (own circuit), neutral | own GFCI, then fridge compressor, neutral | power | 120 AC | UNVERIFIED | n/a | fridge off, beer warm | live; no stop of ours cuts it | cord of the fridge | [FS P25], [LH 7.4] |
| M-38 | Fridge receptacle (own circuit), earth | own GFCI, then fridge compressor, earth | ground | 120 AC | UNVERIFIED | n/a | cabinet not earthed, not shown | live; no stop of ours cuts it | cord of the fridge | [FS P25], [LH 7.4] |
| M-39 | Panel or cupboard metal | earth terminal of the strip | ground | 0 | fault current | n/a | metal can go live, not shown | bonded | UNVERIFIED | [FS 3.1]; not in [LH] |
| M-40 | K-M contact 1 and 2, if kept (see gap G-01) | track strip and machine strip, line | contact | 120 AC | 3.9 (E) | n/a | group dead | open | UNVERIFIED | [FS P5 to P8]; dropped by [ES 3.1] |

### D. Track supplies, 15 V DC

Stop design [ES] cuts here. The oval says these leads are never cut; both cannot hold as written (G-05). K-T relay terminals 23-24, 33-34, 43-44 (closing), 11-12 (rest), coil 0 and 1 are from the maker drawing; which pole serves which board is not written.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| D-01 | 15 V brick 1 (command station), plus (centre contact, to be read on its label) | K-T1 closing pole (23-24 suggested), by a barrel to screw adapter | power | 15 DC | 3.40 | n/a | board off, its track dead | on; K-T open until RESET T | 1.3 (16) | [ES W82, W83]; adapter on no list |
| D-02 | K-T1 pole of supply 1 | K-T2 pole of supply 1 | contact | 15 DC | 3.40 | n/a | board off | open | 1.3 (16) | [ES 3.2]; contact 0.1 ohm max, two in series lose up to 0.2 x I [G7] |
| D-03 | K-T2 pole of supply 1 | J201 centre pin (net v_conn) of board 1 (command station) | power | 15 DC | 3.40 | n/a | board off | open | 1.3 (16) and a barrel plug lead | [ES 6]; jack 5 A, 24 V [PA P-10] |
| D-04 | 15 V brick 1 (command station), minus | J201 sleeve (GND) of board 1 (command station) | ground | 0 | 3.40 | n/a | board off | joined all the time (only plus is switched) | 1.3 (16) | [ES 3.2]; floats, meter it (U-2) |
| D-05 | 15 V brick 2 (booster), plus (centre contact, to be read on its label) | K-T1 closing pole (33-34 suggested), by a barrel to screw adapter | power | 15 DC | 4.15 | n/a | board off, its track dead | on; K-T open until RESET T | 1.3 (16) | [ES W82, W83]; adapter on no list |
| D-06 | K-T1 pole of supply 2 | K-T2 pole of supply 2 | contact | 15 DC | 4.15 | n/a | board off | open | 1.3 (16) | [ES 3.2]; contact 0.1 ohm max, two in series lose up to 0.2 x I [G7] |
| D-07 | K-T2 pole of supply 2 | J201 centre pin (net v_conn) of board 2 (booster) | power | 15 DC | 4.15 | n/a | board off | open | 1.3 (16) and a barrel plug lead | [ES 6]; jack 5 A, 24 V [PA P-10] |
| D-08 | 15 V brick 2 (booster), minus | J201 sleeve (GND) of board 2 (booster) | ground | 0 | 4.15 | n/a | board off | joined all the time (only plus is switched) | 1.3 (16) | [ES 3.2]; floats, meter it (U-2) |
| D-09 | Loop supply 24 V, through SR-T contact 1 | K-T1 coil, terminal 0 or 1 | contact | 24 DC | 0.015 | n/a | both boards off | relay at rest | 0.82 (18) | [ES 3.2, W81]; polarity for a type without indicator not seen |
| D-10 | K-T1 coil, other terminal | loop supply 0 V | ground | 0 | 0.015 | n/a | both boards off | at rest | 0.82 (18) | [ES 3.2] |
| D-11 | Loop supply 24 V, through SR-T contact 2 | K-T2 coil | contact | 24 DC | 0.015 | n/a | both boards off | at rest | 0.82 (18) | [ES 3.2] |
| D-12 | K-T2 coil, other terminal | loop supply 0 V | ground | 0 | 0.015 | n/a | both boards off | at rest | 0.82 (18) | [ES 3.2] |
| D-13 | RESET T button | K-T1 rest contact 11-12 | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2, W86b] |
| D-14 | K-T1 rest contact 11-12 | K-T2 rest contact 11-12 | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2] |
| D-15 | K-T2 rest contact 11-12 | SR-T start input | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2] |
| D-16 | 15 V brick 1, plus, ahead of K-T | 100 ohm, then K-V1 coil | power | 15 DC | 0.03 | n/a | SR-T drops: all track dead | pulled in when the brick is on | 0.33 (22) | [ES 3.2, W90]; relay not chosen |
| D-17 | K-V1 coil, other side | 15 V brick 1, minus | ground | 0 | 0.03 | n/a | all track dead | as above | 0.33 (22) | [ES W90] |
| D-18 | 15 V brick 2, plus, ahead of K-T | 100 ohm, then K-V2 coil | power | 15 DC | 0.03 | n/a | SR-T drops: all track dead | pulled in when the brick is on | 0.33 (22) | [ES 3.2, W90]; relay not chosen |
| D-19 | K-V2 coil, other side | 15 V brick 2, minus | ground | 0 | 0.03 | n/a | all track dead | as above | 0.33 (22) | [ES W90] |
| D-20 | SR-M contact 3 (channel 1) | K4a third closing pole | contact | 24 DC, loop supply | 0.05 | n/a | all track dead | open | 0.33 (22) | [ES 3.2, W89] |
| D-21 | K4a third closing pole | K-V1 contact 1 | contact | 24 DC | 0.05 | n/a | all track dead | open | 0.33 (22) | [ES 3.2, W89] |
| D-22 | K-V1 contact 1 | K-V2 contact 1 | contact | 24 DC | 0.05 | n/a | all track dead | closed with 15 V on | 0.33 (22) | [ES 3.2, W89] |
| D-23 | K-V2 contact 1 | EST contact 1, then SR-T channel 1 input | contact | 24 DC | 0.05 | n/a | all track dead | as above | 0.33 (22) | [ES 3.2, W85, W89] |
| D-24 | SR-M contact 4 (channel 2) | K4b third closing pole | contact | 24 DC, loop supply | 0.05 | n/a | all track dead | open | 0.33 (22) | [ES 3.2, W89] |
| D-25 | K4b third closing pole | K-V1 contact 2 | contact | 24 DC | 0.05 | n/a | all track dead | open | 0.33 (22) | [ES 3.2, W89] |
| D-26 | K-V1 contact 2 | K-V2 contact 2 | contact | 24 DC | 0.05 | n/a | all track dead | closed with 15 V on | 0.33 (22) | [ES 3.2, W89] |
| D-27 | K-V2 contact 2 | EST contact 2, then SR-T channel 2 input | contact | 24 DC | 0.05 | n/a | all track dead | as above | 0.33 (22) | [ES 3.2, W85, W89] |
| D-28 | 15 V brick 3, plus | J201 of the third board, through the spare third poles of K-T1 and K-T2 (full only) | power | 15 DC | 4.15 (E) | n/a | swapping sections dead | open | 1.3 (16) | not drawn anywhere; [FC 7] |
| D-29 | 15 V brick 3, minus | J201 sleeve of the third board (full only) | ground | 0 | 4.15 (E) | n/a | swapping sections dead | joined | 1.3 (16) | not drawn anywhere |

### B. Command station and booster: every used pin and connector

"x2" = the same on both boards. Board-internal rows are printed tracks, given because the reset state of the track rests on them. ESP32 levels: output high 2.64 V min [PA, maker table 15]; output low 0.33 V max and input limits 0.83 / 2.48 V are from memory: UNVERIFIED.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| B-01 | ESP32 IO25 (nSleepa), track A power (x2) | U102 pin 3 nSLEEP | logic | 3.3 | under 0.1 mA | out 2.64 min / 0.33 max against in 1.5 / 0.8: fits | track A off | pull-down 100 kohm on the board: output not driven | board track | [KC], [CS MotorDrivers.h], [DRV] |
| B-02 | ESP32 IO14 (en/in1a), track A brake, inverted (x2) | U102 pin 1 EN/IN1 | logic | 3.3 | under 0.1 mA | out 2.64 min / 0.33 max against in 1.5 / 0.8: fits | both outputs low: rails shorted together by the driver, no DCC | pull-down in the driver | board track | [KC] net names for A; B by symmetry, derived |
| B-03 | ESP32 IO0 (ph/in2a), track A DCC signal (x2) | U102 pin 2 PH/IN2 | logic | 3.3 | under 0.1 mA | out 2.64 min / 0.33 max against in 1.5 / 0.8: fits | steady DC on the track while power is on | boot strap pin; may move at boot, driver asleep then | board track | [KC], [CS]; boot behaviour from memory, UNVERIFIED |
| B-04 | U102 pin 6 IPROPI, track A current (x2) | ESP32 IO34 (sen_a), by a resistor net | analog | 0 to 3.3 | under 5 mA (E) | factor 2.23 mA per step [CS]; checked on the board only by test | firmware reads 0 A: no soft trip, hardware trip only | 0 V | board track | [CS], [KC] |
| B-05 | U102 pin 4 nFAULT, track A (x2) | ESP32 IO19 (fault_n_a) | logic | 3.3 | under 1 mA | open drain with pull-up to 3.3 V | fault not seen; soft trip by current remains | high | board track | [KC], [CS] |
| B-06 | ESP32 IO27, track B power (x2) | U101 pin 3 nSLEEP | logic | 3.3 | under 0.1 mA | out 2.64 min / 0.33 max against in 1.5 / 0.8: fits | track B off | pull-down 100 kohm on the board: output not driven | board track | [KC], [CS MotorDrivers.h], [DRV] |
| B-07 | ESP32 IO2, track B brake, inverted (x2) | U101 pin 1 EN/IN1 | logic | 3.3 | under 0.1 mA | out 2.64 min / 0.33 max against in 1.5 / 0.8: fits | both outputs low: rails shorted together by the driver, no DCC | pull-down in the driver | board track | [KC] net names for A; B by symmetry, derived |
| B-08 | ESP32 IO15, track B DCC signal (x2) | U101 pin 2 PH/IN2 | logic | 3.3 | under 0.1 mA | out 2.64 min / 0.33 max against in 1.5 / 0.8: fits | steady DC on the track while power is on | boot strap pin; may move at boot, driver asleep then | board track | [KC], [CS]; boot behaviour from memory, UNVERIFIED |
| B-09 | U101 pin 6 IPROPI, track B current (x2) | ESP32 IO35, by a resistor net | analog | 0 to 3.3 | under 5 mA (E) | factor 2.23 mA per step [CS]; checked on the board only by test | firmware reads 0 A: no soft trip, hardware trip only | 0 V | board track | [CS], [KC] |
| B-10 | U101 pin 4 nFAULT, track B (x2) | ESP32 IO23 | logic | 3.3 | under 1 mA | open drain with pull-up to 3.3 V | fault not seen; soft trip by current remains | high | board track | [KC], [CS] |
| B-11 | Board plug J101 pin 1 (out1a), command station | terminal strip TS-MAIN, red | track | DCC +/-15 | 3.0 (planned trip) | n/a | main dead: huts see it | not driven | 1.3 (16) | [OV 6.1], [LH W1]; plug 8 A, 16 AWG max [PX] |
| B-12 | Board plug J101 pin 2 (out2a), command station | terminal strip TS-MAIN, black | track | DCC +/-15 | 3.0 | n/a | main dead | not driven | 1.3 (16) | as above |
| B-13 | Board plug J103 pin 1 (out1b), command station | TS-PROG red | track | DCC +/-15 | 0.25 trip | n/a | no programming | not driven; off after power-up | 0.52 (20) | [OV 6.1], [CS MotorDriver.h] 250 mA |
| B-14 | Board plug J103 pin 2 (out2b), command station | TS-PROG black | track | DCC +/-15 | 0.25 | n/a | no programming | not driven | 0.52 (20) | as above |
| B-15 | Board plug J101 pin 1, booster | strip of district 2, red | track | DCC +/-15 | 2.0 (planned trip) | n/a | district dead | not driven; off until RailSync and the script | 1.3 (16) | [FS 3.3], [OV 6.2]; no Phase 1 use written (G-04) |
| B-16 | Board plug J101 pin 2, booster | strip of district 2, black | track | DCC +/-15 | 2.0 | n/a | district dead | not driven | 1.3 (16) | as above |
| B-17 | Board plug J103 pin 1, booster | strip of district 3, red | track | DCC +/-15 | 2.0 | n/a | district dead | not driven | 1.3 (16) | as above |
| B-18 | Board plug J103 pin 2, booster | strip of district 3, black | track | DCC +/-15 | 2.0 | n/a | district dead | not driven | 1.3 (16) | as above |
| B-19 | J110 pins 1 and 2, command station | nothing: plug left empty (2 pins) | data | n/a | 0 | n/a | n/a | open | none | [OV 6.1] |
| B-20 | TS-MAIN red, ahead of every relay | 1.8 kohm resistor | data | DCC +/-15 | 0.0052 | n/a | booster loses RailSync: off after 100 ms | no signal | resistor lead | [OV 4.6, 6.1]. The place "ahead of K4" is my reading: no file says it (G-03) |
| B-21 | 1.8 kohm resistor | booster J110 pin 2 (Booster-D, through R115 to the LED) | data | DCC +/-15 | 0.0048 | LED 4.8 mA against 2 to 6 recommended, 1.3 threshold [TLP] | booster off after 100 ms | no signal: booster off | 0.33 (22) twisted, under 0.5 m | [OV L8], [PA P-11]; record the colour |
| B-22 | TS-MAIN black | booster J110 pin 1 (Booster-C) | data | DCC +/-15 | 0.0052 | n/a | booster off after 100 ms | no signal | 0.33 (22) twisted | [OV L8] |
| B-23 | Booster U104 TLP2361 output | booster ESP32 IO32 (BOOSTER_INPUT) | logic | 3.3 | under 3.2 mA | low 0.4 max; high near 3.3 | output copies a dead level: steady DC until firmware switches off (100 ms) | high | board track | [TLP], [CS] |
| B-24 | Isolator 1 USB-A, D+ | command station J114 D+ | data | 3.3 | signal | USB full speed | no commands: trains stopped by the watchdog | idle | USB lead | [OV L1]; twisted pair |
| B-25 | Isolator 1 USB-A, D- | command station J114 D- | data | 3.3 | signal | USB full speed | as D+ | idle | USB lead | [OV L1] |
| B-26 | Isolator 1 USB-A, GND | command station J114 GND and shell | ground | 0 | signal | n/a | link fails | joined | USB lead | [OV L1]; this 0 V is T1, not the Pi |
| B-27 | Isolator 1 USB-A, 5 V (VBUS) | command station J114 VBUS: must be cut in the lead | power | 5 open | 0 | n/a | intended open. If present the board stays awake with stored speeds when 15 V is cut | open | no wire | [ES W88], [PA PA-1]; lead on no order (G-10) |
| B-28 | Booster J114 USB-C | nothing in service (bench PC only) | data | n/a | 0 | n/a | n/a | open | none | [OV 6.2] |
| B-29 | CH340C on the board, TXD through 470 ohm (x2) | ESP32 IO3 RXD | data | 3.3 | under 7 mA | CH340C output against ESP32: UNVERIFIED | no commands | high | board track | [PA pins drawing]; [KC] R120, R121 |
| B-30 | ESP32 IO1 TXD through 470 ohm (x2) | CH340C RXD | data | 3.3 | under 7 mA | UNVERIFIED | no replies: Pi stops the run | high | board track | as above |
| B-31 | CH340C DTR and RTS, through Q101 (x2) | ESP32 EN and IO0 | logic | 3.3 | under 1 mA | UNVERIFIED | no remote reset | a port open or close can restart the board: which way is not read (U-49) | board track | [KC] Q101 UMH3N |
| B-32 | ESP32 IO33 (x2) | blue lamp through 3.3 kohm | logic | 3.3 | 1 mA | n/a | lamp dark | dark | board track | [PA pins drawing] |
| B-33 | Board J111 pin 1 (GND) | small display from the kit, GND | ground | 3.3 | display UNVERIFIED | n/a | display dark | display dark | display plug | [DX], [PA] |
| B-34 | Board J111 pin 2 (3.3 V) | small display from the kit, 3.3 V | power | 3.3 | display UNVERIFIED | n/a | display dark | display dark | display plug | [DX], [PA] |
| B-35 | Board J111 pin 3 (SCL, IO22) | small display from the kit, SCL, IO22 | data | 3.3 | signal | 5.1 kohm pull-up on the board | display dark | display dark | display plug | [DX], [PA] |
| B-36 | Board J111 pin 4 (SDA, IO21) | small display from the kit, SDA, IO21 | data | 3.3 | signal | 5.1 kohm pull-up on the board | display dark | display dark | display plug | [DX], [PA] |
| B-37 | J105, J106, J107, J108, J112, J113 (x2) | nothing: all empty | n/a | 3.3 | 0 | n/a | n/a | open | none | [OV 6.1]. A shield on them would use every free pin [PA P-12] |

### T. Track feed, Phase 1 (Windermere Line, one loop)

Red = the rail the detectors watch (D-213). Lengths (E).

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | TS-MAIN red (or the board plug tail) | K4a closing pole red (terminals 43-44 suggested, 6-pole type) | track | DCC +/-15 | 2.0 or 3.0 (not decided) | n/a | whole loop dead | open: loop dead | 1.3 (16) | [LH W1]; closing poles of the 3A3B are 43-44, 53-54, 63-64 on the maker drawing, which is which is not written |
| T-02 | K4a pole red | K4b pole red | contact | DCC +/-15 | 2.0 or 3.0 | n/a | loop dead | open | 1.3 (16) | [LH 4.1]; 0.1 ohm max per contact |
| T-03 | K4b pole red | loop bus, red | track | DCC +/-15 | 2.0 or 3.0 | n/a | loop dead | dead | 2.1 (14), 10 m to the far point | [LH W2]; 0.50 V at 3 A one way and back |
| T-04 | TS-MAIN black (or the board plug tail) | K4a closing pole black (terminals 53-54 suggested, 6-pole type) | track | DCC +/-15 | 2.0 or 3.0 (not decided) | n/a | whole loop dead | open: loop dead | 1.3 (16) | [LH W1]; closing poles of the 3A3B are 43-44, 53-54, 63-64 on the maker drawing, which is which is not written |
| T-05 | K4a pole black | K4b pole black | contact | DCC +/-15 | 2.0 or 3.0 | n/a | loop dead | open | 1.3 (16) | [LH 4.1]; 0.1 ohm max per contact |
| T-06 | K4b pole black | loop bus, black | track | DCC +/-15 | 2.0 or 3.0 | n/a | loop dead | dead | 2.1 (14), 10 m to the far point | [LH W2]; 0.50 V at 3 A one way and back |
| T-07 | Loop bus red | BD20 hole of each plain block (x3 to 5) | track | DCC +/-15 | trip | n/a | that block dead: reads empty | dead | 1.3 (16) | not listed in [LH]; first check item 14 (G-08) |
| T-08 | BD20 hole, red out | detected sub-bus red of the block (x3 to 5) | track | DCC +/-15 | trip | n/a | block dead, reads empty | dead | 1.3 (16), length of the block | not listed; D-213 |
| T-09 | Loop bus black | common black of the block (x3 to 5) | track | DCC +/-15 | trip | n/a | block dead, reads empty | dead | 1.3 (16) | not listed |
| T-10 | Detected sub-bus red | red rail, feeder every 1.5 m (about 11 for the loop) | track | DCC +/-15 | trip | n/a | next feeder carries on; not seen | dead | 0.52 (20), under 0.3 m | D-566; [FS 3.4] |
| T-11 | Sub-bus black | black rail, feeder every 1.5 m (about 11) | track | DCC +/-15 | trip | n/a | next feeder carries on; not seen | dead | 0.52 (20) | as above |
| T-12 | Loop bus red at A and at B (x2 places) | K-R1 pole red (43-44 suggested) | track | DCC +/-15 | trip | n/a | lift section dead: LOOP DEAD | open: dead | 1.3 (16), 2 m | [LH W3] |
| T-13 | K-R1 pole red (x2) | K-R2 pole red | contact | DCC +/-15 | trip | n/a | section dead | open | 1.3 (16) | [LH 4.1] |
| T-14 | Loop bus black at A and at B (x2 places) | K-R1 pole black (53-54 suggested) | track | DCC +/-15 | trip | n/a | lift section dead: LOOP DEAD | open: dead | 1.3 (16), 2 m | [LH W3] |
| T-15 | K-R1 pole black (x2) | K-R2 pole black | contact | DCC +/-15 | trip | n/a | section dead | open | 1.3 (16) | [LH 4.1] |
| T-16 | K-R2 pole red (x2) | BD20 hole, one turn or more | track | DCC +/-15 | trip | n/a | section dead | dead | 1.3 (16) | [LH 4.1], order: relays, tap 2, BD20 |
| T-17 | BD20 hole, red out (x2) | red rail of the dead section | track | DCC +/-15 | trip | n/a | section dead | dead | 1.3 (16) then 0.52 (20) feeders | [LH W3] |
| T-18 | K-R2 pole black (x2) | black rail of the dead section | track | DCC +/-15 | trip | n/a | section dead | dead | 1.3 (16) then 0.52 (20) | [LH W3] |
| T-19 | Rail gap, red rail, at every block, lift section, hatch cut and unfed leg | none: both rails cut, opposite each other | track | 0 to 30 across | 0 | n/a | a bridged gap joins two sections: false readings, or a train fed on "dead" rail | cut | none | D-214, [LH 4.4]; Phase 1 feeds across the hatch cuts |
| T-20 | Rail gap, black rail, at every block, lift section, hatch cut and unfed leg | none: both rails cut, opposite each other | track | 0 to 30 across | 0 | n/a | a bridged gap joins two sections: false readings, or a train fed on "dead" rail | cut | none | D-214, [LH 4.4]; Phase 1 feeds across the hatch cuts |
| T-21 | TS-PROG red | programming track rail 1 | track | DCC +/-15 | 0.25 | n/a | no programming | dead | 0.52 (20), 1 m | [FS P14] |
| T-22 | TS-PROG black | programming track rail 2 | track | DCC +/-15 | 0.25 | n/a | no programming | dead | 0.52 (20) | [FS P14] |
| T-23 | Red stock rail of each turnout with a hut (x2; full x16) | K-RT rest contact (frog = red when straight) | track | DCC +/-15 | trip | n/a | frog dead one way: engine may stall | frog off until D8 and points proven | 0.82 (18) | [OV 6.4]; also in the hut table |
| T-24 | Black stock rail (x2; full x16) | K-RT working contact | track | DCC +/-15 | trip | n/a | frog dead one way | off | 0.82 (18) | [OV 6.4] |
| T-25 | K-RT common | K-FE working contact (on the board) | track | DCC +/-15 | trip | n/a | frog dead | open | 0.82 (18) | [OV 6.4] |
| T-26 | K-FE common (x2; full x16) | frog | track | DCC +/-15 | trip | n/a | frog dead | open | 0.82 (18) | [OV 6.4]; relay 16 A, 30 V DC |
| T-27 | Frog of the 4 turnouts laid but not in use | nothing written | track | n/a | 0 | n/a | dead frog; loco may stall if such a turnout lies in the running loop | not fed | none | D-739; gap G-09 |

### P. DCC taps from the track to the nodes (track side)

Four wires with parts per tap. Node side of the optocoupler belongs to the hut table; its output level is given once here.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| P-01 | Main red ahead of K4a, one per node (x6: A 119, B 120, hatches 117, 118, two huts; full x20) | 32 mA fuse, then 510 ohm, in the cupboard | track | DCC +/-15 | 0.014 | n/a | node hears no command: DISTRICT DEAD, its signals stop | dead | leads in the holder | [LH W4], [OV 6b, 6d] |
| P-02 | 510 ohm, red leg (x6) | node DCC-A plug pin 1, 6N137 anode | data | DCC +/-15 | 0.014 | LED 13.3 mA: needs 5, limit 15 or 20 by maker | as above | dead | 0.33 (22) twisted, 4 to 12 m | [LH W4]; the oval allowed under 0.5 m |
| P-03 | Main black ahead of K4a (x6) | 510 ohm in the cupboard | track | DCC +/-15 | 0.014 | n/a | as above | dead | resistor lead | [LH W4] |
| P-04 | 510 ohm, black leg (x6) | node DCC-A plug pin 2, 6N137 cathode | data | DCC +/-15 | 0.014 | n/a | as above | dead | 0.33 (22) twisted | [LH W4] |
| P-05 | Red behind K-R2 (A, B), behind K4b (17, 18), or the neighbour district (huts) (x4 to 6) | 510 ohm (fuse: required by [OV], absent in [LH]) | track | DCC +/-15 | 0.014 | n/a | node reports not live: signals stop | dead | resistor lead | [LH W5]; gap G-11 |
| P-06 | 510 ohm, red leg (x4 to 6) | node DCC-B plug pin 1 | data | DCC +/-15 | 0.014 | as tap 1 | not live | dead | 0.33 (22) twisted, 0.5 m | [LH W5] |
| P-07 | Black behind the same relay (x4 to 6) | 510 ohm | track | DCC +/-15 | 0.014 | n/a | not live | dead | resistor lead | [LH W5] |
| P-08 | 510 ohm, black leg (x4 to 6) | node DCC-B plug pin 2 | data | DCC +/-15 | 0.014 | n/a | not live | dead | 0.33 (22) twisted | [LH W5] |
| P-09 | 6N137 no. 1 output, 1 kohm to 5 V | Mega D3 | logic | 5 | 5 mA | low 0.6 max against 1.5; high 5 against 3.0 (Mega limits 0.3 and 0.6 of 5 V, from memory) | reads as no DCC | high (idle) | on the board | [OV 6.3]; optocoupler part file |
| P-10 | 6N137 no. 2 output, 1 kohm to 5 V | Mega A12 | logic | 5 | 5 mA | as above | reads as no DCC | high | on the board | [OV 6.3] |

### O. Occupancy detectors, logic side

One set of wires for each BD20 (x5 to 7 in Phase 1; 16 and more in full).

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| O-01 | BD20 terminal 1 (GND) | node 0 V, plug pin 1 | ground | 0 | 0.02 | n/a | LOGIC cannot pull down: reads empty; the loop-back test then fails and gives occupied | joined | 0.20 (24), 0.5 to 1.1 m | [BD], [LH W13], [OV L13] |
| O-02 | BD20 terminal 2 (LOGIC) | Mega D32 (or D33), 10 kohm to 5 V, 0.47 uF | logic | 5 | 0.0005 | low 0.7 at the trip point against 1.5; high 5 against 3.0 | reads empty until the loop-back test (gives occupied) | pull-up on the board: reads empty until the program runs | 0.20 (24) | [BD p.2, table 2]; Mega limits from memory |
| O-03 | Node 5 V through a 0.5 A resettable fuse | BD20 terminal 4 (V+) | power | 5 (5 to 12 allowed) | under 0.05 (E), not published | n/a | block light 1 dark; LOGIC does not need it by the manual | on | 0.20 (24) | [BD p.3], [OV 4.3] |
| O-04 | BD20 terminal 4 | block light 1, through 470 ohm | power | 5 | 0.007 (E) | n/a | light dark | dark | UNVERIFIED | facts/block-lights.md; terminal 4 to light to 3 |
| O-05 | Block light 1 | BD20 terminal 3 (RELAY, 150 mA max) | power | 5 | 0.007 (E) | n/a | light dark | dark | UNVERIFIED | [BD p.3] |
| O-06 | Mega D11 (or D12), 330 ohm | four turns of 30 AWG through the BD20 hole | logic | 5 pulses | 0.015 peak | out 4.2 min at 20 mA; drives a wire, not an input | test fails: occupied | low, no pulses | 0.05 (30) in the hole, 0.20 (24) in the lead | [OV L13]; D-378 |
| O-07 | Loop-back wire end | BD20 terminal 1 (0 V) | ground | 0 | 0.015 | n/a | test fails: occupied | joined | 0.05 (30) | [OV L13] |
| O-08 | Track feeder of the block | through the BD20 hole: 1 turn by [OV], 4 turns by the wheelset plan | track | DCC +/-15 | trip | n/a | see T group | n/a | 1.3 (16) or 0.52 (20) | gap G-13 |

### N. 12 V supplies to the nodes

GST40A12: centre contact plus, sleeve minus; output floats [GST].

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| N-01 | GST40A12, huts supply, centre (+) | barrel adapter, 2 A fuse, C5 plug pin + of turnout huts (x2; full x16) | power | 12 DC | 1.34 | n/a | node dark: its blocks read occupied, full stop; rails there die | up 1 s after mains | 0.82 (18), to 12 m | [LH W6 to W8]; arms [AR 5] |
| N-02 | GST40A12, huts supply, sleeve (-) | C5 plug pin - of turnout huts (x2; full x16) | ground | 0 | 1.34 | n/a | node dark | up 1 s after mains | 0.82 (18) | [LH W6 to W8]; pin number of plus not written |
| N-03 | GST40A12, hatch supply, centre (+) | barrel adapter, 2 A fuse, C5 plug pin + of hatch nodes 17, 18 (x2) | power | 12 DC | 0.6 | n/a | node dark: its blocks read occupied, full stop; rails there die | up 1 s after mains | 0.82 (18), 4 to 7 m | [LH W6 to W8]; arms [AR 5] |
| N-04 | GST40A12, hatch supply, sleeve (-) | C5 plug pin - of hatch nodes 17, 18 (x2) | ground | 0 | 0.6 | n/a | node dark | up 1 s after mains | 0.82 (18) | [LH W6 to W8]; pin number of plus not written |
| N-05 | GST40A12, zone A supply, centre (+) | barrel adapter, 2 A fuse, C5 plug pin + of zone node A (with arms) | power | 12 DC | 0.75 steady, 1.7 worst (E) | n/a | node dark: its blocks read occupied, full stop; rails there die | up 1 s after mains | 0.82 (18), 4 to 7 m | [LH W6 to W8]; arms [AR 5] |
| N-06 | GST40A12, zone A supply, sleeve (-) | C5 plug pin - of zone node A (with arms) | ground | 0 | 0.75 steady, 1.7 worst (E) | n/a | node dark | up 1 s after mains | 0.82 (18) | [LH W6 to W8]; pin number of plus not written |
| N-07 | GST40A12, zone B supply, centre (+) | barrel adapter, 2 A fuse, C5 plug pin + of zone node B (with arms) | power | 12 DC | 0.75 steady, 1.7 worst (E) | n/a | node dark: its blocks read occupied, full stop; rails there die | up 1 s after mains | 0.82 (18), 4 to 7 m | [LH W6 to W8]; arms [AR 5] |
| N-08 | GST40A12, zone B supply, sleeve (-) | C5 plug pin - of zone node B (with arms) | ground | 0 | 0.75 steady, 1.7 worst (E) | n/a | node dark | up 1 s after mains | 0.82 (18) | [LH W6 to W8]; pin number of plus not written |
| N-09 | NODE POWER switch for maintenance | 12 V feeds of all nodes | contact | 120 AC or 12 DC, not written | 4 supplies | n/a | nodes dark | by hand | UNVERIFIED | [FS 3.1]; missing in [LH] |

### V. 24 V supplies to machines and hatches

Up to the terminal block at the machine; behind it the lift table applies.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| V-01 | 24 V supply fridge, plus | 4 A fuse, then K-S1a pole | power | 24 DC | 2.0 | n/a | machine dead, brake grips | on; K-S open until RESET M | 1.3 (16) | [ES 3.2, W84] |
| V-02 | K-S1a pole (fridge) | K-S2a pole | contact | 24 DC | 2.0 | n/a | machine dead, brake grips | open | 1.3 (16) | [ES 3.2]; 6 A resistive, 1 A inductive at 24 V DC [G7] |
| V-03 | K-S2a pole (fridge) | terminal block of fridge, plus | power | 24 DC | 2.0 | n/a | machine dead, brake grips | dead until RESET M | 1.3 (16), 4 to 8 m | [LH W17, W30] |
| V-04 | Terminal block of fridge, minus | 24 V supply fridge, minus | ground | 0 | 2.0 | n/a | machine dead, brake grips | joined | 1.3 (16) | [LH W17, W30]; hatch minus passes one pole of its stop button |
| V-05 | 24 V supply track lift, plus | 4 A fuse, then K-S1a pole | power | 24 DC | 3.0 | n/a | machine dead, brake grips | on; K-S open until RESET M | 1.3 (16) | [ES 3.2, W84] |
| V-06 | K-S1a pole (track lift) | K-S2a pole | contact | 24 DC | 3.0 | n/a | machine dead, brake grips | open | 1.3 (16) | [ES 3.2]; 6 A resistive, 1 A inductive at 24 V DC [G7] |
| V-07 | K-S2a pole (track lift) | terminal block of track lift, plus | power | 24 DC | 3.0 | n/a | machine dead, brake grips | dead until RESET M | 1.3 (16), 4 to 8 m | [LH W17, W30] |
| V-08 | Terminal block of track lift, minus | 24 V supply track lift, minus | ground | 0 | 3.0 | n/a | machine dead, brake grips | joined | 1.3 (16) | [LH W17, W30]; hatch minus passes one pole of its stop button |
| V-09 | 24 V supply unloader, plus | 4 A fuse, then K-S1b pole | power | 24 DC | 1.6 | n/a | plates spring open | on; K-S open until RESET M | 1.3 (16) | [ES 3.2, W84] |
| V-10 | K-S1b pole (unloader) | K-S2b pole | contact | 24 DC | 1.6 | n/a | plates spring open | open | 1.3 (16) | [ES 3.2]; 6 A resistive, 1 A inductive at 24 V DC [G7] |
| V-11 | K-S2b pole (unloader) | terminal block of unloader, plus | power | 24 DC | 1.6 | n/a | plates spring open | dead until RESET M | 1.3 (16), 4 to 8 m | [LH W17, W30] |
| V-12 | Terminal block of unloader, minus | 24 V supply unloader, minus | ground | 0 | 1.6 | n/a | plates spring open | joined | 1.3 (16) | [LH W17, W30]; hatch minus passes one pole of its stop button |
| V-13 | 24 V supply wall lift, plus | 4 A fuse, then K-S1b pole | power | 24 DC | 2.2 | n/a | machine dead, brake grips | on; K-S open until RESET M | 1.3 (16) | [ES 3.2, W84] |
| V-14 | K-S1b pole (wall lift) | K-S2b pole | contact | 24 DC | 2.2 | n/a | machine dead, brake grips | open | 1.3 (16) | [ES 3.2]; 6 A resistive, 1 A inductive at 24 V DC [G7] |
| V-15 | K-S2b pole (wall lift) | terminal block of wall lift, plus | power | 24 DC | 2.2 | n/a | machine dead, brake grips | dead until RESET M | 1.3 (16), 4 to 8 m | [LH W17, W30] |
| V-16 | Terminal block of wall lift, minus | 24 V supply wall lift, minus | ground | 0 | 2.2 | n/a | machine dead, brake grips | joined | 1.3 (16) | [LH W17, W30]; hatch minus passes one pole of its stop button |
| V-17 | 24 V supply hatch 1, plus | 1 A fuse, then K-S1a pole | power | 24 DC | 0.6 | n/a | hatch opens, loop dead | on; K-S open until RESET M | 1.3 (16) | [ES 3.2, W84] |
| V-18 | K-S1a pole (hatch 1) | K-S2a pole | contact | 24 DC | 0.6 | n/a | hatch opens, loop dead | open | 1.3 (16) | [ES 3.2]; 6 A resistive, 1 A inductive at 24 V DC [G7] |
| V-19 | K-S2a pole (hatch 1) | terminal block of hatch 1, plus | power | 24 DC | 0.6 | n/a | hatch opens, loop dead | dead until RESET M | 0.82 (18), 12 m there and back | [LH W17, W30] |
| V-20 | Terminal block of hatch 1, minus | 24 V supply hatch 1, minus | ground | 0 | 0.6 | n/a | hatch opens, loop dead | joined | 0.82 (18) | [LH W17, W30]; hatch minus passes one pole of its stop button |
| V-21 | 24 V supply hatch 2, plus | 1 A fuse, then K-S1b pole | power | 24 DC | 0.6 | n/a | hatch opens, loop dead | on; K-S open until RESET M | 1.3 (16) | [ES 3.2, W84] |
| V-22 | K-S1b pole (hatch 2) | K-S2b pole | contact | 24 DC | 0.6 | n/a | hatch opens, loop dead | open | 1.3 (16) | [ES 3.2]; 6 A resistive, 1 A inductive at 24 V DC [G7] |
| V-23 | K-S2b pole (hatch 2) | terminal block of hatch 2, plus | power | 24 DC | 0.6 | n/a | hatch opens, loop dead | dead until RESET M | 0.82 (18), 12 m there and back | [LH W17, W30] |
| V-24 | Terminal block of hatch 2, minus | 24 V supply hatch 2, minus | ground | 0 | 0.6 | n/a | hatch opens, loop dead | joined | 0.82 (18) | [LH W17, W30]; hatch minus passes one pole of its stop button |
| V-25 | Loop supply 24 V through SR-M contact 1 | K-S1a coil, terminal 0 or 1 | contact | 24 DC | 0.015 | n/a | dead: fridge, track lift, hatch 1 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-26 | K-S1a coil, other terminal | loop supply 0 V | ground | 0 | 0.015 | n/a | dead: fridge, track lift, hatch 1 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-27 | Loop supply 24 V through SR-M contact 1 | K-S1b coil, terminal 0 or 1 | contact | 24 DC | 0.015 | n/a | dead: unloader, wall lift, hatch 2 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-28 | K-S1b coil, other terminal | loop supply 0 V | ground | 0 | 0.015 | n/a | dead: unloader, wall lift, hatch 2 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-29 | Loop supply 24 V through SR-M contact 2 | K-S2a coil, terminal 0 or 1 | contact | 24 DC | 0.015 | n/a | dead: fridge, track lift, hatch 1 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-30 | K-S2a coil, other terminal | loop supply 0 V | ground | 0 | 0.015 | n/a | dead: fridge, track lift, hatch 1 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-31 | Loop supply 24 V through SR-M contact 2 | K-S2b coil, terminal 0 or 1 | contact | 24 DC | 0.015 | n/a | dead: unloader, wall lift, hatch 2 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-32 | K-S2b coil, other terminal | loop supply 0 V | ground | 0 | 0.015 | n/a | dead: unloader, wall lift, hatch 2 | at rest | 0.82 (18) | [ES 3.2, W81] |
| V-33 | RESET M button | K-S1a rest contact 11-12 | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2, W86a] |
| V-34 | K-S1a rest contact | K-S1b rest contact | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2] |
| V-35 | K-S1b rest contact | K-S2a rest contact | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2] |
| V-36 | K-S2a rest contact | K-S2b rest contact | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2] |
| V-37 | K-S2b rest contact | SR-M start input | contact | 24 DC | under 0.05 | n/a | RESET refused | closed | 0.33 (22) | [ES 3.2] |
| V-38 | Terminal block plus of each machine (x4; hatches not said) | 100 uF 50 V, other lead to the block minus | power | 24 DC | surge | n/a | input may swing past the 38 V limit of the machine board at RESET M; not seen | charges at RESET M | its own leads | [ES 3.2]; part not chosen |
| V-39 | Terminal block plus of each machine (x4; hatches not said) | clamp below 38 V, other lead to the block minus | power | 24 DC | surge | n/a | as above | blocks | its own leads | [ES 3.2]; part not chosen |
| V-40 | Loop supply plus, 1 A fuse | SR-M, SR-T supply terminals | power | 24 DC | 0.34 (E) | n/a | as a master stop | on | 0.82 (18) | [ES W81]; module not chosen, terminals differ |
| V-41 | Loop supply minus | SR-M, SR-T, all six coils | ground | 0 | 0.34 (E) | n/a | as a master stop | on | 0.82 (18) | [ES W81] |

### H. Hut 0 supply

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | 9 V supply, centre (+) | hut 0 Mega barrel jack, centre | power | 9 DC | 0.10 | n/a | board falls back to isolator 5 V (100 mA) | on | supply lead | [OV 4.5], [LH 7.4] |
| H-02 | 9 V supply, sleeve (-) | hut 0 Mega barrel jack, sleeve | ground | 0 | 0.10 | n/a | as above | on | supply lead | [OV 4.5] |

### L. Locomotives and cars

Inside a loco the maker's own board and wires are used; nothing of this is on a KITT drawing. Colours are the ESU table for loose-wire decoders; 645 and 688 use a 21-pin plug instead.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| L-01 | Red-side (right) wheels, both trucks (x3; full x4 and PASS-01) | decoder track input (red wire) | track | DCC +/-15 | not measured; decoder 2.0 max, 3.0 short (LokPilot 5) | n/a | loco stalls or flickers | follows the rails | maker's wiring | [ESU] |
| L-02 | Black-side (left) wheels (x3; full x4) | decoder track input (black wire) | track | DCC +/-15 | as above | n/a | as above | follows the rails | maker's wiring | [ESU] |
| L-03 | Decoder motor output 1 (orange) | motor brush 1 | power | up to 15, chopped | 1.5 (ESU); 1 or 2 stall (Tsunami2 type) | n/a | loco does not move, still seen as occupied | off | maker's wiring | [ESU], [STX] |
| L-04 | Decoder motor output 2 (grey) | motor brush 2 | power | up to 15, chopped | as above | n/a | as above | off | maker's wiring | [ESU] |
| L-05 | Decoder common (blue, plus) | lamps | power | about 15 less 1.5 | 0.25 per output (ESU), 0.10 (Tsunami2 type) | n/a | lamps dark | off | maker's wiring | [ESU] |
| L-06 | Decoder function output, white | front lamp, minus side | logic | open drain | 0.25 (ESU), 0.10 (Tsunami2 type) | n/a | front lamp dark | off | maker's wiring | [ESU] |
| L-07 | Decoder function output, yellow | rear lamp, minus side | logic | open drain | as above | n/a | rear lamp dark | off | maker's wiring | [ESU]; more outputs may be used: not recorded |
| L-08 | Sound decoder speaker output 1 (6313, 3176) | speaker | analog | audio | 2 W into 8 ohm (Tsunami2 type); 3 W, 4 to 32 ohm (LokSound 5) | n/a | silent | silent | maker's wiring | [STX], [LS]; speaker ohms not recorded |
| L-09 | Sound decoder speaker output 2 (6313, 3176) | speaker | analog | audio | as above | n/a | silent | silent | maker's wiring | as above |
| L-10 | Keep-alive capacitor, if fitted: plus | decoder U+ | power | about 15 | charge current UNVERIFIED | n/a | loco stops at once on dead rail (safe) | charging up to 2 min | maker's wiring | [ESU 6.11.2]; not recorded for any loco |
| L-11 | Keep-alive capacitor: minus | decoder ground | ground | 0 | as above | n/a | as above | n/a | maker's wiring | [ESU 6.11.2] |
| L-12 | Keep-alive charge control | decoder output AUX7 or AUX9 (LokPilot 5) | logic | decoder | UNVERIFIED | n/a | capacitor not used | n/a | maker's wiring | [ESU 6.11.2] |
| L-13 | Wheel of a resistor axle, red side (28 axles; full 152) | 3.3 kohm chip | track | DCC +/-15 | 0.0046 | n/a | axle not seen; two axles per truck cover one another | n/a | conductive glue | D-386, wheelset plan |
| L-14 | 3.3 kohm chip | axle, then wheel on the black side | track | DCC +/-15 | 0.0046 | n/a | as above | n/a | conductive glue | as above |

### F. Full size only: districts and swapping sections

Draft [FS 3.3] with the counts of D-739. Not redrawn since wellness became Phase 1.

| id | from | to | kind | V | A worst | logic levels | if the wire breaks | at reset or power-up | mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|
| F-01 | command station J101, red | stations district bus, red | track | DCC +/-15 | 3.0 | n/a | district dead: huts report it | dead | 1.3 (16) tail, 2.1 (14) bus, 8 m in the draft, real length open | [FS 3.3, 3.4]; 1 V rule holds to 20 m at 3 A, 30 m at 2 A |
| F-02 | command station J101, black | stations district bus, black | track | DCC +/-15 | 3.0 | n/a | district dead: huts report it | dead | 1.3 (16) tail, 2.1 (14) bus, 8 m in the draft, real length open | [FS 3.3, 3.4]; 1 V rule holds to 20 m at 3 A, 30 m at 2 A |
| F-03 | booster J101, red | kitchen loop district bus, red | track | DCC +/-15 | 2.0 | n/a | district dead: huts report it | dead | 1.3 (16) tail, 2.1 (14) bus, 20 m in the draft | [FS 3.3, 3.4]; 1 V rule holds to 20 m at 3 A, 30 m at 2 A |
| F-04 | booster J101, black | kitchen loop district bus, black | track | DCC +/-15 | 2.0 | n/a | district dead: huts report it | dead | 1.3 (16) tail, 2.1 (14) bus, 20 m in the draft | [FS 3.3, 3.4]; 1 V rule holds to 20 m at 3 A, 30 m at 2 A |
| F-05 | booster J103, red | wellness district bus, red | track | DCC +/-15 | 2.0 | n/a | district dead: huts report it | dead | 1.3 (16) tail, 2.1 (14) bus, 20 m in the draft | [FS 3.3, 3.4]; 1 V rule holds to 20 m at 3 A, 30 m at 2 A |
| F-06 | booster J103, black | wellness district bus, black | track | DCC +/-15 | 2.0 | n/a | district dead: huts report it | dead | 1.3 (16) tail, 2.1 (14) bus, 20 m in the draft | [FS 3.3, 3.4]; 1 V rule holds to 20 m at 3 A, 30 m at 2 A |
| F-07 | third board output A, terminal 1 | BD20 of the wye curved leg, then rail 1 | track | DCC +/-15, polarity swaps | 2.0 (E) | n/a | section dead, reads empty | dead, turnouts locked | 2.1 (14) or 1.3 (16) | facts/wye.md; board not chosen |
| F-08 | third board output A, terminal 2 | wye curved leg, rail 2 | track | DCC +/-15, polarity swaps | 2.0 (E) | n/a | section dead | dead | 2.1 (14) or 1.3 (16) | facts/wye.md |
| F-09 | wye curved leg, rail 1, behind the reverser | DCC-B tap of a corner hut (fuse, 510 ohm) | data | DCC +/-15 | 0.014 | as P group | reads "not live": no train may turn | dead | 0.33 (22) | not assigned [FC 21] |
| F-10 | wye curved leg, rail 2 | DCC-B tap of a corner hut (510 ohm) | data | DCC +/-15 | 0.014 | as P group | as above | dead | 0.33 (22) | not assigned |
| F-11 | third board output B, terminal 1 | BD20 of the triangle straight side, then rail 1 | track | DCC +/-15, polarity swaps | 2.0 (E) | n/a | section dead, reads empty | dead, turnouts locked | 2.1 (14) or 1.3 (16) | facts/wye.md; board not chosen |
| F-12 | third board output B, terminal 2 | triangle straight side, rail 2 | track | DCC +/-15, polarity swaps | 2.0 (E) | n/a | section dead | dead | 2.1 (14) or 1.3 (16) | facts/wye.md |
| F-13 | triangle straight side, rail 1, behind the reverser | DCC-B tap of a corner hut (fuse, 510 ohm) | data | DCC +/-15 | 0.014 | as P group | reads "not live": no train may turn | dead | 0.33 (22) | not assigned [FC 21] |
| F-14 | triangle straight side, rail 2 | DCC-B tap of a corner hut (510 ohm) | data | DCC +/-15 | 0.014 | as P group | as above | dead | 0.33 (22) | not assigned |
| F-15 | TS-MAIN red, second 1.8 kohm | third board J110 pin 2 | data | DCC +/-15 | 0.005 | as the booster | third board off after 100 ms | no signal | 0.33 (22) | not drawn [FC 10] |
| F-16 | TS-MAIN black | third board J110 pin 1 | data | DCC +/-15 | 0.005 | n/a | as above | no signal | 0.33 (22) | not drawn |

## Table 3. Every 0 V and what isolates it

| 0 V | Joined in it | Joined to earth | Isolated from the others by | Rating, source |
|---|---|---|---|---|
| T1 | command station, brick 1 minus, main and programming rails (through the driver), isolator 1 device side | must float, not metered (U-2) | USB isolator to the Pi; TLP2361 to T2; 6N137 to the nodes; current transformer at each BD20 | TLP2361 3,750 V AC [TLP]; 6N137 about 5,000 V AC [PA P-24]; isolator chips not read; BD20 none published |
| T2 | booster, brick 2 minus, its rails | must float, not metered | as T1. Joined to T1 by any wheel across a district gap | as T1 |
| T3 (full) | third board | must float | as T1 | board not chosen |
| huts, hatch nodes 17 and 18 | each GST40A12 joins the two nodes it feeds | output floats; output to earth part 0.5 kV AC | supply 3 kV AC input to output; 6N137; CAN isolator; relay contacts | [GST] |
| node A; node B | own supply each | as above | as above | [GST] |
| 0V-FRIDGE, 0V-TLIFT, 0V-UNL, 0V-WLIFT, hatch 1, hatch 2 | one 24 V supply each | must float; supplies not chosen | relays, optocouplers | UNVERIFIED, no part |
| stop loop | loop supply, SR-M, SR-T, K-S, K-T and K-V contacts | must float | relay coil to contact 4,000 V AC, 2,500 V AC in a socket [G7]. The K-V contact and coil stand in different 0 V worlds in one small relay | K-V not chosen |
| hut 0 | 9 V supply, isolator 3 device side, status optos | must float | USB isolator, optos | UNVERIFIED |
| call card | alarm battery, charger | must float | relay, optos | UNVERIFIED |
| Pi | Pi, USB isolator host sides, screen | through the screen if its cord has 3 prongs (not known) | USB isolators | chip ratings not read [PA P-4] |

## Table 4. Sums in this area

| Sum | Working | Result |
|---|---|---|
| Brick 1 | 3.00 + 0.25 + 0.15 | 3.40 A of 5 A (68 %); the jack is also a 5 A part |
| Brick 2 | 2.00 + 2.00 + 0.15 | 4.15 A of 5 A (83 %) |
| As shipped, before KITT's settings | 5.0 A soft trip on each output [CS] | up to 5.40 A and 10.15 A asked of a 5 A jack |
| Trip order | driver 6 A min, 10 A typ, off after 3 us, tries again every 2 ms [DRV]; fault pin ignored 5 ms over the limit and 100 ms under it, over-current 100 ms, first retry 40 ms [CS] | both layers retry by themselves unless KITT's script latches |
| Standing current, taps | 12 x 14 mA; full 40 x 14 mA | 0.17 A; 0.56 A |
| Standing current, resistor axles, 3.3 kohm | 28 x 4.55 mA; full 152 x 4.55 mA | 0.13 A; 0.69 A |
| The same with 10 kohm, as in [FS 2.9] | 28 x 1.5; 152 x 1.5 mA | 0.04 A; 0.23 A |
| One truck (two 3.3 kohm axles) against a BD20 | 9.1 mA against 8 mA at 1 turn, 1.9 mA at 4 turns [BD] | 1.1 times; 4.8 times |
| One axle | 4.55 mA | not seen at 1 turn; 2.4 times at 4 turns |
| Voltage lost to a lift, wires only [LH 7.2] | W1 + W2 + W3 + feeder | 0.76 V at 3 A, 0.50 V at 2 A |
| Eight relay contacts at the maker's limit | 8 x 0.1 ohm | 2.4 V at 3 A, 1.6 V at 2 A |
| K-T contacts, two in series at the limit | 0.2 ohm x 4.15 A | 0.83 V |
| 15 V lead, 1 m of 16 AWG, both ways | 2 x 0.0132 x 4.15 | 0.11 V |
| Charge a board takes at each RESET T | three 100 uF on the motor rail [KC], more behind the 5 V converter | about 0.3 mF through K-T at every closing; peak UNVERIFIED (relay switches 6 A at most) |
| Leakage, GST40A12 | 0.75 mA max at 240 V, about 0.38 mA at 120 V (scaled, E) | 4: 1.5 mA; 11: 4.1 mA. All other supplies unknown. Class A trips at 4 to 6 mA |
| Switch-on surge, GST40A12 | 35 A max each, cold, 115 V | 4: up to 140 A; 11: up to 385 A, for a moment, on one circuit. Others unknown |
| Load on the wall circuit [LH 7.4] | 540 W in | 4.5 A; by labels 7.8 A; breaker unread |
| Supplies on mains, Phase 1 | 2 bricks, 4 x 12 V, 4 + 2 x 24 V, loop 24 V, Pi, hut 0, charger | 16, plus screen and hub |

## Gaps

**Files that disagree**

| # | What | Where |
|---|---|---|
| G-01 | Where the stop cuts. Three versions: mains contactors K-M ([FS] 3.1, [LH] 2 and 7.4), relays at the 15 V and 24 V outputs ([ES] 3.1), a corded switch on 120 V ([OV] item 3). [LH] still sizes "behind K-M, 2 s later" | M-01 group, D group |
| G-02 | Relay types. K4a and K4b are 4-pole in [LH], 6-pole in [ES]. K-R1 and K-R2 are 4-pole 12 V 30 mA in [LH], 6-pole 12 V 42 mA in [AR]. Sockets, T1 and T2 photorelay sums and the 0.25 A fuse in [LH] still use the old coils | T1-21, T1-22 |
| G-03 | The Phase 1 track feed has no drawing. [LH] says it "belongs to the track plan"; the track plan [FS] is older than the wellness-first order. So TS-MAIN, the RailSync take-off and the place of both relative to K4a and K4b are nowhere written. [ES] now lets K4 drop both 15 V feeds too, so with a hatch shut the command station is off as well | B-11, B-20, T-01 |
| G-04 | How many outputs feed Phase 1. [LH] shows one ("command station or booster output"), [ES] three (stations, loop, wellness: the older districts), D-733 leaves only the wellness loop. Trip is 2.0 or 3.0 A | T-01, T1-02 |
| G-05 | "Leads are never cut" ([OV] item 2) against relays inside those leads ([ES] W82, W83). The screw adapter and the barrel plug lead, both 5 A or more, are on no list | D-01, D-05, T1-10, T1-11 |
| G-07 | Turnout numbers. Laid 6, 12, 16 and in use 2, 8, 16 (D-739); [FS] has 8 turnouts and 19 detectors; wye and triangle rough-in places changed with D-733 and D-734 and are not redrawn. The list of rail cuts for Phase 1 does not exist | T1-34, T-19 |
| G-11 | Tap fuses. [OV] wants one in every tap; [LH] lists one for each tap 1 only and none for tap 2, whose resistors sit at the rails. Tap 1 leads are 4 to 12 m in [LH], under 0.5 m in [OV]. Number of tap 2: 4 or 6 | P-01, P-05 |
| G-13 | Turns through the BD20. [OV] L13: feeder one turn (8 mA), loop-back four. Wheelset plan and D-386: feeder four turns (1.9 mA). With one turn the resistor axles of one truck give 1.1 times the trip point. Whether 4 turns of feeder plus 4 of loop-back pass the hole is not known, the hole is not published | O-08, table 4 |
| G-14 | Resistor value and number: 3.3 kohm, all four axles (D-386), against 10 kohm ([FS] 2.9) and "both end axles" ([FS] 10) | T1-39 |
| G-15 | Detectors in hand: 3 ([OV]), 4 (D-737), 6 counted by [FS]. Needed: 5 to 7 for Phase 1 | T1-24 |
| G-16 | Keep-alive run-on: designs use 3 s; the maker of the 645 and 688 decoder gives 2 s for its own module | L-10 |
| G-17 | ex-csb1.toml: jack 25 V max (the jack part is 24 V), RailSync "not used by KITT". kitt-system.toml: brick 12 V, trip 5.0 A. Now 15 V, RailSync used, 3.0 and 2.0 A | T1-01 |
| G-18 | Number of GFCI groups: 1 ([FS]), 4 ([LH]); number of supplies: 18, 22, 16 by three counts | T1-49 |
| G-19 | Same name, two parts: K-T (arm timer at A) and K-T1, K-T2 (track stop); K-V (arm servo power) and K-V1, K-V2 (15 V present); T1 is a photorelay, a turnout and a 0 V here | [AR 5], [ES 3.2] |

**Parts used in a drawing or a sum that are on no list**

| # | Part |
|---|---|
| G-06 | A "motor shield" is in the expense list. If it is the EX-MotorShield8874 it has two more outputs, needs its own supply, and could be one way to feed the two swapping sections. No drawing shows it. Its type must be read from the part |
| G-08 | Sub-bus, detector feed and feeders of the ordinary blocks (not A and B): no wire list in Phase 1. T-07 and the rows after it are my reading of the first check |
| G-10 | USB-C lead without a 5 V wire for the command station: needed by [ES] W88, on no order. Same for a spare black and green plug |
| G-20 | GFCI devices, panel or strips, tool outlet, C13 cords, 12 V barrel adapters, fuse blocks and fuses, NODE POWER switch: named in sums, on no Phase 1 parts list |
| G-21 | Reversing output, its supply, its RailSync pair, its place behind the track stop, and its two proof taps |
| G-22 | Relay sockets with 14 pins for the 6-pole G7SA |

**Wires without a plug or a pin**

| # | What |
|---|---|
| G-09 | Frogs of the 4 turnouts laid but not in use: no hut, no relay, no feed. A train on the running loop crosses any such turnout that lies in it over a dead frog |
| G-23 | The sensor wire of block light 1 (O-04 and O-05): no plug, no wire size |
| G-24 | Mains side: no row anywhere gives a wire size, a cord type, a terminal or a colour |
| G-25 | 15 V bricks: prongs, mark, plug polarity and plug size not recorded |
| G-26 | Polarity of the G7SA coils: terminals are 0 and 1, I could not read a polarity in the text of the sheet; [LH] says polarised |
| G-27 | Which closing pole takes which rail, on K4 and K-R: not written |

**Pins used twice:** none found in this area. On the command station the pins used are the driver pins, IO1, IO3, IO21, IO22, IO32 (booster) and IO33. IO0 is both the DCC signal of track A and the boot strap.

**Not found out**

- Currents: no locomotive, no detector supply, no display was ever measured. Maker limits stand in for them.
- Decoder types of 6313 and 3176, any keep-alive, any speaker: not recorded.
- A wire that breaks and is **not seen** by anything: every earth wire, one feeder of several, a rail relay stuck closed between two checks.
- BD20: hole size, release time and supply current are not in the maker's manual (all 4 pages read).
- Track voltage equal to the supply voltage: not stated by the maker.
- Shipped board revision of the two command stations.

## Fable check

2026-12-25, second reader, on paper only (D-451). One verdict for each of the 299 row ids above (66 parts, 233 connections): **OK 113, CHANGE 78, NOT POSSIBLE 2, UNVERIFIED 106.** OK = right as listed. CHANGE = works only after the change named. NOT POSSIBLE = cannot work as listed. UNVERIFIED = a part, a figure or a test is missing, so no verdict can be given. A reason follows every verdict but OK; a note after OK says what was proven. (E) = my estimate.

**Works on paper as listed: no.** The two boards, their pins, the detector and the 12 V supplies hold. The Phase 1 track feed has no drawing, three documents disagree on where the stop cuts and on two relay types, and most mains and 24 V parts are not chosen.

**Makers' papers I opened myself today**

| Paper | What I took from it |
|---|---|
| TI DRV8874 sheet, SLVSF66A | input levels, pull-downs, PH/EN table, trip 6 A min and 10 A typ, 3 us, 2 ms |
| Toshiba TLP2361 sheet, 2026-03 | 10 mA absolute, 2 to 6 mA recommended, threshold, reverse 5 V, output levels |
| Omron G7SA sheet, J120 | coils of the 4-pole and 6-pole types, terminal numbers, 6 A at 30 V DC, 1 A inductive at 24 V DC, 0.1 ohm, 5 V 1 mA, 2,500 V AC between poles in a socket, push-in socket wire range, coil polarity |
| MEAN WELL GST40A sheet, 2026-04-03 | all figures of T1-53 |
| NCE BD20 manual, 4 pages | terminals, ratings, tables 1 and 2, the warning on long blocks |
| Espressif ESP32-WROOM-32E sheet, v2.1 | levels (0.75, 0.25, 0.8, 0.1 of the supply), pull-up 45 kohm, boot pins. The list had these from memory: they are right |
| DCC-EX board file (EX-CSB1.kicad_pcb), pad nets of every part | the pin map, the current-sense net, the RailSync input, the USB power path, the capacitors on the motor rail |
| DCC-EX firmware source, MotorDrivers.h | pins 25, 0, -14, 34, 19 and 27, 15, -2, 35, 23; factor 2.23; 5000 mA as shipped |

Not opened by me: the plug sheet (Phoenix), both 6N137 sheets, the frog relay sheet, the USB chip and isolator sheets, the decoder manuals, any safety relay, any fuse.

**Findings, worst first**

1. **No agreed circuit for the stop and the Phase 1 feed (G-01 to G-04).** The stop design cuts at the 15 V and 24 V outputs and needs 6-pole hatch relays; the lift design still has mains contactors and 4-pole relays; the oval has a corded switch. No decision row adopts one. Which board output feeds the loop, where RailSync and tap 1 leave the strip, and whether the booster is used at all in Phase 1 are written nowhere. Rows T1-02, T1-15, T1-19, T1-21, T1-22, M-40, D-20, D-21, D-24, D-25, B-11 to B-18, T-01, T-04, T-12 to T-15.
2. **The track stop relays close a live supply onto about 330 uF.** The board file shows three 100 uF and three 10 uF on the motor rail behind the input transistor. Nothing limits the surge at RESET T, and the relay may switch 6 A at most. The same holds at RESET M for the proposed 100 uF at each machine. Smallest change: a surge limiter in each 15 V line, or proof by test ST1 before the type is fixed. Rows T1-17, T1-18, D-02, D-06, V-02 and its five partners.
3. **Every current in the 15 V rows rests on firmware that does not exist yet.** As shipped each output trips at 5.0 A (source read today): 5.40 A and 10.15 A asked of a 5 A supply and a 5 A jack. No command station build is in the repo. Until both builds are flashed and read back, no feeder is plugged in. Rows D-03, D-07, B-11 to B-18.
4. **Dead sections rely on a run-on that nobody knows.** No loco has a recorded keep-alive, current or (except 6313) CV29. Rows T1-40 to T1-45, L-01, L-02, L-10 to L-12.
5. **The USB lead in hand would keep the command station alive through a stop.** The board file confirms that VBUS feeds the 3.3 V regulator. The lead without the 5 V wire is on no order. Rows T1-65, B-27.
6. **Detector feed.** Four turns of 16 AWG through a hole of unknown size, 4 detectors for 5 to 7 blocks, one turn or four, 3.3 or 10 kohm: decide together, after measuring one BD20. Rows T1-24, T1-30, T1-39, T-07 to T-09, T-16, T-17, O-08, L-13, L-14.
7. **Both 15 V supplies are unknown parts.** Floating output, short-circuit behaviour, plug rating, mark, leakage and surge are all unread. Rows T1-06, T1-07, D-04, D-08, M-27 to M-29.
8. **Parts with no rating on a path at 83 %.** The barrel adapter and plug lead. Rows T1-10, T1-11, D-01, D-05.
9. **Wire that does not fit its terminal.** 14 AWG at the relay socket and the board plug; 22 AWG in a push-in socket. Rows T1-29, T-03, T-06, D-13 to D-15.
10. **Zone node fuse at 85 %** in the worst case, and an open fuse there stops everything. Rows T1-56, N-05 to N-08.
11. **Swapping sections are shorter than every train.** Not possible as sized; cut, unfed and locked is possible. Rows T1-37, T1-38.
12. **Mains.** Nothing is drawn or chosen. Leakage is inside the limit for Phase 1 as far as known and at the limit for the full layout on one device. Rows M-01 to M-15, M-21 to M-39, T1-47 to T1-52.
13. **Boot pin IO0 has thin margin on the maker's board** (about 2.3 V against 2.48 V). The failure is safe. Row B-03.
14. **Frogs of the four unused turnouts** have no feed. Row T-27.

**Rows missing from the list**

| # | Missing | Why it matters |
|---|---|---|
| X-1 | Board header J204 (three pins on the raw input, one on 0 V; board file) | Live at supply voltage, ahead of the protection transistor. Must stay empty; no row says so |
| X-2 | The kit display as a part | Connections B-33 to B-36 exist, the part does not: type, current and pin order unrecorded |
| X-3 | Bus joints: 14 AWG bus to 16 AWG tails, sub-bus to feeders (oval item 6c) | Carry the trip current; no part, no count for Phase 1 |
| X-4 | Tap strips, one per tap (oval item 6b; in the hut list as H-P34) | 10 to 12 for Phase 1; the fuse and two resistors need five positions |
| X-5 | Closure rail bonds, 24 AWG (oval item 12) | Track current through each turnout |
| X-6 | Terminal block between the relay sockets and the 14 AWG bus | See T1-29 |
| X-7 | Sockets P7SA-10 for the six stop relays, and the rail or box they sit in | G-22 names only the 14-pin ones |
| X-8 | Desensitizing resistor or 5 to 10 kohm trimmer for the BD20 | The maker's cure for false readings on long blocks |
| X-9 | Surge limiter in each 15 V line, and the fuse the stop design holds in reserve | Finding 2 |
| X-10 | The two firmware builds (3.0 A, 2.0 A, booster mode) as items to make and read back | Finding 3 |
| X-11 | "Power cord for the command station" on the bought list | Not identified; may belong to T1-09 |
| X-12 | The wire from each status opto across the K-T1 and K-S1 coils | In the control list (CH31), input pin not assigned; no row on this side |
| X-13 | Rail cuts at both ends of the programming track | T-19 and T-20 name blocks, lifts, hatches and unfed legs only |

**Corrections to the list itself**

- G-26: the G7SA coil is polarized; reversed, it does not pull in (sheet, precautions). Which terminal is plus is on the drawing.
- T1-65: an A to C cable for this link is on the bought list, so "on no order" is true only for the lead without the 5 V wire.
- B-04, B-09: the "resistor net" is 1 kohm to 0 V, 22 kohm to 3.3 V and 22 nF. With it the driver also limits near 7.3 A by itself (E), a layer table 4 does not name.
- B-32: the lamp takes about 0.15 mA.
- T1-57: 4.2 A at 24 V is just over Class 2 (100 VA).
- Table 4, charge at RESET T: about 330 uF on the motor rail (board file), plus what stands behind the 5 V converter.
- Section B, intro: the ESP32 levels given "from memory" agree with the maker's sheet.

**Verdict for each row**

**Parts**

- T1-01: **OK**. Pins proven today from the maker's board file (pad nets) and firmware source: IO25, 14, 0, 34, 19 for track A; IO27, 2, 15, 35, 23 for B; IO32 RailSync; IO33 lamp; IO21, IO22 display. Shipped revision still unread.
- T1-02: **CHANGE**. Hardware right. No Phase 1 output is assigned to it (G-04): D-733 leaves one loop, the stop design counts three outputs. Decide before anything is drawn.
- T1-03: **UNVERIFIED**. Not chosen. The bought list holds one "motor shield" of unrecorded type; if it sat on the board in the fault of 2026-12-15 it is suspect. A shield uses IO12 (a boot pin) for track D: low at reset through the driver, so possible.
- T1-04: **OK**. Sheet opened: input high 1.5 V min, low 0.8 V max (0.7 below 5 V supply), 100 kohm pull-down, trip 6 A min and 10 A typ after 3 us, retry 2 ms. New from the board file: VREF = 3.3 V, IPROPI on 1 kohm to 0 V with 22 kohm to 3.3 V, IMODE to 0 V. So the driver also chops near 7.3 A (my sum), and IO34, IO35 never see more than 3.3 V.
- T1-05: **OK**. Sheet opened (2026-03): 10 mA absolute, 2 to 6 mA recommended, threshold 1.3 mA max at 105 C, reverse 5 V. D106 lies across the LED the right way round (board file).
- T1-06, T1-07: **UNVERIFIED**. No maker, model, mark, prongs or sheet. Not known: output floats or not, behaviour in a short, plug rating, leakage, surge. Every 15 V row rests on these.
- T1-08: **UNVERIFIED**. Not chosen.
- T1-09: **UNVERIFIED**. Not recorded; present at the fault. 12 V is inside the board's 10 to 25 V, but not in use.
- T1-10, T1-11: **CHANGE**. On no list and no part with a printed rating. They carry 4.15 A all the time, 83 % of the 5 A jack. Name parts rated 5 A or more, or keep the brick lead whole and cut elsewhere. A reversed plug is harmless: the board has a reverse-polarity transistor (Q201, board file).
- T1-12, T1-13: **UNVERIFIED**. 8 A is ample. Kit contents not confirmed (U-43). The maker's plug sheet was not opened by me: 16 AWG is the top of its range and, from memory, an insulated ferrule on 16 AWG does not enter. Try it, else the 18 AWG tail of the oval list.
- T1-14: **OK**. Needed, not optional: without it the LED gets (15 - 1.5) / 1 kohm = 13.5 mA, over the 10 mA absolute limit read today. With it 4.8 mA. The maker's manual gives 5 to 26 V for this input; I cannot reconcile that with 1 kohm and 10 mA.
- T1-15: **CHANGE**. Rating fine. No Phase 1 drawing shows it, nor where RailSync and tap 1 leave it relative to K4 (G-03).
- T1-16: **OK**. 10 A against 2 A. Count follows G-04.
- T1-17: **CHANGE**. Type and coil right (15 mA, 3 closing poles, 1 rest pole: sheet opened). Each RESET T closes a live 15 V supply onto about 330 uF on the board (C201 to C203 and others, board file) with nothing to limit the surge; the relay may switch 6 A at most. Add a limiter or prove it (ST1). A weld is found by the forced contacts.
- T1-18: **UNVERIFIED**. Carry current fine (3.0 of 6 A; 6 A up to 50 C in the socket). The surge into the proposed 100 uF at each RESET M is not known (ST1). Brake coils behind it are inductive: 1 A allowed at 24 V DC.
- T1-19: **CHANGE**. Three documents, three answers (G-01); no decision row adopts any. Type never named.
- T1-20: **UNVERIFIED**. Candidate only: no Canadian mark confirmed, behaviour after a mains cut not stated. Falls away if the stop design is accepted.
- T1-21: **CHANGE**. Two types in two documents. The stop design needs the 6-pole 3A3B (third closing pole 63-64); the lift design's 2A2B has none. Coil 20.8 mA and the 14-pin socket follow.
- T1-22: **CHANGE**. Same clash: 4-pole 30 mA against 6-pole 41.7 mA at 12 V (both read today). Two 6-pole coils take 83 mA of the node's 0.25 A fuse: fits.
- T1-23: **UNVERIFIED**. Not chosen. Sum holds: 400 ohm coil + 100 ohm = 30 mA, 12 V on the coil, 0.09 W in the resistor (2.25 W if the coil shorts, inside 3 W). A relay lets go near 10 % of its voltage, so it proves "plug in", not "15 V good". Its coil is on track 0 V and its contacts on the loop: needs a rated coil-to-contact barrier.
- T1-24: **CHANGE**. Manual opened (4 pages): terminals, 10 mA at 12 V, 150 mA, tables 1 and 2 as listed. Quantity: 4 in hand against 5 to 7 for Phase 1. Hole size unpublished.
- T1-25: **UNVERIFIED**. 15 mA x 4 turns is far above the 1.9 mA trip. Not known: the pulse rate the transformer needs, and whether 4 turns fit beside the feeder turns (step 19a).
- T1-26: **OK**. 0.10 W of 0.5 W; 13.3 mA inside 5 to 15 mA.
- T1-27: **CHANGE**. Count not settled (G-11). At 15 V a short behind the resistors passes 15 mA, so this fuse never opens on a track fault; its one job is mains on the rails. Part unread (U-46).
- T1-28: **OK**. From the project part file; the two makers' sheets were not opened by me.
- T1-29: **CHANGE**. Voltage fine (0.50 V at 3 A over 10 m). 14 AWG is outside the 0.5 to 1.5 mm2 range of the push-in relay socket (read today) and does not fit the board plug: end it on a terminal block and go on in 16 AWG.
- T1-30: **CHANGE**. Four turns of 16 AWG through a hole of unknown size is unlikely to fit. Pass a short thinner jumper through the hole between two terminals; measure a BD20 in hand first.
- T1-31, T1-32: **OK**.
- T1-33: **OK**. For the track side: 16 A contact against a 3 A trip. Fit on the board is judged in the hut list.
- T1-34: **CHANGE**. The list of rail cuts for Phase 1 does not exist (G-07); number in hand not recorded.
- T1-35: **OK**. 24 m and 6 turnouts in hand cover 16 m and 6. Rail resistance still U-8.
- T1-36: **OK**.
- T1-37, T1-38: **NOT POSSIBLE**. As sized. 1.7 m and 1.45 m are shorter than every train allowed to turn (FREIGHT-01 with 6 cars is 1.84 m). Possible only as cut, unfed and locked.
- T1-39: **CHANGE**. 68 mW of 0.25 W is fine. Value and count clash (G-14) and depend on the turns (G-13): with one turn a whole truck is 1.1 times the trip point.
- T1-40 to T1-42: **UNVERIFIED**. No current measured; exact decoder of 6313 and 3176 not recorded. CV29 without the analog bit is on record for 6313 only.
- T1-43: **UNVERIFIED**. No part.
- T1-44, T1-45: **UNVERIFIED**. Nothing recorded per loco. The keep-alive matters for safety: every dead section relies on the run-on.
- T1-46: **UNVERIFIED**. Future; estimate only.
- T1-47, T1-48: **UNVERIFIED**. Breaker unread, circuit shared, receptacles not built.
- T1-49: **CHANGE**. 1 device in one draft, 4 in the other. Not chosen; the 4 to 6 mA figure is the class value, not a maker's.
- T1-50: **CHANGE**. Three versions (panel, bar, none). Four plug-in devices need four outlets without one bar feeding another.
- T1-51: **UNVERIFIED**. Not chosen.
- T1-52: **UNVERIFIED**. Present at the fault, not recorded, not in use.
- T1-53: **OK**. Sheet opened (2026-04-03): 12 V 3.34 A, surge 35 A cold at 115 V, leakage 0.75 mA at 240 V, output to earth 0.5 kV AC, "-V not connected to AC FG", hiccup at 105 to 150 %, Class I, 1 m lead of 16 AWG, centre plus, CSA mark listed. 2.7 A is 80 %.
- T1-54: **CHANGE**. On no Phase 1 list; 4 needed.
- T1-55: **UNVERIFIED**. Not chosen; needs a printed rating of 3.34 A or more. The maker's own quick adapters for this plug style are listed at 7.5 A.
- T1-56: **CHANGE**. Fine for huts (1.34 A, 67 %). A zone node with two stalled arm servos takes 1.7 A (E): 85 % of a fast 2 A fuse, and an open fuse there is a full stop. The supply goes into hiccup at 3.5 to 5 A, so the fuse cannot separate two nodes on one supply.
- T1-57: **UNVERIFIED**. Not chosen. Class 2 ends at 100 VA, 4.17 A at 24 V. Track lift 3.0 A (E) is 86 % of a 3.5 A unit.
- T1-58: **UNVERIFIED**. Not chosen.
- T1-59: **CHANGE**. Behind a Class 2 supply a 4 A fuse cannot open; the supply's limit is the protection. Keep it as a guard against a wrong supply and say so on the power page.
- T1-60: **UNVERIFIED**. Not chosen; the safety relays' own draw is unknown.
- T1-61, T1-62: **OK**.
- T1-63: **UNVERIFIED**. Not chosen.
- T1-64: **UNVERIFIED**. Chip sheets not read by anyone. Full speed is enough for the board's USB chip.
- T1-65: **CHANGE**. On no order. The bought list holds an ordinary A to C cable for this link: it has the 5 V wire and must not be used. The board file confirms why: VBUS feeds the 3.3 V regulator through D204. The USB chip is fed from the board's own 3.3 V, so the link should work without the wire (ST7).
- T1-66: **UNVERIFIED**. Not chosen (ST6).

**M. Mains**

- M-01 to M-03: **UNVERIFIED**. Breaker unread, circuit shared, nothing built, no wire or cord named (G-24). 4.5 A (7.8 A by plates) of 12 A is fine. Surge of 16 supplies at once not known.
- M-04, M-05: **CHANGE**. Phase 1: 1.5 mA known of a 4 to 6 mA trip, rest unknown. Full size: 11 supplies reach 4.1 mA alone (scaled from the sheet). Split the electronics over two devices before then. A trip here is a full stop with hatches open.
- M-06: **UNVERIFIED**. No part. A lost earth is shown by nothing.
- M-07 to M-09: **UNVERIFIED**. Bricks unknown: leakage, surge, prongs.
- M-10 to M-12: **UNVERIFIED**. Six supplies not chosen; all switch on together.
- M-13 to M-15: **UNVERIFIED**. Not chosen.
- M-16 to M-18: **OK**. Sheet opened. The earth pin is used and the output still floats.
- M-19, M-20: **OK**.
- M-21 to M-26: **UNVERIFIED**. Supplies not chosen.
- M-27 to M-29: **UNVERIFIED**. Bricks unknown.
- M-30 to M-35: **UNVERIFIED**. Supplies not chosen.
- M-36 to M-38: **UNVERIFIED**. Receptacle not provided (D-542).
- M-39: **CHANGE**. In one draft only. If any metal box or rail holds 120 V parts, the bond must be drawn.
- M-40: **CHANGE**. Decide G-01. If the stop design is accepted this row goes, and the lift design's "behind K-M, 2 s later" with it.

**D. Track supplies**

- D-01, D-05: **CHANGE**. Cuts a lead the oval design says is never cut (G-05); the adapter has no part and no rating.
- D-02, D-06: **CHANGE**. Contact carries 3.40 and 4.15 A of 6 A: fine. Closing onto about 330 uF with the supply live is not limited (see T1-17).
- D-03, D-07: **OK**. 68 % and 83 % of the jack. About 14.1 V left at the board with both contacts at their limit. Holds only once the 3.0 and 2.0 A builds are flashed: as shipped each output trips at 5.0 A (source read today), and no such build is in the repo.
- D-04, D-08: **UNVERIFIED**. Right as drawn if the bricks float. If a brick ties minus to earth, track 0 V is earthed and T1 and T2 are joined.
- D-09 to D-12: **OK**. 15 mA read. The coil is polarized and does not pull in when reversed (sheet, precautions): safe side. Which terminal is plus is on the drawing, which I could not read as text: take it from the relay.
- D-13 to D-15: **OK**. Rest contact 11-12 read; 5 V 1 mA minimum load. 22 AWG is under the push-in socket's 20 to 16 AWG: use a ferrule or the screw socket.
- D-16 to D-19: **UNVERIFIED**. Relay not chosen; see T1-23. The resistor sits at the supply terminal, so no unprotected length.
- D-20, D-21, D-24, D-25: **CHANGE**. Needs the third closing pole of a 3A3B; not possible with the 2A2B of the lift design (G-02). The master safety relay must then have 4 closing contacts.
- D-22, D-23, D-26, D-27: **UNVERIFIED**. Safety relay and K-V not chosen.
- D-28, D-29: **UNVERIFIED**. Third board not chosen, drawn nowhere. The spare poles 43-44 exist.

**B. Boards**

- B-01, B-02: **OK**. Board file and driver table: asleep = outputs open; EN low = both outputs low.
- B-03: **UNVERIFIED**. Pin and job right. The board has no pull-up on IO0: the module's 45 kohm up against the driver's 100 kohm down gives about 2.3 V at reset, under the 2.48 V the module guarantees as high (both sheets opened). It runs in the field; a wrong read leaves the board waiting with the driver asleep, the safe side. Count the starts in ST2.
- B-04, B-05: **OK**. IO34 is input only on the first converter; resistor net now read (1 kohm, 22 kohm, 22 nF). The 2.23 mA per step agrees with it by my sum. An uncalibrated converter is good to about 10 % (E).
- B-06 to B-10: **OK**. As A. IO2 and IO15 are boot pins: IO2 is low at reset as needed; IO15 only changes boot printing.
- B-11, B-12: **CHANGE**. Pins right (J101-1 out1a, -2 out2a). Not drawn for Phase 1, and which output feeds the loop is undecided (G-03, G-04).
- B-13, B-14: **OK**.
- B-15 to B-18: **CHANGE**. Districts 2 and 3 do not exist in Phase 1 (G-04).
- B-19: **OK**.
- B-20 to B-22: **OK**. J110-1 Booster-C, J110-2 Booster-D, R115 1 kohm, D106: board file. 4.8 mA inside 2 to 6 mA; works down to about 7.3 V of track voltage.
- B-23: **OK**. U104 pin 5 to IO32. Output high 3.2 V min against 2.48 V.
- B-24 to B-26: **OK**. The socket shell is the board's 0 V: keep it off Pi-side metal.
- B-27: **CHANGE**. See T1-65.
- B-28 to B-30: **OK**. USB chip and processor share the 3.3 V rail, so the levels match by construction. Its sheet was not opened by me.
- B-31: **UNVERIFIED**. Q101 crosses DTR and RTS onto reset and IO0; reset has 13.3 kohm and 2.2 uF. Whether opening the port restarts the board is a bench matter (U-49).
- B-32: **OK**. About 0.15 mA, not 1 mA: no matter.
- B-33, B-34: **UNVERIFIED**. J111 is GND, 3.3 V, SCL, SDA (board file). The display's own pin order and current are not recorded: read its print before plugging.
- B-35 to B-37: **OK**.

**T. Track feed**

- T-01, T-04: **CHANGE**. Relay type, feeding output and drawing all open (G-02, G-03, G-04).
- T-02, T-05: **UNVERIFIED**. Rating fine. At the maker's 0.1 ohm limit the 1 V rule breaks; measure the contacts (B1).
- T-03, T-06: **CHANGE**. See T1-29: 14 AWG needs a terminal block at the relay.
- T-07 to T-09: **CHANGE**. No wire list for the plain blocks (G-08); 16 AWG through the BD20 hole is unproven (T1-30).
- T-10, T-11: **OK**.
- T-12 to T-15: **CHANGE**. K-R type open (G-02). Terminals 43-44 and 53-54 are right for the 6-pole type only; on a 2A2B the closing poles are 33-34 and 43-44 (read today).
- T-16, T-17: **CHANGE**. Order is right: tap 2 must stay ahead of the BD20, or its 14 mA reads as a train. The 16 AWG turns are unproven (T1-30).
- T-18: **OK**.
- T-19, T-20: **CHANGE**. Cut list for Phase 1 not written (G-07). The cuts of the swapping sides must be made when the track is laid.
- T-21, T-22: **OK**.
- T-23 to T-26: **OK**. Track side only.
- T-27: **CHANGE**. Nothing written (G-09). Smallest cure: a wire link from each such frog to the stock rail of its locked route, removed when the hut comes.

**P. Taps**

- P-01: **UNVERIFIED**. Fuse part unread (U-46); see T1-27.
- P-02 to P-04: **OK**. The 4 to 12 m lead lies behind the resistors, so it is limited to 15 mA. About 0.7 nF with 1 kohm is under 1 us against 58 us half bits.
- P-05: **CHANGE**. Fuse yes or no (G-11). Write the rule for every tap 2: taken ahead of the BD20.
- P-06 to P-08: **OK**.
- P-09, P-10: **OK**. D3 is an interrupt pin, A12 a pin-change pin, both digital inputs. 1 kohm lies in one maker's 330 ohm to 4 kohm.

**O. Detectors**

- O-01 to O-03: **OK**. Manual opened. Terminal 4 is only for lamp and relay. Until the program runs the input reads empty: the program must count that as occupied.
- O-04, O-05: **CHANGE**. No plug, no wire size (G-23). 7 mA of 150 mA is fine.
- O-06, O-07: **UNVERIFIED**. D11 and D12 are timer outputs, 15 mA of 20 mA. The pulse rate and the fit of the turns are bench matters (step 19a).
- O-08: **CHANGE**. Decide the turns (G-13). Four suit the 3.3 kohm axles and are allowed for a booster up to 5 A (table 1 read), but a 6 m block at four turns is more likely to read occupied falsely (maker's warning). The maker's cure, a 500 ohm to 10 kohm resistor on the board, is on no list.

**N. 12 V**

- N-01 to N-04: **OK**. 0.68 V lost at 12 m and 1.34 A: 5.6 %, inside the 8 % rule. Write which pin is plus; the node's input diode covers a swap.
- N-05 to N-08: **CHANGE**. Fuse too tight for the worst case (T1-56).
- N-09: **CHANGE**. In one draft only, voltage side not written. Keep or delete.

**V. 24 V**

- V-01, V-05, V-09, V-13, V-17, V-21: **UNVERIFIED**. Supplies not chosen; the fuse cannot open behind a limited supply (T1-59).
- V-02, V-06, V-10, V-14, V-18, V-22: **UNVERIFIED**. Three poles per relay hold three separate 0 V: 2,500 V AC between poles in a socket, read today. Surge at RESET M unproven (ST1).
- V-03, V-04, V-07, V-08, V-11, V-12, V-15, V-16: **OK**. 0.63 V at 3.0 A over 8 m: 2.6 %.
- V-19, V-20, V-23, V-24: **OK**.
- V-25 to V-37: **OK**. Coils, rest contacts and counts agree with the sheet.
- V-38, V-39: **UNVERIFIED**. Parts not chosen (ST6). Say whether the hatches get them.
- V-40, V-41: **UNVERIFIED**. Safety relay not chosen.

**H. Hut 0**

- H-01, H-02: **OK**.

**L. Locomotives**

- L-01, L-02: **UNVERIFIED**. No current measured: standing, running, at switch-on.
- L-03 to L-09: **OK**. Maker's own wiring inside the maker's limits; nothing of KITT joins it. Speaker parts not recorded.
- L-10 to L-12: **UNVERIFIED**. Not recorded for any loco. Run-on 2 s (maker) against 3 s in the designs (G-16).
- L-13, L-14: **CHANGE**. Value open (G-14). The glued joint is unproven: meter every axle after curing.

**F. Full size**

- F-01 to F-06: **CHANGE**. Draft not redrawn. On 14 AWG the 1 V rule ends at 20 m (3 A) and 30 m (2 A); the cupboard's place decides.
- F-07, F-08, F-11, F-12: **UNVERIFIED**. Board not chosen; the swap against the neighbour's trip has never been run. See T1-37, T1-38 for the lengths.
- F-09, F-10, F-13, F-14: **CHANGE**. Not assigned; tap B of the corner huts is already used.
- F-15, F-16: **CHANGE**. Not drawn. Needed only if the third board is a booster; a shield on the command station needs none.

**Not checked by me**

- Nothing was powered, measured or bought; no length is measured.
- The board file is revision B; the boards on order may differ. I read pad nets, not the schematic drawing.
- Sheets listed above as not opened. Figures from them are the list's or the project part files'.
- The hut side of taps, detectors and frog relays, the safety relays, stop buttons and machine cards: other tables.
- Whether the booster mode on RailSync, the swap of a reversing section, or the restart behaviour of a board works: bench only (ST2, ST4, ST7, U-49, U-403).
- Canadian electrical code, marks on parts, the breaker and the building wiring.
- The report pages beyond the 24 V page and the block page, and every PDF.
