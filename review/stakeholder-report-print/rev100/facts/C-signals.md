# Fact sheet C: trackside signals (CROR) and block lights

Written 2026-12-27 for the 100-page revision (D-824). Read only. Nothing here is built, bought for this purpose, printed, wired, flashed or powered unless a row says so. Every fact has an id `[Fnnn]` and a source. Where a fact is a calculation made for this sheet, the row says "computed here".

## Source keys

| Key | Source | Revision read |
|---|---|---|
| M:BL | `docs/block-lights.md` on `origin/main` | e60094d |
| M:BLR | `hardware/3d/block-lights/README.md` on `origin/main` | e60094d |
| M:BLS | `hardware/3d/block-lights/block_lights.scad` on `origin/main` | e60094d |
| M:TSR | `hardware/3d/turnout-signal/README.md` on `origin/main` | e60094d |
| M:BST | `kitt/layouts/oval-4x8/block_signals.toml` on `origin/main` | e60094d |
| M:INV | `hardware/wiring/inventory.toml` on `origin/main` | e60094d |
| M:BD20 | `hardware/parts/nce-bd20.toml` on `origin/main` | e60094d |
| M:CA | `services/pi_services/cror_aspects.py` on `origin/main` (merged from PR 264) | e60094d |
| M:LS | `services/pi_services/link_signals.py` on `origin/main` | e60094d |
| M:FSL | `docs/full-size-layout.md` on `origin/main` | e60094d |
| M:TAG | `docs/equipment-tags.md` on `origin/main` | e60094d |
| P263 | PR 263 head, `docs/cror-signals.md` (1285 lines), open, not approved | c3d0692 |
| P121, P122 | PR 121 and PR 122 diffs (older turnout designs), open | heads of 2026-12-27 |
| D-nnn | `C:/Users/matt/Ron/KITT-coordination/decisions.md`, the row with that id | branch `coordination` |
| SIG | `review/drafts/host-questions-2026-12-25/signals.md` (Ron paper design, 2026-12-24) | coordination |
| CHK | `review/drafts/host-questions-2026-12-25/check-signals-track-electrics.md` (check of SIG) | coordination |
| MASTS | `review/drafts/host-questions-2026-12-25/signal-parts/turnout_signal_masts.scad` (second draft after D-725) | coordination |
| BL4 | `review/drafts/host-questions-2026-12-25/signal-parts/block_lights.scad` (fourth draft, after D-731) | coordination |
| FIG | `review/drafts/host-questions-2026-12-25/turnout_signals_figure.py` (the "lights" sheet of D-726) | coordination |
| WIRE | `review/stakeholder-report-print/study/signal-parts/wiring_part.html` (the "wiring" sheet of D-726) | coordination, 2026-12-25 14:25 |
| BLK | `review/stakeholder-report-print/study/signal-parts/block_part.html` (block lights sheet, after D-731, D-735) | coordination, 2026-12-25 14:25 |
| HUT2 | `review/stakeholder-report-print/study/signal-parts/hut2_part.html` (hut power tree) | coordination |
| CH60 | `review/stakeholder-report-print/chapters/60-turnout-signals.html` | coordination |
| MECH5 | `review/stakeholder-report-print/study/mechanisms/05-signals/page.py` and `page.html` | coordination |
| OVAL | `review/drafts/test-oval-2026-12-24/test-oval-system.md`, revision 4 draft, header line 1: "Do not build, buy or quote from it" | coordination |
| HUT | `review/stakeholder-report-print/study/hardware-check/hut.md` (pin-by-pin check, 2026-12-25, D-759) | coordination |
| HWC | `review/stakeholder-report-print/study/hardware-check/hardware-check-2026-12-25.md` | coordination |
| FSC | `review/full-size-connections-fable-2026-12-25.md` | coordination |
| TBD | `review/part-sheets-item-j/toshiba-tbd62083apg.toml` (Toshiba sheet 2026-05-13 as read 2026-12-22) | coordination |
| AUD | `review/main-audit-2026-12-23.md` | coordination |

Status words: BUILT-TESTED, BOUGHT, DESIGNED, PROPOSED, NOT KNOWN (task definition). "DESIGNED" here means drawn or written on paper or in CAD, or written as code with unit tests only; no item in this sheet has been tested on a bench or on track.

---

## 1. Scope

- [F001] Subsystem C1: the trackside colour-light signals at each turnout, under the Canadian Rail Operating Rules (CROR) 400-series. Design document: P263 (status line 3: "DESIGN, MAJOR, waiting for the owner"; nothing printed, wired, flashed or powered, D-215). | P263:3-6
- [F002] The CROR edition is the Transport Canada version of January 28, 2025 (D-614 amends D-245, which named the 2022-2023 edition). | D-614; D-245; P263:21-26
- [F003] Subsystem C2: the block occupancy lights (status lights for people, not signals). The owner said "Keep them as status lights". | M:BL:3-5; D-244
- [F004] Signals and block lights are separate things: P263 states the block lights "are status lights for people and are not signals" (owner, M-14, D-244). | P263:198-199
- [F005] D-670: "the track signals do not actually control the logic"; the command station's response to a stopped Pi is required whether or not the signals are lit. | D-670
- [F006] D-626: automated trains and hand drivers must obey the signals. D-635: while signals are lit, hand driving only from the Pi's Throttle, which refuses a speed above the block's cap. | D-626; D-635
- [F007] Out of scope here, named only where they touch these subsystems: the arm signals at beer-zone barrier arms (D-649, D-651, D-758), the hatch signals, block signals between turnouts (P263 Q10), the street lamps, the track-power lamps of hut 0.

Sources read: every key in the table above, plus `decisions.md` rows D-001, D-210, D-213, D-215, D-228, D-244, D-245, D-305, D-320, D-327, D-330, D-387, D-395, D-396, D-397, D-400, D-408, D-412, D-413, D-421, D-448, D-456, D-489, D-525, D-526, D-527, D-539, D-541, D-554, D-555, D-579, D-581, D-582, D-585, D-587, D-589, D-611, D-614, D-626, D-633, D-635, D-639, D-649, D-651, D-662, D-669, D-670, D-691, D-697, D-701, D-702, D-709, D-712, D-719, D-725, D-726, D-727, D-729, D-731, D-735, D-736, D-738, D-742, D-758, D-759, D-765, D-824. Earlier fact sheet `review/stakeholder-report-print/facts/block-lights.md` was used as a lead only; every fact taken from it was re-read at its primary source.

---

## 2. Hardware

### 2.1 Signal arrangement per turnout (C1)

- [F008] D-725 (latest on this topic, 2026-12-25) fixes the forms: entry signal = high mast, two sets; main signal = high mast, one set, A plate; siding signal = short mast, one set; 12 lights per turnout, as D-396. It amends D-245 ("every location can show every aspect") and replaces P263 2.1 (three heads everywhere). | D-725
- [F009] D-725: P263 and `cror_aspects.py` need their own change and approval for this. | D-725
- [F010] D-725: no socket in the mast foot; wires go to the turnout box. | D-725
- [F011] D-725: on drawings the signals are named entry, main and siding, not F, M and S. | D-725
- [F012] D-719: 5 mm LEDs are confirmed for the signals, with a yellow light. | D-719
- [F013] Signal locations per turnout (P263 naming): `<turnout>F` on the trunk side before the points; `<turnout>M` on the straight leg before the clearance point; `<turnout>S` on the diverging leg before the clearance point. | P263:192-196
- [F014] Where two turnouts are joined directly (crossover), no signals stand between them; the route through both is governed by the signal before the first. | P263:1057-1058
- [F015] Where two turnouts stand toe to toe, the full-size phase 1 draft leaves out four F signals; the check says "up to three" masts per turnout. | CHK:42
- [F016] A turnout laid for a later phase gets a signal that is always red toward the unbuilt part (D-712, D-727). | D-712; D-727
- [F017] D-396 sizing: 4 three-lamp heads per turnout and 4 block lights per turnout on the node (lights 2 to 5). | D-396

### 2.2 Signal hardware table (C1, one turnout)

| Id | Part | Model or part number | Qty per turnout | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| F018 | Entry mast housing, two sets of 3 lights | `housing2` in MASTS; head 8.6 mm wide, 51.9 mm tall, 7.0 mm deep plus visors | 1 | trunk side, before the points | DESIGNED (draft CAD, not printed) | MASTS:1-3, 16-24 (head_h(2) computed here from the file's formula) |
| F019 | Main mast housing, one set | `housing1`; 26.8 mm tall | 1 | straight leg | DESIGNED | MASTS:23, 92 (computed here) |
| F020 | Siding mast housing, one set | `housing1` | 1 | diverging leg | DESIGNED | MASTS:92 |
| F021 | Back covers | `cover2` (entry), `cover1` (main, siding), 1.2 mm | 3 | behind each housing | DESIGNED | MASTS:21, 46-49 |
| F022 | High mast tube | `mast_high`: 4.0 mm OD, 2.6 mm bore, 52.5 mm long (45 mm visible) | 2 (entry, main) | between foot and housing | DESIGNED | MASTS:26-27, 50, 96 (length computed here: 45 + 3.5 + 4) |
| F023 | Low mast tube | `mast_low`: 22.5 mm long (15 mm visible) | 1 (siding) | as above | DESIGNED | MASTS:27, 97 (computed here) |
| F024 | Foot (equipment case) | `foot`: 16 x 22 x 15 mm, holds the resistor board | 3 | on the base | DESIGNED | MASTS:28, 51-58 |
| F025 | Base | `base`: 16 x 38 mm plate 2 mm plus 4 mm lip; two 3.4 mm holes for M3 screws; 2 x 14 mm slot for the flat cable | 3 | screwed to the shelf | DESIGNED | MASTS:28, 59-66 |
| F026 | A plate | `a_plate`: 8.6 x 8.6 mm with raised A, clips to mast | 1 (main) | on the main mast | DESIGNED | MASTS:68-75 |
| F027 | Resistor board in the foot | 12.4 x 18.4 x 1.2 mm, 6 positions at 2.54 mm | 3 | inside each foot | DESIGNED | MASTS:77-78 |
| F028 | Printed parts per turnout | 16, laid out on 150 x 110 mm | 16 | print plate | DESIGNED | CH60:13 |
| F029 | Assembled heights | entry 113.9 mm, main 88.8 mm, siding 58.8 mm above the shelf | | | computed here from MASTS:114-115 formulas | MASTS:114-115 |
| F030 | LEDs | 5 mm, red, yellow, green; model not selected | 12 (6 entry, 3 main, 3 siding) | in the housings | NOT KNOWN (model); size decided | D-719; D-725; HUT:105; MECH5 page.py:33 ("LEDs not selected") |
| F031 | LED model dimensions used in CAD | body 5.0, rim 5.8, rim 1.0 thick, length 8.6 mm; "MEASURE ONE FIRST" | | | DESIGNED (placeholder) | MASTS:13-14 |
| F032 | Colour order in a set | green top, yellow middle, red bottom | | | PROPOSED | M:TSR:105; SIG:48 |
| F033 | Series resistor | 470 ohm start value, one per light, chosen on the bench per colour | 12 | mast foot board | PROPOSED | SIG:120, 142-150; HUT:106 |
| F034 | Conductors in the mast | 30 AWG (0.05 mm2); entry 7 (1 common +5 V, 6 lamps); main and siding 4 | | inside the mast tube | PROPOSED | WIRE:5, 36 |
| F035 | Cable mast foot to hut | flat ribbon, 28 AWG (0.08 mm2), 1.27 mm pitch; entry 10 conductors, main and siding 5 | 3 | through a 14 mm shelf hole | PROPOSED | WIRE:5, 38; MASTS:7 |
| F036 | Strain relief | cable tie round the flat cable inside the foot, cannot pass the slot | 3 | foot | PROPOSED | MASTS:7-8; WIRE:31, 38 |
| F037 | Lamp terminal board in the hut | not designed | 1 | turnout hut | NOT KNOWN | HUT:114 (H-P53) |
| F038 | Ribbon hut board to lamp plug | 20-way ribbon with IDC sockets, about 0.5 m per node | 1 | inside hut | PROPOSED | OVAL:244 (item 67) |
| F039 | Lamp plug on controller box | 2 x 10 boxed IDC header: fused +5 V and 16 returns | 1 | node box | PROPOSED | OVAL:559 |

- [F040] The older printed design on main (one post, three 3-light heads P, M, S, 9 LEDs, common cathode, 2 x 5 keyed plug at the foot, resistors under the table, hot glue) is a design draft that waited for the owner on look and LED size. | M:TSR:3-15, 23-29, 50-85
- [F041] P263 5.4: a three-head mast would be a new print; the CAD on main has the one-head and stacked heads. | P263:1180-1181
- [F042] Mast distance to track (nearest mast edge to track centre, NMRA RP-7.3 HO): 32 mm straight; on 22 in curves 45 mm inside, 50 mm outside. | SIG:219; CHK:36

### 2.3 Turnout hut parts that serve the lamps (C1 and C2)

| Id | Part | Model | Qty per hut | Function for lamps | Status | Source |
|---|---|---|---|---|---|---|
| F043 | Controller | Keyestudio KS0002 Mega 2560 R3 | 1 | drives D37 to D48, D49, A0, A1 | DESIGNED: "APPROVED, not ordered" in OVAL; Mega is the working assumption, Mega or Nano reopened for the report | OVAL:183 (item 25); D-408; D-539 |
| F044 | Shield | Keyestudio KS0006, power jumper removed | 1 | connection board | DESIGNED | OVAL:184 (item 26) |
| F045 | Lamp drivers | Toshiba TBD62083APG, 8-channel sink DMOS, P-DIP18 | 2 (signals and block lights) | sink lamp current | DESIGNED: "APPROVED (10)" in OVAL; none in hand | OVAL:203 (item 43); HWC:129; D-408; D-489 (tags `...-DRV-01`, `-DRV-02`) |
| F046 | Third lamp driver | TBD62083APG | 1 | street lamps; output 17 for a second block | PROPOSED; not on the hut parts list | HUT:104 (H-P43); FSC:118 |
| F047 | Keep-alive relay K-KA | Omron G2R-2 DC5, 2 poles, 5 A | 1 | pole 1 switches the accessory 5 V rail (lamps); pole 2 rest contact feeds light 5 | DESIGNED: TO BUY, on no order list | OVAL:188 (item 30); HUT:74 (H-P17); HWC:128; D-729 |
| F048 | Keep-alive timer | TI CD74HC123E | 1 | holds K-KA in while pulsed | DESIGNED: TO BUY | OVAL:191 (item 33) |
| F049 | Undervoltage cut-off | TI TL7705ACP, 4.46 to 4.64 V | 1 | resets the timer on low logic 5 V | DESIGNED: TO BUY | OVAL:192 (item 33a) |
| F050 | Coil switch for K-KA | 2N7000 (check advises the low-resistance coil MOSFET instead) | 1 | drives K-KA coil | DESIGNED | HUT:281-282 (H-051, H-052); HUT:771 |
| F051 | 5 V regulators | Murata OKI-78SR-5/1.5-W36-C, 1.5 A | 3 | no. 2 = accessory rail (lamps) | DESIGNED: 5 approved, 8 more for the oval | OVAL:190 (item 32); OVAL:315-317 |
| F052 | Lamp fuse | radial polymer resettable, 0.5 A hold in OVAL; 0.25 A advised | 1 | lamp +5 V | NOT KNOWN (part not selected, U-42) | OVAL:207 (item 46), 328; HUT:87 (H-P29); HWC:55 |
| F053 | 12 V input fuse | 2 A fast blow, 5 x 20 mm, in a 2-way fuse block at the supply | 1 per node | hut supply | DESIGNED: TO BUY | OVAL:205-206 (items 45, 45a), 302 |
| F054 | Reverse-polarity diode | Schottky, 3 A, 40 V, axial | 1 | hut input | NOT KNOWN (not selected) | OVAL:208 (item 47) |
| F055 | 12 V supply | MEAN WELL GST40A12-P1J, 12 V 3.34 A, C14 inlet | 1 per 2 huts | hut supply | DESIGNED: two decided (D-633); none in hand per HWC | OVAL:217 (item 50); D-633; HWC:131 |
| F056 | DCC taps | 6N137 with 2 x 510 ohm 0.5 W flameproof, 1N4148, 1 kohm pull-up, 0.1 uF, tap fuse | 2 | DCC-A = commands and aspects; DCC-B = far district proof | DESIGNED: TO BUY | OVAL:195 (item 35); OVAL:398-399 |
| F057 | Hut enclosure | two-storey signal tower, 48 x 236 x 97 mm, beside a single track | 1 | holds the above | PROPOSED; "None of these pages is in the report until the host says so" | D-736 |

### 2.4 Block light hardware (C2)

Latest decided content: D-729 (sixth light P, light 5 circuit), D-731 (colours), D-735 (open items designed on paper, "being checked, not approved"). Main's `docs/block-lights.md` predates all three.

| Id | Part | Model | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| F058 | Fixture, fourth draft | head 60 mm wide, 12 mm box height, 7 mm deep; six 5 mm lights P, 1, 2, 3, 4, 5; hood on every light; sign with block, line, mile; foot as an equipment case | 1 per block | trackside, on the turnout-signal mast and base | DESIGNED (draft, not printed or tested) | BL4:1-14, 19-24, 45; BLK:56 |
| F059 | Fixture mast and base | `mast_low` (test table) or `mast_high` (shelf at 2.3 m), and `base`, from MASTS | 1 each per block | under the head | DESIGNED | BL4:13-14; BLK:56 ("Height 50 or 75 mm, nominal") |
| F060 | Fixture on main (older) | one-piece body: head 53.2 x 10 x 13 mm, base 55.2 x 18 x 2.4 mm, five 5 mm holes, two 2.2 mm screw holes, 6 mm wire hole | 1 per block | screwed to the table | DESIGNED (merged as PR 118; replaced by BL4 per its own note) | M:BLS:25-59; M:BLR:23-24; BL4:9 |
| F061 | Light P | lunar white (D-731); "cool white" on BLK | 1 per fixture | left end | NOT KNOWN (LED model) | D-731; BLK:7; BL4:2-4 |
| F062 | Light 1 (current) | red | 1 | | NOT KNOWN (model) | D-731; BLK:8 |
| F063 | Light 2 (sensor) | red | 1 | | NOT KNOWN | D-731; BLK:9 |
| F064 | Light 3 (logic) | white | 1 | | NOT KNOWN | D-731; BLK:10 |
| F065 | Light 4 (computer lost) | yellow | 1 | | NOT KNOWN | D-731; BLK:11 |
| F066 | Light 5 (controller lost) | yellow, self-flashing | 1 | right end | NOT KNOWN (type not chosen) | D-731; D-729; HUT:108 (H-P47); HUT:789 |
| F067 | Resistors | 470 ohm for P and lights 1 to 4 (5 in the foot); light 5: 220 ohm in the hut, "to be tested" | 6 | foot board; hut | PROPOSED | BLK:66; D-735; BL4:7-8; HUT:106 |
| F068 | Mast conductors | 9 conductors, 30 AWG: P and 2 to 4 share +5 V; lights 1 and 5 have a pair each | | mast | PROPOSED | BL4:7; BLK:58 |
| F069 | Cable to hut | ribbon, 28 AWG, 6 conductors, one 0 V | 1 | shelf to hut | PROPOSED | BLK:66 |
| F070 | Light 1 pair | 28 AWG pair to the BD20 | 1 | fixture to BD20 | PROPOSED | BLK:73 |
| F071 | Block detector | NCE BD20, one per block | 1 per block | in the turnout box nearest its block's feeder (D-456) | BOUGHT: 4 in hand, 3 more bought by the host (D-697) | D-213; D-456; D-697; HWC:126 |
| F072 | LED kit | Amazon B073QMYKDM (owner: "these are the lights we have") | qty unknown | | BOUGHT (acquired 2026-12-11); size, colours, Vf, current unknown | M:INV:2094-2104 |
| F073 | Tag rule | L, block, colour, number, for example `L-B5-W-01`; colour letters R, Y, G, U, W, M | | | DESIGNED (decided tag rule) | D-448; M:TAG:8-26 |

- [F074] Main's inventory still lists lights 2 to 5 as planned rows on board "?", controller not decided, no pins held, and the colours white and red. | M:INV:2042-2091
- [F075] Main's inventory still lists `signal_heads` (12 red/green block-entrance heads on PCA9685s 0x40/0x41) and two PCA9685 signal boards as planned. These belong to the pre-CROR design. | M:INV:174-215, 1824-1834

---

## 3. Power

All paths are paper designs. The newest hut power tree is HUT2:22-25; the newest per-rail loads are OVAL 4.3 (lines 311-334).

### 3.1 Signal lamps (C1)

| Step | Item | Value | Source |
|---|---|---|---|
| [F076] Supply | MEAN WELL GST40A12-P1J, 12 V, 3.34 A, hiccup above 105 %, one per two huts (PSU-A: TC-01, TC-04; PSU-B: TC-02, TC-03 on the oval) | | OVAL:302-303; D-633 |
| [F077] Supply output to earth | must float; metered at commissioning step 15 | | OVAL:302, 366 |
| [F078] 12 V protection | 2 A fast fuse per node at the supply end, in a 2-way 5 x 20 mm fuse block | | OVAL:302; HUT2:23 ("2 A fuse, external"); HUT:227 (H-007) |
| [F079] 12 V wire | oval: 18 AWG pair, up to 3 m; full size: 16 AWG (1.3 mm2) to 27 m for 8 % drop at 1.34 A | | OVAL:242, 302; HUT2:25 |
| [F080] 12 V connector | 2-pin 5.08 mm pluggable screw terminal on the box | | OVAL:302, 552 |
| [F081] Regulator | OKI-78SR-5/1.5 no. 2 (accessory rail), 1.5 A | | OVAL:316; HUT2:24 |
| [F082] Switching device | K-KA pole 1 work contact (OKI no. 2 VOUT to K-KA pin 3 common, pin 4 work contact to the accessory rail) | | HUT:285-286 (H-055, H-056); OVAL:316 |
| [F083] Lamp fuse | resettable, 0.5 A hold (OVAL); change to 0.25 A hold advised because the 0.5 A type trips at about 1.0 A, above the rating of 30 AWG wire; load about 0.1 A | | OVAL:328; HUT:480 (H-205), 780; HWC:55 (S8); FSC:57; WIRE:5 |
| [F084] Lamp connector | 20-pin IDC lamp plug: one +5 V and 16 returns | | OVAL:559 |
| [F085] Hut wiring | 20-way ribbon, 28 AWG, about 0.5 m, to the lamp terminal board | | HUT:481 (H-206); OVAL:244 |
| [F086] Cable to mast | entry: 4 +5 V conductors of 10; main and siding: 2 of 5; 28 AWG flat cable | | HUT:482-485, 511-512, 526-527 (H-207 to H-210, H-236, H-237, H-251, H-252); WIRE:40-42 |
| [F087] Mast | one common +5 V conductor, 30 AWG, to all LED anodes of that mast | | WIRE:36, 38 |
| [F088] Lamp circuit | +5 V, LED anode (common), LED cathode, 470 ohm in the foot, own cable conductor, terminal board, ribbon, TBD62083APG output, chip GND pin 9, hut 0 V | | HUT:487-510 (H-212 to H-235); HUT:541 (H-266); WIRE:43 |
| [F089] What removes power on a stop | the keep-alive: timer stops being pulsed, K-KA opens in about 0.1 s, accessory rail dead, all lamps dark | | OVAL:856 (F13); MECH5 page.py:27; P263:1024-1025 |
| [F090] Low logic voltage | TL7705A opens the keep-alive before or at the Mega's 4.3 V brown-out | | OVAL:857 (F14) |
| [F091] Current per lamp at 470 ohm | red 6.3 mA (2.0 V), yellow 5.5 mA (2.4 V), green 3.8 mA (3.2 V), with the chip's 3.25 ohm | | SIG:142-150 |
| [F092] Red and yellow Vf basis | Vishay TLHR540/TLHY540 typical at 20 mA, 30 mA maximum; green from search results only, UNVERIFIED | | SIG:150 |
| [F093] Lamp load | about 0.1 A calculated (WIRE); OVAL budget 16 lamps x 0.015 A = 0.24 A (assumed current, U-38) | | WIRE:5; OVAL:328 |
| [F094] Accessory rail total | 1.396 A of 1.5 A (93 %) with servo stall 1.00 A assumed, 16 lamps 0.24 A, one coil 0.106 A, wetting 0.05 A; about 1.37 A with 470 ohm lights, before street lamps | | OVAL:316; HWC:76 (F10); HUT:788 |
| [F095] Chip COMMON pin 10 | keep at the lamp +5 V until checked (clamp-diode common) | | TBD:15; HUT:542 (H-267) |

### 3.2 Block lights P, 2, 3, 4 (C2)

| Step | Item | Value | Source |
|---|---|---|---|
| [F096] Supply to switching device | as 3.1: GST40A12, 2 A fuse, OKI no. 2, K-KA pole 1 | | BLK:66 ("+5 V for lights, relay, 0.5 A fuse"); HUT:550 (H-270) |
| [F097] Fuse | shared with the signal lamps (lamp plug +5 V); 0.25 A recommended | | BLK:15; HUT:480 |
| [F098] Cable | ribbon 28 AWG, 6 conductors, one 0 V; mast 30 AWG | | BLK:66, 58; HUT:550-551 (H-270, H-271) |
| [F099] P circuit | lamp +5 V, light P, 470 ohm, 0 V of the hut through the lamp plug | | D-729 ("between the light supply and 0 V"); BLK:71; HUT:552 (H-272) |
| [F100] Lights 2, 3, 4 circuit | lamp +5 V, LED, 470 ohm in the foot, ribbon, TBD62083APG output (driver no. 2), 0 V | | BLK:66-70; HUT:553-561 (H-273 to H-281) |
| [F101] What removes power | K-KA opens: P, 2, 3, 4 dark | | BLK:72; D-729 |
| [F102] Currents | light 2 (red) 6.3 mA, light 3 (white) 3.8 mA, light 4 (yellow) 5.5 mA; P and 2 to 4 together 19 mA | | HUT:550, 554, 557, 560 |

### 3.3 Block light 5 (C2)

| Step | Item | Value | Source |
|---|---|---|---|
| [F103] Supply | logic 5 V (OKI no. 1, always on, "controller, CAN, IR beams, light 5") | | HUT2:24; HUT:289 (H-059) |
| [F104] Switching device | K-KA pole 2: common pin 6, rest contact pin 7; closed when K-KA is released | | D-729; HUT:289-290 (H-059, H-060) |
| [F105] Resistor and fuse | 220 ohm inside the hut ahead of the cable; no fuse; a short draws 5 V / 220 ohm = 23 mA | | D-729; BLK:66; FSC:23, 56 |
| [F106] Return | 0 V of the hut, shared conductor with P in the BLK drawing; check advises its own 0 V conductor | | HUT:563 (H-283), 781 |
| [F107] When lit | K-KA released: program stopped (set to 0.1 s), and at each start; without power all lights dark | | BLK:72; D-729 |
| [F108] Exception recorded | light 5 blinking at each start is an exception to D-320 (all lamps dark at power-up) | | D-729 |
| [F109] Open on paper | a self-flashing LED behind 220 ohm from 5 V may not start, and its current is near the 10 mA minimum of the K-KA contact | | HUT:789 |

### 3.4 Block light 1 (C2)

| Step | Item | Value | Source |
|---|---|---|---|
| [F110] Supply | hut logic 5 V, through a 0.5 A resettable fuse shared with the second BD20 feed, to BD20 terminal 4 | | HUT:403 (H-143), 409; OVAL:402 (L13) |
| [F111] Feed cable | 4-core 24 AWG, up to 1.1 m: 0 V, LOGIC, V+, loop-back | | OVAL:402; BLK:73 |
| [F112] Circuit | BD20 terminal 4 (+), light 1, 470 ohm, BD20 terminal 3 (relay output, closes to terminal 1 when occupied) | | BLK:73; HUT:564-565 (H-284, H-285); M:BL:157-170 |
| [F113] Terminal limits | terminal 3: 150 mA maximum; terminal 4: 5 to 12 V DC | | M:BD20:53-69; M:BL:154-155 |
| [F114] Wire | 28 AWG pair, 30 AWG in the mast | | BLK:73; HUT:564 |
| [F115] Check change | the pair hangs behind the shared 0.5 A fuse: put the 470 ohm at the BD20 screw, or use a 0.25 A fuse for the BD20 feed | | HUT:782; HWC:55 |
| [F116] What removes power | nothing on a controller stop: light 1 runs from the logic rail and the BD20 itself; it goes dark only if the hut has no power | | D-320 (light 1 stays on the BD20); HUT:403 ("live whenever 12 V is on") |
| [F117] Older supply (superseded) | main's doc feeds light 1 from the hut 0 Mega's own 7 to 12 V supply, R1 from 470 ohm at 5 V to 2.2 kohm at 12 V | | M:BL:171-183 |

### 3.5 Logic supply to the drivers

- [F118] TBD62083APG has no supply pin: inputs, outputs, GND and COMMON only. | TBD:11
- [F119] TBD62083APG outputs: 50 V maximum, 500 mA absolute per channel, 400 mA operating with one on. | TBD:122-128
- [F120] TBD62083APG input: on at 2.5 V; off at 0.6 V or less; input current 0.1 mA maximum at 2.5 V; current at 5 V not tabulated. | TBD:14, 186-195
- [F121] TBD62083APG inputs have an internal resistor to GND; a floating Mega pin leaves the output off (item J J-44). Value not published. | TBD:12; P263:167-169

---

## 4. Logic connections

### 4.1 Aspect command path (C1)

| Id | From | To | Medium | States | On break or stop | Source |
|---|---|---|---|---|---|---|
| F122 | EX-RAIL on the CSB1 (the only place a proceed aspect can come from) | turnout controller | `ASPECT(address, code)`, DCC extended accessory packet on the controller's own district track bus | code 0 = 439 Stop; 1 to 29 the other non-DV aspects in rule order; 30, 31 unassigned (shown as 439) | dead district delivers no proceed aspect | P263:944-951, 958-971; D-320; D-412 |
| F123 | district track bus | 6N137 no. 1, pin 2/3 | tap: fuse (32 mA class) in the red leg, 2 x 510 ohm, 22 AWG twisted pair under 0.5 m | LED on = output low | "no DCC: hut reports a dead district, signals red" | HUT:351-355 (H-101 to H-105); OVAL:398 |
| F124 | 6N137 no. 1, pin 6 | Mega D3 (INT5) | board wire, 1 kohm pull-up | DCC-A: commands, CS-MAIN proof | reads high: dead district, signals red | HUT:357 (H-107); OVAL:461 |
| F125 | next district bus | 6N137 no. 2 | second tap | valid packet in the last 250 ms = live | "next district reads dead: entry signal stays red" | HUT:359-363; OVAL:399, 708 |
| F126 | 6N137 no. 2, pin 6 | Mega A12 (PCINT20) | 1 kohm pull-up; pin-change decoder | DCC-B: far district proof only, no command taken | as above | OVAL:483, 708 |
| F127 | Mega firmware | NmraDcc decode on D3 | software | | | OVAL:707 |
| F128 | Controller | CAN (MCP2515, ISO1042) to the Pi (listen-only SH-C30G) | M9 state frame | shown aspect of each head; requirement, firmware not written | Pi latches go stale at 250 ms (OVAL) | OVAL:714, 786, 1396; P263:1010-1011; D-400 |
| F129 | Pi | EX-RAIL latches 244 to 255 | `</ LATCH>` over USB | "head shows proceed": TC-01 F, M, S = 244, 245, 246 ... TC-04 = 253 to 255 | | OVAL:625 |
| F130 | Signal addresses (oval proposal) | | | TC-01 F/M/S = 11/12/13; TC-02 21/22/23; TC-03 31/32/33; TC-04 41/42/43 | | OVAL:118-121; FSC:63 ("node x 10 + 1 to 3") |
| F131 | Address plan rule | | | signal range apart from turnout range, since basic N and extended N reach the same decoder address (N + 3); avoid 2041 to 2044; plan P5-128 open | | P263:979-981 |
| F132 | DCC-EX version | | | `ASPECT()` and `<A>` from 5.2.34; KITT needs 5.2.35 or later; replacement CSB1's version open (H3) | | P263:982-983 |

DCC codes for the aspects KITT uses, computed here by running `CODES` in M:CA:435-441 (pure Python, standard library):

| Id | Rule | Name | Code |
|---|---|---|---|
| F133 | 439 | Stop | 0 |
| F134 | 405 | Clear | 1 |
| F135 | 409 | Clear to Slow | 4 |
| F136 | 411 | Clear to Stop | 6 |
| F137 | 431 | Slow to Clear | 23 |
| F138 | 434 | Slow to Slow | 26 |
| F139 | 435 | Slow to Stop | 27 |
| F140 | 438 | Take or Leave Siding | 29 |

### 4.2 Lamp outputs (C1)

| Id | From (Mega pin) | To | Medium | States | On break or stop | Source |
|---|---|---|---|---|---|---|
| F141 | D37 to D42 | driver no. 1, inputs | board wiring | entry signal, 6 lamps | floating at reset: light off (internal pull-down) | OVAL:479; HUT:170-175, 487-510 |
| F142 | D43, D44 | driver no. 1 | board | main signal green, yellow | as above | HUT:176-177, 514-521 |
| F143 | D45 | driver no. 2 | board | main signal red | as above | HUT:178, 522 (H-247) |
| F144 | D46 to D48 | driver no. 2 | board | siding signal green, yellow, red | as above | HUT:179-181, 529-541 |
| F145 | Pin colour mapping | | | HUT connection rows list D37 entry green (main head), D38 entry yellow, D39 entry red, D40 to D42 the same for the siding head, D43 to D45 main G/Y/R, D46 to D48 siding G/Y/R; the HUT pin table says "Which colour is on which pin is not recorded" and H-258 "Channel and colour order not recorded" | | HUT:170-181, 487-541 |
| F146 | Driver output | lamp conductor | own ribbon conductor | sinks to 0 V when input high; on-resistance 3.25 ohm at most | open conductor: that light dark, "signal shows less than ordered" | HUT:488, 492, 496 (pattern repeats); SIG:132 |
| F147 | D44, D45, D46 | | | Timer5 outputs, used by the Servo library: on and off only, no PWM | | HUT:177-179 |
| F148 | D20, D21 | excluded from lamps | | 10 kohm on-board pull-ups would light a lamp in reset | | OVAL:471; P263:244-246 |
| F149 | D13 | excluded from lamps | | the bootloader drives it (K-9, UNVERIFIED) | | P263:246 |
| F150 | Capacity | | | signals and block lights use 15 of the 16 outputs of two driver chips; street lamps use a third | | WIRE:46 |
| F151 | Pin count | | | 56 of 68 usable pins for one block, 58 with a second block; oval table 54 of 68 | | FSC:100; HUT:208; WIRE:45 |

### 4.3 Cable conductor order (C1)

| Id | Item | Value | Source |
|---|---|---|---|
| F152 | Entry mast cable, conductor 1 to 10 | +5 V, green main, +5 V, green siding, +5 V, yellow siding, yellow main, +5 V, red main, red siding | WIRE:40 |
| F153 | Main or siding mast cable, 1 to 5 | +5 V, green, +5 V, yellow, red | WIRE:42 |
| F154 | Reason | each green lies between two +5 V conductors, to reduce the risk that a crushed cable displays a false green; "Subject to testing" | WIRE:43; MECH5 page.py:15 |

### 4.4 Controller checks before a lamp is lit (C1)

- [F155] Lamps shown = EX-RAIL's aspect AND the controller's permit; the controller can only lower to 439. | P263:950-951, 989
- [F156] The controller shows 439 when: (1) no fresh aspect within the window, and at power-up until the first; (2) the district has no valid decoded packets within its window; (3) the turnout's IR reads fouled or unknown; (4) point position not proven, or aspect speed does not fit the location or the points; (5) code not in the table or never chosen (436 included); (6) 438 with no special instruction, or at a facing signal with points not diverging; (7) points proven at the zone position and code other than 438. | P263:990-1008
- [F157] Code 0 shows 439 with "Stop sent" as its reason; shown aspect and reason are to be reported on CAN in one frame (requirement, not written firmware). | P263:1010-1011
- [F158] Reference model of these rules: `node_shows`, NodeWindow aspect 2.5 s, district 1.0 s, sensors 0.5 s. | M:CA:547-605
- [F159] The controller checks the speed family only: it cannot tell 405 from 409 or 411, or 431 from 434 or 435 (owner question Q17). | P263:1011-1016
- [F160] The controller has no need-11 (zone arm) input. | P263:1018-1022
- [F161] OVAL figures for the oval (stricter): proceed aspects re-sent every 500 ms (250 ms while a route waits); node window 1250 ms; district 250 ms. | OVAL:668, 714, 765, 1396
- [F162] OVAL rule that differs from P263: a head goes from Stop to proceed only when all three beams read clear, but a beam that breaks while the head is at proceed does not put it back to Stop. | OVAL:714
- [F163] D-709: the beam must be clear before a throw, during it and before a signal clears over the turnout; a train holding the route does not lose permission by breaking the beam itself; if point contacts stop showing the turnout set, the train still stops. | D-709

### 4.5 Block light logic (C2)

| Id | From | To | Medium | States | On break or stop | Source |
|---|---|---|---|---|---|---|
| F164 | BD20 terminal 3 | light 1 cathode side (through 470 ohm) | 28 AWG pair | closes to terminal 1 when current is sensed: lit | light 1 dark while occupied | HUT:565 (H-285); M:BD20:53-60 |
| F165 | BD20 terminal 2 (LOGIC) | Mega D32 (first) or D33 (second) | 4-core 24 AWG; 10 kohm pull-up, 0.47 uF at the Mega | LOW = occupied | without the loop-back an open lead reads CLEAR | OVAL:402, 477; OVAL:864 (F21) |
| F166 | Mega D11 or D12 | through 330 ohm, four turns through the BD20 hole, to BD20 terminal 1 | 24 AWG in cable, 30 AWG turns | 20 ms each second while the block reads clear (self-test) | detector reported unproven if it does not read occupied | OVAL:402, 715 |
| F167 | Self-test effect on light 1 | | | "With the block clear, light 1 may flash once per second: BD20 test." | | BLK:73 |
| F168 | Mega D49 | driver no. 2 input, light 2 | board | light 2 = "same BD20 signal, verified by the hut" (D-729: lights 1 and 2 both read the BD20) | floating: light off | HUT:553 (H-273); BLK:9; D-729 |
| F169 | Mega A0 | driver no. 2, light 3 | board | "train plan: a train may be present" | floating: light off | HUT:556 (H-276); BLK:10 |
| F170 | Mega A1 | driver no. 2, light 4 | board | flashing: computer silent or track off | floating: light off | HUT:559 (H-279); BLK:11 |
| F171 | Mega A2 | | | free since D-729 (older files: light 5) | | HUT:189; D-729 |
| F172 | Data for light 3 and "train coming" | main computer, through the rails (DCC), at every change and every 10 s; a status message every 2 s | DCC | after 5 s without a status message, light 4 flashes | | BLK:15; D-735 ("Ron's design, being checked, not approved") |
| F173 | Patterns of lights 2 and 3 | on = train (3: possible); fast flash = train approaching; short pulse = status unknown; dark = no train known | | | "If P is dark or light 4 flashes, the indications must not be relied on." | BLK:60-61 |
| F174 | Second block on one hut | one output from the street lamp driver; both lights 4 share one output; the 20-pin connector is then full | | | | BLK:15; FSC:149 |

- [F175] Older timing (main, superseded hut 0 design): fast blink 0.25 s on, 0.25 s off; wink 0.1 s every 2 s; light 4 blink 0.5 s on, 0.5 s off after 5 s without a line; precedence occupied over about-to-enter over unknown. | M:BL:54-60, 89
- [F176] Older data path (main, superseded): Pi `block_lights.py` sends `L` plus 12 digits over USB to the hut 0 Mega, PCA9685 at 0x46, OE on D4. Code exists on main (`services/pi_services/block_lights.py`, `kitt/layouts/oval-4x8/block_lights.toml`). | M:BL:118-141, 194-200; D-421
- [F177] PQ-408 (block lights 2 to 4, full size) waits for the stakeholder report. | D-582

---

## 5. Sequence

### 5.1 Aspect choice (C1)

- [F178] Every signal shows 439 unless every proceed need is known, fresh and met; stale, missing, unknown, unrecognised or future-dated input counts as not met. | P263:259-262
- [F179] Inputs: 1 route requested; 2 turnouts lined (both point contacts agree, fresh); 3 IR foul check; 4 route locked; 5 blocks clear; 6 districts live; 7 reserved including overlap; 8 no conflict; 9 next signal; 10 special instruction (438 only); 11 zone arm. | P263:288-300
- [F180] Route speed: normal when every turnout on it is straight, Slow when any is diverging. | P263:302-304

| Id | Next signal shows | Normal route | Slow route | Source |
|---|---|---|---|---|
| F181 | 405, 409 or 411 | 405 Clear | 431 Slow to Clear | P263:311-313 |
| F182 | 431, 434 or 435 | 409 Clear to Slow | 434 Slow to Slow | P263:314 |
| F183 | 439, 438, 436, dark, unknown, stale, none | 411 Clear to Stop | 435 Slow to Stop | P263:315 |

- [F184] 438 replaces 431 or 435 only, with need 10 met; on a route into a beer zone it replaces any Slow aspect. | P263:319-321; D-649; D-669
- [F185] Freshness proposals: lined, IR, route lock 2.5 s; block occupancy 2.0 s; district 1.0 s; reservation, conflicts, next signal, 438 authority 2.5 s; zone arm 2.5 s; future reading more than 0.5 s ahead is a clock fault; no limit above 10 s. | P263:333-344
- [F186] Refresh: DCC-EX sends each accessory packet as a short burst and never refreshes it; EX-RAIL must resend in a loop; about 8 ms per extended packet, about 31 ms per burst; oval 12 locations about 0.4 s per cycle; full layout 42 at most about 1.3 s; proposed refresh 1 s (oval), 2 s (full); node window 2.5 refresh periods. UNVERIFIED, bench check. | P263:1029-1040

### 5.2 Aspects each signal can show under D-725 (C1)

Lamps listed upper set / lower set; "f" = flashing.

| Id | Signal | Lamps | Rule | Source |
|---|---|---|---|---|
| F187 | Entry | R / R | 439 Stop | FIG:90; P263:114 |
| F188 | Entry | G / R | 405 Clear | FIG:90; P263:74 |
| F189 | Entry | Y / R | 411 Clear to Stop | FIG:90; P263:80 |
| F190 | Entry | Y / Y | 409 Clear to Slow | FIG:90; P263:78 |
| F191 | Entry | R / G | 431 Slow to Clear | FIG:90; P263:103 |
| F192 | Entry | R / fY | 435 Slow to Stop | FIG:90; P263:110 |
| F193 | Entry at a beer siding | R / fR | 438 (creep in) | FIG:145; P263:113; SIG:65 |
| F194 | Main (A plate) | R | 439 | FIG:99-100 |
| F195 | Main | G | 405 | FIG:99 |
| F196 | Main | Y | 411 | FIG:99 |
| F197 | Siding (short mast) | R | 439 | FIG:107 |
| F198 | Siding | G | 431 | FIG:107; P263:225-226 |
| F199 | Siding | fY | 435 | FIG:107; P263:225-226 |
| F200 | Siding at a beer siding | fR | 438 | P263:225-226, 231-232 |
| F201 | Any signal wholly dark | | read as 439 (CROR 27(a)) | P263:165-166; FIG:69 |

- [F202] Under the D-396 count: 434 is never shown (the facing and siding-leg signals show 435); 409 is not shown at the main-leg signal (411 instead); any Slow route at a main-leg signal always shows 439 and cannot be signalled; the oval has no such route. All fall back to a more restrictive aspect. | P263:212-226
- [F203] The one-head main-leg signal needs an A plate, or its red reads 437 Stop and Proceed; showing 405 and 411 under a permanent A plate is KITT's reading, UNVERIFIED as CROR intent. | P263:228-230
- [F204] The short-mast siding-leg signal uses plateless one-lamp forms and never shows steady yellow, so needs no plate. | P263:231-232
- [F205] Flash rate: CROR states none; proposed 1 s on, 1 s off, all flashing lamps on one node in step (owner question Q3). | P263:174-176
- [F206] One lamp per head; two lamps in one head never lit together. | P263:163-164
- [F207] Power-up: every lamp dark, then 439 on every head until a fresh aspect arrives (D-320). | P263:173; D-320

### 5.3 State table for one entry signal (C1)

Source: MECH5 page.py:20-25 (Ron paper design, drawn for the host; not approved as a design).

| Id | Step | Points | Beams; detector | Code on the rails | Hut at the signal | Entry signal shows |
|---|---|---|---|---|---|---|
| F208 | No route | any | any | 0, Stop | Stop | red over red |
| F209 | Points moving | locked, unproven | clear; clear | 0, Stop | Stop | red over red |
| F210 | All proven, next at Stop | locked, proven | clear; clear | 411 | agrees | yellow over red |
| F211 | Next signal clears | locked, proven | clear; clear | 405 | agrees | green over red |
| F212 | Train passes | locked, proven | dark (broken); clear | 405 | agrees: beam no longer counts | green over red |
| F213 | Train in the block | locked, proven | any; occupied | 0: block not clear | Stop | red over red |

- [F214] Oval route step 4: the route sends every proceed aspect of its path, waits 250 ms, and moves on when every head latch is set; after eight rounds (2 s) it ends with event 21. | OVAL:677
- [F215] Oval route ending: STOP, 3 s delay, Stop to its heads, free the move lock. | OVAL:681
- [F216] Node start-up on the oval: lamps dark at start, then Stop. | OVAL:714

### 5.4 Block light sequence (C2)

- [F217] Power on: K-KA released, so light 5 flashes; once the program pulses the keep-alive, K-KA pulls in, P lights, light 5 goes dark, lights 2 to 4 follow the program. | BLK:72; D-729
- [F218] Program stops: K-KA releases (0.1 s), P dark, lights 2 to 4 dark, light 5 flashes. | BLK:72
- [F219] No power: all lights dark (light 1 included, since its BD20 feed is the hut logic rail). | BLK:72; HUT:403

---

## 6. Failure cases stated in a source, and what is not covered

### 6.1 Signals (C1)

| Id | Failure | Result stated | Source |
|---|---|---|---|
| F220 | Controller hangs or resets | keep-alive times out in about 100 ms; servo, lamps, frog-enable drop together | OVAL:856 (F13) |
| F221 | K-KA contact welds | a hung node keeps its lamps as they were; found at the next start (D29 readback) | OVAL:876 (F33); MECH5 page.py:27; P263:170-172 |
| F222 | Accessory rail lost | lamps dark | OVAL:858 (F15) |
| F223 | DCC tap B open | that node's F head stays at Stop by its own check | OVAL:866 (F23) |
| F224 | Aspect packet lost while moving | head falls to Stop only after 1250 ms with no aspect | OVAL:867 (F24) |
| F225 | Command station main loop hangs with power on | proceed aspects are no longer refreshed, heads fall to Stop after 1250 ms; trains run on at last speed | OVAL:868 (F25) |
| F226 | Lamp conductor open | that light dark, "signal shows less than ordered" | HUT:488-541 |
| F227 | One +5 V conductor open | other +5 V conductors still feed the mast | HUT:482-485 |
| F228 | Lamp conductor touches 0 V (P5-122) | that lamp lights, green included, and nothing notices | SIG:138; CHK:56; MECH5 page.py:31 ("Not covered") |
| F229 | Green bridged to +5 V | stays dark | CHK:68 |
| F230 | +5 V bridged to 0 V | lamp fuse trips, signal dark = Stop | CHK:67; HUT:480 ("all signals and block lights 2 to 4 and P dark") |
| F231 | Burnt-out LED | cannot be sensed by the planned drivers; no lamp current measured | P263:177; MECH5 page.py:31 |
| F232 | CROR 27(b) with some lamps out | a movement may pass at Slow through turnouts, prepared to stop at the next signal; exception for a lone steady bottom yellow, read as Restricting | P263:178-183 |
| F233 | KITT automatic moves | do not read lamps; a burnt-out lamp changes no EX-RAIL decision | P263:183-185 |
| F234 | Wrong code of the same speed family | passes the controller; "Every signal and route is tested once with the real program" | P263:1011-1016; MECH5 page.py:30 |
| F235 | Signal behind not yet told that the next signal dropped | may show 405 or 409 for up to the progression window (CAN report, Pi relay, input 9 staleness 2.5 s, next refresh) | P263:271-278 |
| F236 | Keep-alive timer closes K-KA with no program running (D7 floats in reset) | lights could stay powered; fix 10 kohm D7 to 0 V | HWC:52 (S5); HUT:765 |
| F237 | Cable test | "Test the cable. A damaged cable must not show a false green." (open task) | CH60:20 |

### 6.2 Block lights (C2)

| Id | Failure | Result stated | Source |
|---|---|---|---|
| F238 | Lamp +5 V conductor open | P and 2 to 4 dark: "P dark means do not trust it" | HUT:550 (H-270) |
| F239 | Shared 0 V of P and light 5 open | both warning lights dark; change: own 0 V for light 5 | HUT:552, 563, 781 |
| F240 | Light 5 wire open | light 5 dark: a stopped hut is not shown | HUT:562 (H-282) |
| F241 | BD20 feed open | light 1 dark; detector still works | HUT:403 (H-143) |
| F242 | Light 1 return open | light 1 dark while occupied | HUT:565 (H-285) |
| F243 | Lamp supply failure, older design | "dark" read as "known clear" while trains stand: audit AUD-D1-11 asks for a lit sign for clear or an independent supply for the lost-controller light, and a fixture label that dark is not proof of clear | AUD:1927-1932 |
| F244 | B1 BD20 read OCCUPIED with no loco (2026-12-09/10), cause never found | light 1 on B1 may be lit with no train | M:BL:189-191 |
| F245 | Powering BD20 terminal 4 may change LOGIC (not in the manual) | measure terminal 2 to 1 in both states before joining to a 5 V pin; powered test under the power ban | M:BL:184-188 |

### 6.3 Not covered (stated)

- [F246] Wrong code of the same speed; green conductor on bare 0 V; burnt lamp. | MECH5 page.py:30-31
- [F247] Hand throw that does not go through EX-RAIL (Q5) and turnouts another controller leads over (Q11): protected by the node refusal or EX-RAIL reservation only. | P263:466-481
- [F248] Residual risk of a welded relay contact leaving a hung controller lit. | P263:170-172, 1110-1112

---

## 7. Conflicts between sources

| Id | Topic | Older | Newer (wins) | Source |
|---|---|---|---|---|
| F249 | Lights per location | P263 2.1: three heads of three lamps at every location, 27 per turnout (2026-12-23) | D-725: entry two sets, main one set with A plate, siding short mast one set, 12 per turnout (2026-12-25) | P263:128-139; D-725 |
| F250 | Reference code heads | M:CA `HEADS = 3`, stop R/R/R | D-725 requires its own change; not done | M:CA:47; D-725; CHK:41 |
| F251 | Mast arrangement | SIG (2026-12-24): every mast two heads, top = main, bottom = siding, always-lit red on M and S | D-725 forms | SIG:8-12, 41-46; D-725 |
| F252 | Plug at the mast foot | M:TSR: plug-in mast with 2 x 5 header; SIG: plug-in mast | D-725: no socket, wires to the turnout box | M:TSR:28-29; SIG:12; D-725 |
| F253 | LED common side | M:TSR: common cathode, driver sources current | SIG, WIRE: common anode, TBD62083APG sinks | M:TSR:63-64; SIG:130-132; CHK:49 |
| F254 | Resistor place | M:TSR: under the table | SIG, WIRE: mast foot board | M:TSR:59, 85; SIG:120-128; WIRE:38 |
| F255 | LED size | M:TSR and OVAL item 44: 3 mm placeholder | D-719: 5 mm for signals | M:TSR:38-41; OVAL:204; D-719 |
| F256 | Aspect source | PR 121 (copies PR 129): Pi sends `ASPECT <signal> <aspect>` to the hut | D-320 and P263 4.1: EX-RAIL sends DCC packets; neither Pi nor KITT LINK sends aspects | P121 diff; D-320; P263:944-946 |
| F257 | Signal driver | D-320, D-387, D-397: one PCA9685 lamp driver per controller | D-408: plain pins through TBD62083APG, no PCA9685 (working assumption); lamp driver choice KQ-1 waits for the report (D-585) | D-320; D-408; D-585 |
| F258 | Timing | P263 4.4: refresh 1 s, window 2.5 s, district 1.0 s | OVAL: re-send 500 ms (250 ms waiting), window 1250 ms, district 250 ms (OVAL calls its figures the stricter; OVAL is a draft) | P263:1036-1038; OVAL:1396 |
| F259 | On-screen signals | M:LS: block-entrance lamps RED/YELLOW/GREEN from `block_signals` (package not on main) | P263 CROR design | M:LS:1-22; P263 |
| F260 | Full-size plan | M:FSL: signal heads at every block entrance, logic in `block_signals` | D-305, D-320, P263 | M:FSL:233-235 |
| F261 | Block light count and colours | M:BL: five lights, three white then two red | D-729 adds P; D-731: 1 and 2 red, 3 white, P lunar white, 4 and 5 yellow | M:BL:37-48; D-729; D-731 |
| F262 | P colour | D-729: blue | D-731: lunar white; BLK says "cool white" | D-729; D-731; BLK:7 |
| F263 | Light 5 circuit | M:BL: self-flashing LED on a PCA9685 channel sunk; PCA9685 0x46 design | D-729: always-on 5 V over K-KA pole 2 rest contact, resistor in the box; A2 free | M:BL:93-100, 226-240; D-729 |
| F264 | Light 2 meaning | M:BL: Pi/Arduino detection says occupied | D-729: lights 1 and 2 both read the BD20; BLK: "same BD20 signal, verified by the hut" | M:BL:45; D-729; BLK:9 |
| F265 | Light 1 supply | M:BL: hut 0 Mega's 7 to 12 V supply | OVAL and HUT: turnout box logic 5 V (D-587 puts detectors on the turnout Megas) | M:BL:171-179; OVAL:402; D-587 |
| F266 | Who drives lights 2 to 5 | M:BL main body: hut 0 Mega, PCA9685 0x46 | D-320, D-421: the turnout controller | M:BL:194-200; D-320; D-421 |
| F267 | Lamp fuse | OVAL: 0.5 A | HWC, HUT, FSC, BLK: 0.25 A recommended (not decided) | OVAL:328; HWC:55; BLK:15 |
| F268 | Fixture height | M:BLR/M:BLS: LED centres 28 mm above the table | BL4 on turnout mast: 50 or 75 mm nominal | M:BLR:23; BLK:56 |
| F269 | Block light count on the oval | M:INV: one fixture per block, 6 | D-396: 4 per turnout; oval boxes have outputs for one fixture each, two boxes serve two blocks | M:INV:2049-2050; D-396; BLK:15 |
| F270 | Mast head width | SIG: 8.2 mm | MASTS: 8.6 mm (`head_w`) | SIG:217; MASTS:17 |
| F271 | D-581 (b) | D-581: place district gaps so no signal leads across a boundary | P263 5.2: not possible by gap placement alone with a signal on every leg; every oval facing signal leads into a booster district; options Q9 | D-581; P263:1059-1076; OVAL:125 |

---

## 8. Not known (and who finds out)

| Id | Item | Status | Who |
|---|---|---|---|
| F272 | LED model for each colour (signals and block lights), forward voltage, current, viewing angle | NOT KNOWN | host (measure one from kit B073QMYKDM or name a purchase), then hatch/signal designer (Ron) | 
| F273 | Whether the host's 5 mm LEDs are kit B073QMYKDM | NOT KNOWN (CHK:73) | host |
| F274 | Self-flashing LED type for light 5, start-up at 220 ohm, current | NOT KNOWN (HUT:789) | coordinator to propose, bench test |
| F275 | Final resistor values per colour | NOT KNOWN (bench) | bench test |
| F276 | Lamp fuse part and hold value (0.5 A or 0.25 A) | NOT KNOWN (OVAL item 46, U-42) | coordinator, host decision |
| F277 | Driver chip channel of each lamp and colour per Mega pin | NOT KNOWN (HUT:170-181, 541) | hut designer (Ron) |
| F278 | Pin positions in the 20-pin lamp plug and the terminal board design | NOT KNOWN (HUT:114) | hut designer |
| F279 | Lamp driver final choice (KQ-1) and controller board (Mega or Nano, one per turnout or per pair) | waits for the D-525 report (D-585, D-539) | host |
| F280 | P263 rewritten for D-725 and `cror_aspects.py` changed and approved | not done (D-725) | coordinator, host approval |
| F281 | DCC-EX version on the replacement CSB1 (5.2.35 or later) | NOT KNOWN (H3, P263:983) | coordinator, bench |
| F282 | Address plan P5-128 | open (P263:981) | coordinator |
| F283 | Bench values: packets per burst, track time, node window, lamp flashing, keep-alive lamp rail | not measured (P263:1178) | bench |
| F284 | Whether a crushed ribbon can still show a false green with the WIRE conductor order | "Subject to testing" (WIRE:43); CH60:20 | bench |
| F285 | Flash rate (Q3), Slow step (Q4), and owner questions Q1 to Q18 of P263 | open (P263:1183-1285) | host |
| F286 | Signals at the triangle and the wye, at beer sidings, at arms and hatches | not designed (CH60:22; P263:889-892; CHK:44) | coordinator, arm and hatch designers |
| F287 | Wye logic: the reversing leg proof; signal software refuses a wye on purpose | not designed (SIG:109; P263:1086-1087) | coordinator |
| F288 | Exact positions of masts and fixtures beside each track (room side or wall side), wire lengths | NOT KNOWN | layout designer, measured on site |
| F289 | Hut box and lamp terminal board mechanical design | not designed (OVAL item 48a; HUT:114) | hut designer |
| F290 | Whether K-KA pole 2 (light 5) reliably indicates pole 1 (lamp rail) open: the check states for K-SV that the G2R-2 is not force-guided, so pole 2 does not prove pole 1; not stated for K-KA | NOT KNOWN | hut designer, check |
| F291 | Whether the BD20 is fast enough for the 20 ms self-test (release time not published) | NOT KNOWN (OVAL:715, U-29) | bench |
| F292 | Number of block light fixtures on the full layout and on the oval (6 blocks, outputs for 4) | not decided (M:INV:2050; BLK:15) | host |
| F293 | Whether D-725 (no plug at the foot) applies to block lights; BL4 assumes yes | not decided (BL4:12) | host |
| F294 | Whether the fourth-draft block light row reads P, 1 to 5 left to right from the aisle (the third draft was found mirrored) | not checked in this sheet (BL4:20; facts/block-lights.md lead) | hatch/signal designer to render a front view |
| F295 | Data path for lights 3 and 4 and "train coming" (DCC every change and every 10 s, status every 2 s) | proposed, not approved (D-735; D-582 PQ-408) | host |

---

## 9. Proposed connection diagrams (one page per subsystem)

Legend: `===` power, `---` logic, `~~~` track (DCC). Boxes are devices. Values are the paper design values cited above.

### 9.1 C1: signals at one turnout (landscape page)

```
 WALL 120 V
   |
 [GST40A12-P1J 12 V 3.34 A] (1 per 2 huts)
   ||  2 A fast fuse, 18 AWG (oval, <=3 m) / 16 AWG (full, <=27 m)
   ||  2-pin 5.08 mm plug, Schottky
 +=================== TURNOUT HUT ======================================================+
 | [OKI no.1 5 V logic]===[Mega KS0002 + KS0006]   [OKI no.2 5 V accessory]              |
 |        ||                 |  D7 pulse                ||                                 |
 |        ||                 +---->[CD74HC123E]-->[2N7000]-->(K-KA coil)                 |
 |        ||   [TL7705A]--reset-->^                     ||                                 |
 |        ||                                     (K-KA pole 1 work contact)               |
 |        ||                                            ||                                 |
 |        ||                                   [0.5 A (0.25 A advised) PTC]              |
 |        ||                                            ||  lamp +5 V                      |
 |   D37..D44 -----> [TBD62083APG no.1] O1..O8 ---+     ||                                 |
 |   D45..D48, D49, A0, A1 --> [TBD62083APG no.2] O --+ ||                                 |
 |        (pin 9 GND to hut 0 V; pin 10 COMMON to lamp +5 V)                               |
 |                                   [20-pin IDC: +5 V + 16 returns]                       |
 +=================================|=====================================================+
            20-way ribbon 28 AWG ~0.5 m
                         [lamp terminal board]
          |                       |                         |
   10-cond flat 28 AWG     5-cond flat 28 AWG       5-cond flat 28 AWG
   (+,G,+,G,+,Y,Y,+,R,R)   (+,G,+,Y,R)              (+,G,+,Y,R)
          |                       |                         |
   [ENTRY foot: 6 x 470R]  [MAIN foot: 3 x 470R]    [SIDING foot: 3 x 470R]
   7 x 30 AWG in mast      4 x 30 AWG               4 x 30 AWG
   [2 sets G/Y/R, common +] [1 set + A plate]       [1 set, short mast]

 DCC (aspects):  CSB1 EX-RAIL ASPECT(addr,code) ~~~ own district bus ~~~ tap (fuse, 2x510R) ~~~ [6N137 no.1] --- D3
                 next district bus ~~~ tap ~~~ [6N137 no.2] --- A12 (live proof only)
 Report:         Mega --- MCP2515/ISO1042 --- Cat5e CAN --- SH-C30G (listen-only) --- Pi --- latches 244..255 in EX-RAIL
 Stop:           program stops -> no D7 pulse -> K-KA opens ~0.1 s -> lamp +5 V dead -> all lamps dark = 439 (CROR 27(a))
```

### 9.2 C2: block lights for one block (landscape page)

```
 [Hut logic 5 V, OKI no.1, always on]
    ||--- 0.5 A PTC (shared) === 4-core 24 AWG <=1.1 m === [BD20 term 4 (+V)]
    ||                                                      [BD20 term 3] <-- 470R <-- light 1 (red) <-- term 4
    ||                                                      [BD20 term 2 LOGIC] --- 10k pull-up, 0.47 uF --- Mega D32/D33
    ||                                                      [BD20 term 1] === hut 0 V
    ||                                     Mega D11/D12 --- 330R --- 4 turns through BD20 hole (20 ms each s)
    ||
    ||=== (K-KA pole 2: pin 6 common -> pin 7 rest) --- 220R (in hut) === light 5 (yellow, self-flashing) === 0 V
 [Hut accessory 5 V, OKI no.2] === (K-KA pole 1) === 0.5 A (0.25 A advised) PTC === lamp +5 V
    lamp +5 V === light P (lunar white) --- 470R --- 0 V
    lamp +5 V === light 2 (red)    --- 470R --- [TBD no.2 out] <--- Mega D49
    lamp +5 V === light 3 (white)  --- 470R --- [TBD no.2 out] <--- Mega A0
    lamp +5 V === light 4 (yellow) --- 470R --- [TBD no.2 out] <--- Mega A1
 Cable: 6-conductor 28 AWG ribbon (one 0 V) + light 1 pair 28 AWG; 9 conductors 30 AWG in the mast
 Data (proposed): EX-RAIL via DCC to the hut, light 3 and "train coming" at every change and every 10 s; status every 2 s; 5 s silence -> light 4 flashes
 Stop: program stops -> K-KA releases -> P, 2, 3, 4 dark; light 5 flashes. No power -> all dark.
```

Sourced fact count: 295.
