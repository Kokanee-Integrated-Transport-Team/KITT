# Fact sheet G: wall hatches, the layout through the walls, triangles, track supports

Prepared 2026-12-27 for the 100-page report (D-824). Read only; nothing here is a decision. Every row has an ID
(G-nnn), a status and a source. Where no source gives a value, the row is in section 8 (Not known).

**Status words.** BUILT-TESTED (a source says tested on the bench or track); BOUGHT (in hand or on order by a
source's word); DESIGNED (drawn or written in a design document, not built); PROPOSED (an open idea, option or
request not yet in a design); NOT KNOWN.

**Units.** As in the source. Wire sizes: the source's AWG, with mm2 where the source gives it; otherwise mm2 from
the standard AWG table, marked "(AWG table)": 14 AWG 2.08 mm2, 16 AWG 1.31 mm2, 18 AWG 0.82 mm2, 20 AWG 0.52 mm2,
22 AWG 0.33 mm2, 24 AWG 0.20 mm2.

## 1. Scope

### 1.1 Subsystems covered

1. Wall hatch 1 and wall hatch 2 of the wellness room: opening sizes, panel or door, frame, drive, motor, belt,
   spring, damper, magnet, switches, light curtains, contact edge, controller (hatch node, Rev H, safety relay),
   power, interlock with the track, behaviour on power loss and on a stop.
2. Full-size layout geometry through the wellness room walls: every track arrangement studied at hatch 2
   (1, 2a, 2b, 2c, 3, 4a, 4b, 5a, 5b, 6, the PR #290 two-track drawing, and the others looked at), widths, radii,
   clearances, distances.
3. The lounge triangle (turnouts TW, TL, TN), the turn-back leg TB at hatch 2, and the Fort Langley wye only as far
   as it bears on the walls; every place a "triangle" is drawn or proposed near the hatches or walls (section 2.8).
4. Track supports (PR #289): support types, heights, spans, counts, the shelf ends at the hatches.
5. `kitt/layouts/full-size-planned` on every branch that has it.

### 1.2 Sources read, with the keys used below

| Key | Source | Version read |
|---|---|---|
| [290] | PR #290 `docs/wall-hatches.md` (wall hatches, revision 10), line numbers | head b3e1cd34 (2026-12-27), branch `member/joe-braun-FLOW/wall-hatch-design` |
| [290M] | PR #290 `docs/wall-hatches/materials-and-prices.md`, line numbers | b3e1cd34 |
| [290P] | PR #290 `docs/wall-hatches/make_openings.py` (makes HW-1, HW-2, HW-3), line numbers | b3e1cd34 |
| [290C n] | PR #290 comment, by id | read 2026-12-27 with `gh api` |
| [267] | PR #267 `docs/wall-hatches.md` (revision 8; body is revision 7), line numbers | head 170b0c42, branch `member/joe-braun-FLOW/wall-hatch` |
| [289] | PR #289 `docs/track-supports.md`, line numbers | head 7ca23618 (2026-12-26), branch `member/joe-braun-FLOW/track-supports` |
| [289M] | PR #289 `docs/track-supports/materials-and-prices.md`, line numbers | 7ca23618 |
| [289C n] | PR #289 comment, by id; [289B] PR #289 description | read 2026-12-27 |
| [LH] | `review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md` on `coordination` (Ron's lift and hatch design), line numbers. Its sections 4.2 and 4.3 hatch rows are the same text as `review/lift-and-hatch-design-2026-12-25.md`, the file PR #290 cites | commit 369eda1a, 2026-12-25 18:32 -0700 (newer than 36288410, 02:01 -0700) |
| [ES] | `review/stakeholder-report-print/study/stop-design/emergency-stop-design.md` (Ron's stop design; identical to `review/emergency-stop-design-2026-12-25.md`), line numbers | 075fe330 |
| [H2S] | `review/stakeholder-report-print/study/hatch-review/hatch-2-smaller/notes.md` (hatch 2 width study), line numbers | afc0300d, 2026-12-25 18:32 -0700 |
| [H2O pN] | `review/stakeholder-report-print/study/how-examples/hatch-2-options/hatch-2-options.html`, page N (p1 lines 1 to 744, p2 lines 745 to 928, p3 line 929, the comparison table, p4 lines 930 to 1000) | same tree |
| [SR25] | `review/stakeholder-report-print/short/pages/25-hatch2/page.py` (the 23-page report's hatch 2 box), line numbers | same tree |
| [SR20] | `review/stakeholder-report-print/short/pages/20-layouts/page.py` (23-page report, layout pieces) | same tree |
| [CHK] | `review/stakeholder-report-print/study/hatch-review/pr-290/check.json` (a coordinator-side check of PR #290 at b546a25; its text is not among the PR #290 comments) | same tree |
| [REV] | `review/stakeholder-report-print/study/hatch-review/review.md` (review of PR #267, 2026-12-25), line numbers | same tree |
| [TD] | `review/stakeholder-report-print/study/turning/turning-design.md` (turning design, second version), line numbers | 075fe330 |
| [VAR] | `review/stakeholder-report-print/study/layout-study/variants.py` (layout study variants TB, TS, CO), line numbers | same tree |
| [LSN] | `review/stakeholder-report-print/study/layout-study/notes.md`, line numbers | same tree |
| [OPT] | `review/stakeholder-report-print/study/options/options.html` (the D-792 picture of three ways for long trains) | 075fe330 |
| [PRC] | `review/layout-study-2026-12-25/prices.md`, line numbers | coordination |
| [MAP] | `layout-map/index.html` on `coordination` (the layout phase map, v43), line numbers | ce9f175e, 2026-12-26 16:07 -0700 |
| [FSP] | `kitt/layouts/full-size-planned/` (README.md, diagram.toml, map.toml, track-plan.svg) | origin/main e60094dd and the branches in 2.9 |
| [LS22] | `review/full-size-layout-study-2026-12-22.md`, line numbers | coordination |
| [FC] | `review/full-size-connections-fable-2026-12-25.md`, line numbers | coordination |
| [HC] | `review/hardware-check-2026-12-25/track.md`, line numbers | coordination |
| D-n | `decisions.md` on `coordination` (latest decision on a topic wins) | read 2026-12-27, last row D-824 |

Also checked, with nothing on hatches or the triangle: origin/main `docs/full-size-layout.md` (a 2026-12-12 scaling
plan, no track plan), `docs/MQTT_TOPICS.md` (no hatch topic), `docs/SAFETY.md` (no hatch rule). The words "hatch"
appear on main only in `docs/beer-delivery-runs.md` line 347, `docs/kitt-link-alarms.md` line 16 ("source not
built") and `docs/link-monitor.md` line 460 ("source not built"). (G-001)

Not read for this sheet: PR #160 (Rev H) schematics in detail; the Rev H facts used here are those quoted in [LH].

## 2. Hardware

### 2.1 Decision state of the hatches

| ID | Fact | Status | Source |
|---|---|---|---|
| G-002 | Two motorized hatches, where the Phase 1 loop enters and leaves the wellness room; each closes its opening for privacy and sound | DESIGNED | [290] L31; D-522 (L6); D-795 |
| G-003 | Motors from the start; the hand-pulled first version is dropped | decided | D-795 |
| G-004 | Hatches are Phase 1 (wellness room first) | decided | D-733 |
| G-005 | `docs/wall-hatches.md` (PR #290) is the only hatch design; wiring, relay and pin names, stops and resets stay in Ron's designs | decided | D-795; [290] L12 to L17 |
| G-006 | Nothing built, bought, powered, printed, framed or cut; every size and force is an estimate (E) or assumed (A); nothing measured on site | DESIGNED | [290] L3 to L10 |
| G-007 | No motor runs before the bench emergency stop is built and tested | decided | D-756; D-795; [290] L9 to L10 |
| G-008 | Hatch 2 is frozen in PR #290 until the host chooses the track plan; all track options at hatch 2 go into the report | decided | D-819; [290] L5, L106 to L109; [290C 8080098411] |
| G-009 | Wellness room walls are not fire-rated | decided | D-792; D-546 (5) |
| G-010 | Trains may run with people in the room; a shut hatch stops the trains | decided | D-751; [290] L35 |
| G-011 | A person starts every run and resets after every stop; deliveries run unattended after acceptance | decided | D-750; D-752; [290] L37 |
| G-012 | Mechanics and motor board are riley316's area; no agreement of riley316 is recorded until he writes it | decided | D-536; [290] L7 to L9 |
| G-013 | riley316 (2026-12-27): nothing measured on site, nothing agreed for construction | PROPOSED | [290C 8111347068]; [290] L63 to L65 |
| G-014 | Door type at each location pending: type A (rises into the wall) or type B (slides sideways), whichever fits after the site is measured; one door per location | PROPOSED | [290] L41, L71 to L74; [290C 8111483681] |
| G-015 | Drive pending (riley316's proposal): NEMA 17, smooth belt, hand-set tensioner slipping at 20 N both ways, one Rev H per stepper, no spring | PROPOSED | [290] L42, L75 to L77 |
| G-016 | All track dead while a hatch is not proven open: proposed in Ron's designs, owners to agree | PROPOSED | [290] L36; [LH] L21, L307 |
| G-017 | No separate approach beam relay in Phase 1; dead track stops a pushed train too (owners to agree) | PROPOSED | [290] L40; D-702 (3); [LH] L761 |
| G-018 | Bought safety relay (SR) in place of the KR, KM, TE reset stage of PR #267 revision 7; type not chosen; the KR, KM, TE stage stays as fallback | PROPOSED | [290] L19 to L21, L43; [267] L16 to L18 |
| G-019 | Hatch overlap 75 mm (estimate) settled for the report | decided | D-822 |

### 2.2 Per hatch (same parts at hatch 1 and hatch 2 unless stated)

| ID | Part | Model or part number | Qty per hatch | Where it sits | Status | Source |
|---|---|---|---|---|---|---|
| G-020 | Door type B: flat panel sliding sideways in a frame on the room face; laps opening 20 mm each side, 10 mm above and below; about 4 mm thick (A) | none chosen | 1 | room face of the wall | DESIGNED (revision 9), drive pending | [290] L47, L220 to L222 |
| G-021 | Door type A: rises up and over into the wall, needs about 14 mm above the opening, closes onto the sill round the rails, slots for the rails in its lower edge, foam strip on the sill; drawn by riley316 for one track at 80 x 84 mm | none chosen | 1 (if chosen) | in the wall above the opening | PROPOSED | [290] L71 to L74, L78 to L79 |
| G-022 | Panel moving mass with carriage: 0.21 kg (hatch 1), 0.33 kg (hatch 2), (A: 4 mm sheet, density about 1.3, plus 0.05 kg) | none | 1 | | DESIGNED (A) | [290] L221 to L222 |
| G-023 | Top and bottom guides, 40 mm deep | none | 2 | frame | DESIGNED | [290] L221; [290P] L20 |
| G-024 | Hard stop at CLOSED: panel stops on the frame, not on the magnet; CLOSED makes only on the hard stop | none | 1 | frame | DESIGNED | [290] L223 to L224 |
| G-025 | Seal: brush strip each side of the panel | candidate M-D WS31163 pile weatherstrip, about 5.6 mm pile (pile height not checked against the gap) | 2 strips | panel faces | DESIGNED; part candidate | [290] L225; [290M] L108 |
| G-026 | Pocket guard (brush or lip) at the pocket mouth | same weatherstrip roll | 1 | frame, where the panel draws back | DESIGNED | [290] L228 to L229; [290M] L21, L108 |
| G-027 | Contact edge on the fixed jamb, closing edge stops a gap g (a few mm, A) short of it at CLOSED; short pressure-sensitive edge about 150 to 200 mm with safety output that opens the motor feed | none: short edges (Mayser, Tapeswitch) sold by quote only | 1 with controller | fixed jamb | DESIGNED; NOT KNOWN part | [290] L226 to L227; [290M] L77 |
| G-028 | Safety light curtain, Type 4, 14 mm resolution, emitter and receiver, one on each wall face covering the area the closing edge sweeps, self-checking safety outputs | candidate Contrinex YBB-14K4-0250-G012, 266 mm protective height, 617.00 USD per pair | 2 pairs | one each wall face | DESIGNED; part candidate; small-enough curtain UNVERIFIED | [290] L232 to L233; [290M] L54 |
| G-029 | Curtain cables, M12 5-pole, 3 m | Murrelektronik 7000-12241-2150300 | 4 | curtain to controller | candidate | [290M] L55 |
| G-030 | Curtain controller (curtain maker's recommended relay) | Dold LG5925-48-900-61 | 2 | not stated | candidate | [290M] L56 |
| G-031 | Smaller curtain kit YBB-14K4-0150-G012, 137 mm protective height: rejected because shorter than the 143 mm clear opening; fit of the 266 mm curtain under the 191 mm haunch at hatch 1 not checked | | | | PROPOSED (rejected) | [290M] L59 to L61 |
| G-032 | Drive motor: NEMA 17 stepper on the motor board's driver, 10 mm radius pulley, current at or under 1.2 A (A); stall about 40 N for a 0.4 N.m motor on 10 mm (A) | no model named | 1 | frame, about 60 mm of frame length for drive, clutch, spring | DESIGNED (A); riley316 to choose | [290] L234 to L237, L305; [290] L193; [290M] L70 |
| G-033 | Force limit, revision 9: slip clutch 20 N at the closing edge (0.2 N.m on 10 mm radius) | none | 1 | drive | DESIGNED (A) | [290] L49 to L51, L264, L312 to L313 |
| G-034 | Force limit, riley316: belt slip set at 20 N in either direction by a hand-set tensioner; fixed-preload locked tensioner asked of riley316 | none | 1 | drive | PROPOSED | [290] L75 to L77, L137 to L144; [290M] L71 |
| G-035 | Opening spring, constant-force, 10 N (Ron's start value), plus or minus 10 % over travel | none | 1 | drive box | DESIGNED in revision 9 and [LH]; none in riley316's proposal; owners decide | [290] L48, L258; [290M] L72; [LH] L20 |
| G-036 | One-way rotary damper on opening only, about 90 N.s/m at the panel (0.009 N.m.s per radian on the pulley); not needed if the motor drives the door open | none | 1 | drive box | DESIGNED (A) / not needed in riley316's drive | [290] L238 to L239, L313 to L314; [290M] L73 |
| G-037 | Holding magnet 24 V, 0.25 A or less, lets go below 20 N; revision 9 value 22 N hold (Ron's start value); about 13 N or less if a 20 N push must open it while fed; riley316: only if the door must be held with the driver off | none | 1 | frame at CLOSED | DESIGNED / PROPOSED | [LH] L104; [290] L52 to L53, L265, L80 to L81, L127 to L131; [290M] L74 |
| G-038 | Switches OPEN-A (2 contacts), OPEN-B (2 contacts) on separate actuators at the open end, made only with the panel fully back; CLOSED (1 contact) at the hard stop | candidate Omron D2F-01L, gold contacts, 0.1 A, 1.788 CAD at 10 | 5 | frame | DESIGNED; part candidate | [290] L230 to L231; [LH] L200; [290M] L44 |
| G-039 | Panel overlaps its OPEN switches by 30 mm or more ([LH], hand version) | | | | DESIGNED ([LH]) | [LH] L303 |
| G-040 | Close timer, hardware: cuts feed and latches if CLOSED is not reached in 6.6 s (hatch 1) or 10.4 s (hatch 2) | not designed | 1 | motor card | DESIGNED (A); circuit not designed | [290] L327 to L329; [290M] L76 |
| G-041 | Motor board: one Rev H per stepper; 10 boards on order (riley316) | Rev H (PR #160) | 1 | not stated | BOUGHT (on order, riley316's word; amount paid not known) | [290] L76 to L77; [290M] L75; [LH] L66 |
| G-042 | Rev H outputs used: J2 motor feed through the card, J3 motor; five inputs work (IN5 not connected as made) | Rev H | 1 | | DESIGNED ([LH] for machines) | [LH] L153, L172 |
| G-043 | Motor card with stop and permission relays | Ron's machine card | 1 | | not designed for the hatch | [290M] L76 |
| G-044 | Hatch node: Arduino Mega 2560 with hut electronics, no servo, no frog relays | Arduino Mega 2560 Rev3 A000067, 75.11 CAD | 1 | not stated (node box) | PROPOSED; none ordered | [LH] L65; [290M] L37; D-746 |
| G-045 | K-KA and K-MAG relays on the hatch node | Omron G2R-2 DC5, 10.90 CAD each (7 in stock, 26-week lead time at Digi-Key CA) | 2 | hatch node | PROPOSED | [LH] L74; [290M] L38, L141 |
| G-046 | Safety relay SR: 24 V, two channels with cross-fault detection, monitored manual reset, feedback loop, 4 closing contacts of 4 A at 24 V DC inductive | not chosen; candidate Omron G9SA-501 AC/DC24, 5 NO, 659.20 CAD (press-and-release reset UNVERIFIED) | 1 (SR1 at hatch 1, SR2 at hatch 2) | cupboard (W31 runs to "SR1 or SR2 in the cupboard") | not chosen | [LH] L76, L421; [290M] L39, L137 to L140 |
| G-047 | Stop button ES3 (hatch 1) or ES4 (hatch 2), latching, 2 NC blocks | candidate Schneider XB5AS8442 + ZBE102 + XALK01H7 box, 198.83 CAD | 1 | at the hatch | not chosen | [LH] L101; [290M] L40; [ES] L26 |
| G-048 | RESET 1 or RESET 2, 1 NO | candidate Schneider XB5AA31, 42.60 CAD | 1 | in sight of the hatch | not chosen | [LH] L102; [290M] L41 |
| G-049 | OPEN button, 1 NC | candidate Schneider XB5AA42, 42.60 CAD | 1 | at the hatch | not chosen | [LH] L102; [290M] L42 |
| G-050 | Lamp "you may close", node 5 V through 220 ohm, 15 mA; the 22 mm lamp found is 12 V, no 5 V one found | not chosen | 1 | not decided | NOT KNOWN part | [LH] L427; [290M] L78 |
| G-051 | 24 V hatch supply, floating, 1 A or more now, 3 A with a motor | candidate Mean Well GST90A24-P1M, 24 V 90 W, 46.36 CAD | 1 | cupboard | not chosen | [LH] L107; [290M] L43 |
| G-052 | 38 kHz light beams, hut type, two per hatch | candidate Vishay TSOP38238 + TSAL6200 | 2 | at the opening (position not stated) | candidate | [LH] L94, L147; [290M] L45 |
| G-053 | Optos: "magnet fed" 1, stop poles 3 | candidate onsemi FOD817D300 | 4 | 1 on node board, 3 in cupboard | candidate | [LH] L147, L301; [290M] L46 |
| G-054 | Zener 15 V for the stop optos | candidate 1N4744A | 2 | cupboard | candidate | [LH] L298; [290M] L47 |
| G-055 | Cable sleeves through the wall below the sill, in the stud bay: T (track, 25 mm trade size), L (12 V, 24 V, stops, alarm, 32 mm), D (data, 25 mm); T at least 50 mm from the others; no 120 V; nothing passes through the moving panel | Carlon Schedule 40 PVC 1 in (49008CC-010) and 1-1/4 in (49009CC-010); Iberville bushings | 3 | fixed frame, below the sill | DESIGNED | [290] L203 to L206; [LH] L453; [290M] L104 to L107 |
| G-056 | Priced lines, one hatch: 1,103.90 CAD plus 1,644.00 USD; not the cost of the hatch (mechanism, contact edges, motor boards, cards, wiring, labour not priced) | | | | sums of candidates | [290M] L48, L57, L124 to L126 |

### 2.3 Shared by both hatches

| ID | Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|---|
| G-057 | K4a, K4b rail relays: two working contacts for both rails, third for SR-T, two rest contacts for the SR start paths, one spare; 6 poles, coil 20.8 mA at 24 V | Omron G7SA-3A3B DC24 (60.00 CAD at Proax; obsolete at Digi-Key CA) | 2 | cupboard | PROPOSED | [ES] L92; [LH] L71; [290M] L90 |
| G-058 | Sockets for K4a, K4b | Omron P7SA-14F (rail) or P7SA-14P (board), 86.08 CAD each | 2 | cupboard | PROPOSED | [LH] L73; [290M] L91 |
| G-059 | 12 V supply for both hatch nodes | Mean Well GST40A12-P1J, 12 V 3.34 A, C14 inlet, floating | 1 | cupboard | type decided (D-633); no order recorded | [290M] L89; [HC] L72; [LH] L105 |
| G-060 | Master safety relay SR-M and track safety relay SR-T | not chosen | 2 | cupboard | not chosen | [LH] L76; [ES] L67 to L74 |
| G-061 | K-S1a, K-S1b, K-S2a, K-S2b (24 V supply cut), K-T1, K-T2 (15 V cut) | G7SA-3A1B 24 V | 6 | cupboard | PROPOSED | [LH] L70 |
| G-062 | Loop supply of the stop circuit: 24 V, 1 A, Class 2, floating, 1 A fuse | not chosen | 1 | cupboard, on G1 | not chosen | [LH] L78; [ES] L297 |
| G-063 | Master stop buttons MS1 (cupboard), ES5 (inside the room by the door), MS2 (outside, lounge side), ES6 (order station), latching, 2 NC | not chosen | 4 | as listed | not chosen | [LH] L101; [ES] L28 to L29 |
| G-064 | The cupboard stands in the wellness room (proposed); only track, 12 V, data, stop wires, the hatches' own 24 V and the alarm pair cross the wall | | | | PROPOSED | [LH] L22, L757 |
| G-065 | Priced shared lines 319.10 CAD (electrical) plus 132.57 CAD (openings, sleeves, seals); both hatches priced lines 2,659.47 CAD plus 3,288.00 USD, currencies not added, no tax | | | | sums | [290M] L92, L109, L118 to L126 |

### 2.4 Wall opening materials (both openings together)

| ID | Part | Model | Qty | Status | Source |
|---|---|---|---|---|---|
| G-066 | Head, sill and side pieces: 3-5/8 in x 10 ft steel track | Bailey 362T125-18 (gauge not stated; "-18" suffix suggests 25 gauge) | 1 | candidate | [290M] L100 |
| G-067 | Framing screws #8-15 x 3/4 in pan head self-drilling | Paulin 232-534, box of 100 | 1 | candidate | [290M] L101 |
| G-068 | Corner bead round both faces of both openings (about 3.2 m) | CGC Beadex 680051, 8 ft | 2 | candidate | [290M] L102 |
| G-069 | Backing between the studs from 2100 to 2500 above the floor across the frame length plus one stud bay, room face; D-542 keeps backing out of the fit-out, owners would have to change it | not designed | | DESIGNED (requirement); not in scope today | [290] L196 to L199; D-542; [289] L233 |

### 2.5 Track supports (PR #289)

| ID | Part | Model | Qty, Phase 1 | Where | Status | Source |
|---|---|---|---|---|---|---|
| G-070 | Type H beam hanger: 4 posts, 2 trapezes, a diagonal each side (H1: 2 posts, 1 trapeze only, half hanger east of the wellness wall on beam 8) | strut 41 x 41 posts; post base A3033Z | 3 (H1 to H3) | H1 under beam 8 in the room; H2, H3 under beams 8 and 7 outside hatch 2 | DESIGNED | [289] L104, L118, L190, L329 |
| G-071 | Type R cross rail between two beam sides: 2 posts, 1 trapeze, knee brace; R1 supports two frames on header pieces (lounge, hatch 1 side); R8 posts 650 mm apart so both tracks of hatch 2 pass between them | strut 41 x 82 cross rail 2330 mm; 41 x 41 posts | 8 (R1 to R8) | R1 to R4 between beams 7 and 8 (lounge); R5 to R7 between beams 8 and 9 (room east side); R8 outside hatch 2 | DESIGNED | [289] L100 to L104, L119, L195 |
| G-072 | Deck: fire-retardant plywood, 250 mm wide (type S); type D double deck 350 wide for tracks 61 apart; carrier two slotted strut rails 41 x 82; edges 100 mm high both sides | FR plywood 18 mm and 12 mm; strut ABB H1200HS 10PG (or back-to-back C20BBPJ) | 13 pieces, 16.1 m | under the track | DESIGNED | [289] L21 to L24, L120, L123, L194; [289M] L19 to L25, L38 to L57 |
| G-073 | Type J hatch joint: shelf ends 20 mm before the hatch frame; nothing in the panel's path; at hatch 2 the deck end widens to 290 on the lounge side for the second track | not drawn | 2 | both hatches | DESIGNED (no drawing) | [289] L124 |
| G-074 | Type W passage through the kitchen west wall (Phase 2): framed opening 650 wide, 2110 to 2490 above floor, touches nothing | TS-5 drawing | 0 in Phase 1 | kitchen west wall | DESIGNED | [289] L126, L230 to L232 |
| G-075 | Anchors: 52 in Phase 1, hole depth 60 mm at most; wanted rating at least 4 kN pull and 2 kN sideways, cracked concrete, earthquake, overhead; none found meeting it | not chosen | 52 | H1 4 holes, H2 and H3 16, R1 to R8 32 | NOT KNOWN part | [289] L39, L163 to L165, L217 to L222; [289M] L93 |
| G-076 | Steel, Phase 1: 91.9 m, about 350 kg; priced lines 9,219.06 CAD (deep rails) or 4,929.26 CAD (back-to-back rails), not the full cost | | | | sums of candidates | [289M] L23, L49, L54 to L57 |

### 2.6 Track hardware at the walls and triangles

| ID | Part | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| G-077 | Phase 1 turnouts on the planned layout: FW, FE (bypass at A), TW, TL, TN (triangle), TE (turnout after B, at hatch 2) | 6 | wellness loop and lounge | DESIGNED (planning drawing, `planned = true`) | [FSP] README.md L48; diagram.toml L13 to L24 |
| G-078 | Turnout size used in the hatch 2 study: 258 mm long, 12 degrees, angle point 120 mm from the toe assumed (from a search extract) | | hatch 2 | assumption | [H2S] L138; [H2O p1] |
| G-079 | TB turn-back leg: 2 turnouts with huts, shelf in a corner about 1.1 x 1.1 m | 2 turnouts | outside hatch 2, corner between E1 and N2 | PROPOSED (study first, D-791) | [TD] L113 to L116; D-791 |
| G-080 | Turnouts in hand: 6 large turnouts (invoices) | 6 | not assigned | BOUGHT | D-737 |

### 2.7 Geometry through the walls

#### 2.7.1 Walls, heights, car outline

| ID | Fact | Status | Source |
|---|---|---|---|
| G-081 | Wall: 3-5/8 in (92.1 mm) steel stud at 16 in (406 mm), 1/2 in board each side: 117.5 mm; batt insulation; full height to slab; not built yet | DESIGNED (by others) | [290] L168; [267] (section 1 table, "Wall" row); [289] L81 to L83 |
| G-082 | Height stack: rail 2300, deck top 2285, deck underside 2267, carrier underside 2185, trapeze underside 2144 above floor; rail to beam 291 mm | DESIGNED | [289] L132 to L133 |
| G-083 | Beams 2591 mm above floor (joe-braun-FLOW), not 2616 as on the drawings; slab 3302 mm; rail to beam 291, not 316 | stated by joe-braun-FLOW, not a tape measurement | [289] L86 to L87, L287 |
| G-084 | Beams 3.05 m apart, 710 mm wide (records, about plus or minus 50 mm) | from drawings | [289] L94 |
| G-085 | Loaded car: about 66 mm wide, 80 mm above the rail, can on its side, axis along the track; deck 13 mm above the rail; estimate until measured | E | [290] L39, L170; D-671 (3); D-644 |
| G-086 | Longest car, 85 ft passenger (PASS-01): about 0.30 m long, truck centres about 0.21 m, body about 37 mm wide (scaled) | E | [290] L171; D-704; D-710 |
| G-087 | Can car governs the opening: on R 0.46 m the 85 ft car half-width is about 30 mm, the can car 33 + 6 = 39 mm | E | [290] L178 to L181 |
| G-088 | Finger gap at least 25 mm all round between car outline and frame (ISO 13854, 1996 table; 2017 edition not read) | DESIGNED | [290] L174, L451 |
| G-089 | Clear height 110 mm above the rail (80 mm car + 25 mm finger gap + 5 mm); Ron's start value was 100 mm | PROPOSED (owners, open point 5) | [290] L173, L370 to L372, L428 |

#### 2.7.2 Hatch 1 (PR #290, HW-1)

| ID | Fact | Status | Source |
|---|---|---|---|
| G-090 | One straight track; "north wall (W1), under beam 8" (PR #290 wording) | DESIGNED | [290] L161, L187; [290P] L321, L327 |
| G-091 | Clear width 125 mm (66 + 29.5 each side); 130 mm if a curve comes within a car length of the wall | DESIGNED (E) | [290] L188 |
| G-092 | Clear height 143 mm, deck underside 2267 to 2410 (110 above rail) | DESIGNED (E) | [290] L189 |
| G-093 | Rough opening 150 x 153 mm, sill 2262, head 2415 | DESIGNED (E) | [290] L190 |
| G-094 | Panel 165 mm wide; side room for the open panel about 260 mm beyond the opening edge (75 overlap + 165 panel + 20 jamb); frame along the wall about 465 mm with about 60 mm for drive, clutch, spring | DESIGNED (E) | [290] L191 to L193 |
| G-095 | Clear above the frame to the beam: 191 mm at the haunch, 291 elsewhere (not measured); 41 mm spare above a 40 mm top guide at the haunch | E | [290] L194 |
| G-096 | Studs either side of the rough opening at -116 and +75 mm from the centre (drawing input) | DESIGNED | [290P] L322 |
| G-097 | Sleeves at hatch 1 drawn at -60 (T, 33 mm outside size), 25 (L, 42), 72 (D, 33) mm from the centre | DESIGNED | [290P] L324 |
| G-098 | Bypass turnout about 0.2 m from hatch 1; must clear the frame and the parked panel | DESIGNED (E) | [289] L306; [290] L210 to L211; [290P] L328; D-739 |
| G-099 | Type A at hatch 1: door about 135 mm tall at 110 mm clear; tilting flat into the 92 mm cavity does not fit (fits a door up to about 85 mm, 60 mm clear, under the 80 mm car); sliding straight up needs about 149 mm above the clear top, to about 259 mm above the rail: fits only where the beam is at 291 mm, about 32 mm spare less head track and deflection gap, not at the 191 mm haunch; otherwise type B | E | [290] L88 to L104 |
| G-100 | riley316's 80 x 84 mm opening leaves about 7 mm each side of a 66 mm car, under the 25 mm finger gap | E | [290] L100 to L101 |
| G-101 | Earlier figures: hatch 1 within about 0.75 ft of the grid 8 pier face; about 216 mm above the rail for leaf, frame and motor, about 316 mm elsewhere; PR #289 corrects to about 191 and 291 mm | E, superseded | [LS22] L393, L441 to L443; [267] (section 1 "Hatch 1" row and status box L26 to L28) |

#### 2.7.3 Hatch 2 (PR #290, HW-2: the two-track drawing)

| ID | Fact | Status | Source |
|---|---|---|---|
| G-102 | South wall of the wellness room; two tracks after the turnout inside the room | DESIGNED (frozen, D-819) | [290] L162, L187; [290P] L337 |
| G-103 | Tracks about 95 mm apart at the panel, 120 to 200 mm at the other face (Ron's estimate), crossing on a slant; turnout moved 0.17 m towards B; legs drawn straight from a point 270 mm inside the room, about 143 mm apart at the other face | DESIGNED (E) | [290] L176, L208 to L210; [290P] L330 to L345 |
| G-104 | Clear width at the panel 250 mm = 95 + 2 x 39 + 38.5 each side | DESIGNED (E) | [290] L188 |
| G-105 | Rough opening 350 x 153 mm = 200 + 2 x 39 + 36 each side | DESIGNED (E) | [290] L190 |
| G-106 | Panel 290 mm wide; side room about 385 mm; frame along the wall about 715 mm | DESIGNED (E) | [290] L191 to L193 |
| G-107 | Clear above the frame at hatch 2: not known (site list) | NOT KNOWN | [290] L194; [290P] L345 |
| G-108 | Smallest curve near a hatch taken as 0.46 m (18 in), "the smallest the makers allow for these cars" | E | [290] L172 |

#### 2.7.4 Every track arrangement studied at hatch 2

Common basis of the hatch 2 study: finished width = 33 (half can) + 4 (sway) + 5 (track position) + 25 (finger
gap) each side on a straight track = 134 mm, finished 140 mm; rough = finished + 12 lining + 10 framing each side =
178, next nominal 200 mm ([H2S] L15 to L17, G-109). Height for all options: rough 200 mm from 50 below to 150 above
the rail; finished 110 mm above it ([H2O p1], G-110). Room for the parked panel and drive, read from plans plus or
minus 50 mm: 438 to 457 mm to the east wall, 457 to 476 mm to the glass ([H2S] L86, G-111). Panel rule: half the
finished opening + 75 overlap + panel (finished + 40) + 20 jamb + 60 drive ([H2O p3] footnote, G-112). The hatch 2
solid wall is about 0.91 m (3 ft) between glazing and east wall ([LS22] L393; [CHK] finding 3, G-113).

All values E, from the map (plus or minus 15 %) and the study's sweep; nothing measured. Sources: [H2S] L22 to L33,
L35 to L57, L61 to L77; [H2O p2] (lines 745 to 928) and [H2O p3] (line 929) table rows; [SR25] L19 to L24.

| ID | Option | Description | Rough needed / nominal (mm) | Finished room / far face, can car (mm) | Panel and drive needed east / glass (mm); fits | Lounge track moves out | Smallest radius; truck turn of 85 ft car | B to turnout; beers clear | More track Ph1 / Ph2 (m) | Beer time change vs 1 (simulated) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G-114 | 1 | Turnout inside, current plan: moved 0.17 m towards B, R 900 (drawn R 1007 as simulated); ends 200 mm before the panel, 150 required | 370 (411 if turnout 50 mm further in) / **450 (18 in)** | 250 / 326 (85 ft car 222 / 296) | 520 / 620; **no** (lacks at least 63 mm) | 0 (lounge track 0.52 m from wall centre) | 900 or more; 6.6 deg | 1.27 m; 5 | 0 / 0 | base: Ph1 one beer 146 s, four 444 s; Ph2 158 s, 354 s | PROPOSED |
| G-115 | 2a | Turnout outside, toe 100 mm outside the wall centre, curve R 900 (36 in); one straight track in the wall | 179 / **200 (8 in)** | 134 / 135 (85 ft 106 / 110) | 405 / 405; both sides (by 33 to 52 east, 52 to 71 glass) | 0.55 m (22 in); lounge track 1.07 m from wall centre | 900; 6.6 deg | 1.91 m; 6 | 1.15 / 0.66 | Ph1 +4 s (plus or minus 3) one, +18 s (plus or minus 4) four; Ph2 +6 (3), +15 (8) | PROPOSED; recommended by the study ([H2O p4]) |
| G-116 | 2b | As 2a, curve R 700 (28 in) | 179 / 200 | 134 / 135 | 405 / 405; both | 0.39 m (16 in); 0.91 m from wall centre | 700; 8.5 deg | 1.91 m; 6 | 0.91 / 0.36 | Ph1 +9 (4), +17 (8); Ph2 +7 (3), +17 (12) | PROPOSED |
| G-117 | 2c | As 2a, curve R 559 (22 in), smallest radius proposed for the layout | 179 / 200 | 134 / 135 | 405 / 405; both | 0.28 m (11 in); 0.80 m from wall centre | 559; 10.7 deg | 1.91 m; 6 | 0.75 / 0.17 | Ph1 +8 (4), +13 (8); Ph2 +6 (3), +14 (12) | PROPOSED |
| G-118 | 3 | Turnout further inside, reverse curve brings both tracks parallel 61 mm apart before the wall; one train at a time; turnout 1.21 m from B, 6-car beer train (1.34 m) stands on it | 244 / **250 (10 in)** | 195 / 200 (85 ft 171 / 174) | 465 / 525; **no** | 0.38 m (15 in) | 900; 6.6 deg | 1.21 m; 5 | 0.76 / 0.91 | Ph1 +1 (3), +4 (6); Ph2 +5 (3), +10 (11) | PROPOSED; not recommended |
| G-119 | 4a | Curve begins 0.09 m inside, turnout outside, 12 degrees | 193 / 200 | 137 / 138 (85 ft 115 / 115) | 405 / 405; both | 0.55 m (22 in) | 900; 6.6 deg | 1.91 m; 6 | 1.10 / 0.62 | not simulated | PROPOSED; not drawn in [SR25] |
| G-120 | 4b | Curve begins 0.27 m inside, 24 degrees; one track already turning in the wall; kitchen track lands 0.18 m further west, returns with an S-bend | 220 / **225 (9 in)** | 139 / 142 (85 ft 118 / 119) | 395 / 445; both | 0.35 m (14 in); 0.87 m | 900; 6.6 deg | 1.92 m; 6 | 0.67 / 0.15 | Ph1 +3 (3), +8 (8); Ph2 +8 (3), +8 (16) | PROPOSED; not recommended |
| G-121 | 5a | One straight track not square to the wall, 10 degrees (118 mm x tan 10 = 21 mm wider); turnout and lounge track not placed | 200 / 200, no spare | 135 / 135 (85 ft 106 / 106) | 415 / 395; both | not placed | not placed | not placed | not placed | not simulated | PROPOSED; not placed on the map |
| G-122 | 5b | As 5a at 20 degrees | 225 / 225 (9 in) | 138 / 138 (85 ft 107 / 107) | 445 / 395; glass side only | not placed | not placed | not placed | not placed | not simulated | PROPOSED; not drawn in [SR25]; not placed |
| G-123 | 6 | Turnout left where the map draws it, about 790 to 793 mm radius; ends only 31 mm before the panel (150 required) | 271 (298 if 50 mm further in) / **300 (12 in)** | 181 / 227, not split by car | 450 / 495; uncertain (within reading error) | 0 | 793; 7.5 deg | 1.44 m; 6 | 0.12 / -0.05 | Ph1 one beer 149 s (+3 plus or minus 2 vs 1), four 450 s (+6 plus or minus 4); Ph2 161 s (+2), 357 s (+3) | PROPOSED |
| G-124 | PR #290 HW-2 | Two tracks 95 apart at the panel, legs straight from 270 mm inside; rough 350, clear 250 at the panel | 350 (drawn) | 250 at the panel | 715 mm frame; fit not checked in [290] | not stated | 0.46 m assumed near a hatch | not stated | not stated | not simulated | DESIGNED (frozen) |
| G-125 | Others looked at | Undo the 0.17 m move: 300 mm, turnout ends 0.11 m from the wall centre against 0.15 m asked; turnout inside the wall itself: about the width of 2a, panel and shelf gap cut through the turnout; branch to the kitchen from the south leg: kitchen track across the pool table room, rejected; only Phase 1 ever built: one plain curve starting outside, same 200 mm opening | | | | | | | | | PROPOSED (rejected or conditional) |

Further facts on the options:

| ID | Fact | Status | Source |
|---|---|---|---|
| G-126 | Why 450 and not 400 for option 1: with the turnout laid 50 mm nearer to B, 411 mm is needed; next 50 mm step 450 | E | [H2O p1] |
| G-127 | Tighter curve, wider opening with the turnout inside: 358 mm at 1007 mm radius, 407 at 700, 468 at 559 | E | [H2O p1] |
| G-128 | 179 of the 370 mm of option 1 is the distance between the tracks at the far face; tracks 108 mm (room face) and 179 mm (far face) apart; turnout starts 538 mm before the wall centre | E | [H2O p1] |
| G-129 | In 2a the width does not depend on the exact turnout position: 50 mm nearer or further gives 180 or 178 mm; other turnout sizes (185 to 258 mm long, 10 or 12 degrees) give 178 to 179 mm | E | [H2S] L35 |
| G-130 | For two trains side by side the spacing would have to be about 90 mm; only one train at a time uses this turnout; at 50 mm spacing option 3 needs 233 mm (still 250 nominal) | E | [H2S] L36 |
| G-131 | 2a: toe 0.18 m from the panel (lift design asks 0.15 m); shelf starts 99 mm from wall centre (59 half wall, 20 trim, 20 gap); turnout can go up to 50 mm further out, opening unchanged, south leg moves out 50 mm | E | [H2S] L41 to L42 |
| G-132 | 2a: turnout reached from the pool table side on a stepladder; a light curtain on that face and the sleeves must clear the turnout and its motor (sizes not known) | E | [H2S] L43 |
| G-133 | 2a: trains in the room waiting for this turnout stop at least 0.23 m from the wall centre (0.15 m clear of the panel); map stops them at 0.18 m, so the stopping point moves 50 mm north; with 3 s keep-alive the rule is 0.41 m, toe 0.23 m further out | E | [H2S] L44 to L45 |
| G-134 | 2a changes: south leg 0.52 to 1.07 m from wall centre; Phase 1 loop 14.4 m to 15.4 m; B to turnout 1.27 to 1.91 m; kitchen lap 0.70 m longer; Phase 2 track 0.71 m more; same turnouts and blocks | E | [H2S] L61 to L68; [H2O p3] ("15.40 m" with 2a, "14.25 m" with 1) |
| G-135 | 2a: 6-car beer train at B reaches 1.34 m past B, stands clear of the turnout and 0.39 m short of the panel; dead rail at B for 6 cars (4.2 m) fits in no variant | E | [H2S] L70 to L71 |
| G-136 | 2a: Creston turnout must move about 0.47 m south (track between this turnout and Creston 1.36 m, was 1.83 m); then Creston and Nelson sidings together about 0.2 m too long (0.43 m with the short new leg) | E | [H2S] L76; [H2O p4] |
| G-137 | 2a: reversing section grows from 11.4 m to about 12.4 m; gap outside hatch 2 at 1.07 m from the wall centre, was 0.60 m; same number of gaps | E | [H2S] L75; [H2O p4] |
| G-138 | 2a supports: H2 and H3 slide 0.55 m along their beams; R8 moves about 0.3 m south off the points; free span R8 to H2 about 2.20 m (load check covers 2.65 m); highest steel use 77 % instead of 91 %; shelf end stays 250 wide | E | [H2S] L82; [289] L298 to L300; [289M] L126 to L136 |
| G-139 | 2a: leg runs over the pool table area at 2.3 m; D-532 accepts track over the pool table with restraint and a catch edge; pool table, lights, sprinklers there not known | E | [H2S] L83; D-532 |
| G-140 | 2a cost: $21 to $34 more in Phase 1, $15 to $24 after Phase 2 ([H2S]); the 23-page report states $24 to $38 and $14 to $22 ([SR25], [H2O p4]) | E | [H2S] L98; [SR25] L22 |
| G-141 | 24 beers at once, 2a against the map: last beer 0.6 to 2.4 min later, after 31 to 82 min | simulated | [H2S] L119 to L127; [H2O p3] |
| G-142 | Six-car beer trains in Phase 2: all three trains blocked each other in 1 of 78 (option 1), 3 of 80 (2a), 1 of 80 (6) runs: a gap in the traffic rules, not in the track plan | simulated | [H2O p3]; [H2S] L129 |
| G-143 | Simulated times are provisional: the night shift found 12 unsafe cases in the map logic and 3 in the planner, repaired in simulation on 26 December, after these runs | stated | [SR20] (side list); [SR25] L29 |
| G-144 | What still fits: lounge triangle yes in 1, 2a, 2b, 2c, 3, 4a, 4b, 6 (not checked 5a, 5b); short link for turning trains moves with 2a, as drawn with 1 and 6, not checked otherwise | E | [H2O p3] |
| G-145 | Coordinator check of PR #290 at b546a25: frame hatch 1 at 200 x 200 mm rough (50 below to 150 above rail), finished 140; hatch 2 450 mm rough placed 100 mm east of the straight track and 350 mm towards the room, finished 250 at the panel and 350 at the far face; condition curve R 900 or wider; HW-2's 350 mm is 14 mm short to 4 mm clear at the far face; frame needs 445 mm beside the opening, about 65 to 85 mm too much towards the east wall, 160 mm towards the glass | E (not posted) | [CHK] verdict, findings 1 to 3 |
| G-146 | Host on 450 mm: "way too wide", "need to find a way to reduce this"; with the turnout after B outside the wall the rough opening is 200 mm, the lounge track moves 0.55 m; not chosen | decided (report content) | D-819 |

#### 2.7.5 Lounge triangle and the hatch 2 corner (map geometry)

Map scale 36.1 map units per metre, right to about 2 % against the permit drawing; curves are sketches, plus or
minus 15 % ([TD] L9, L58 to L60). Lengths below marked (calc) were calculated for this sheet from the map path data
at that scale; they are not design values.

| ID | Fact | Status | Source |
|---|---|---|---|
| G-147 | Lounge triangle: three turnouts TW, TL, TN; sections L1 (TW to TN), L2 (TL to TN), L3 (TW to TL, straight); "L3 is drawn, but no train uses it here" | DESIGNED (map) | [MAP] L205, L215; D-734 |
| G-148 | Map paths: L3 from (725, 296) to (796, 296); L1 and L2 quadratic curves to TN at (760.5, 262); N1 from (608, 296) to TW; N2 from TE (891.4, 264) curving to (862, 296) then straight to TL (796, 296) | DESIGNED (map) | [MAP] L202 |
| G-149 | (calc) L3 1.97 m; L1 and L2 about 1.56 m each; TN 0.94 m north of L3; N2 about 3.21 m | calc | [MAP] L202 at 36.1 u/m |
| G-150 | WW (lounge side of the wellness loop, TN to hatch 1) 136 map units (3.77 m at 36.1) | E | [TD] L52 |
| G-151 | Hatch marks on the map: hatch 1 at x 796 to 804, y 134 to 161 (a wall line at about x 800 crossing the north track WA, y 147.5); hatch 2 at x 878 to 905, y 273 to 281 (a wall line at about y 277 crossing the east track at x 891.4) | DESIGNED (map) | [MAP] L114, L202 |
| G-152 | Hatch 2 lies 0.37 m from the toe of TE (the turnout after B); both hatches are inside the Windermere reversing district | E | [TD] L82 |
| G-153 | Reversing gaps: W-G1 middle of L1, 0.79 m from the toe (map 751, 288); W-G2 middle of L2, 0.79 m (770, 288); W-G3 on N2, 0.97 m from TE's toe (877, 293); W-G4 on E1, 0.97 m (891, 299); both rails, about 1 mm, beyond the frog | DESIGNED (paper) | [TD] L68 to L77 |
| G-154 | Phase 1 with the triangle in use needs W-G1, W-G2, W-G3 and one reversing output; without the triangle in use these gaps are still cut now and bridged with a wire link; the tail N1 is Phase 2 track laid early (3.2 m there, freight with 6 cars needs about 2.5 m) | DESIGNED (paper) | [TD] L88 to L98 |
| G-155 | Reversing section at the triangle about 1.45 m (estimate); FREIGHT-01 and PASS-01 do not fit | E | D-770; [FC] L41, L186 |
| G-156 | Long trains turn at full length by isolating the whole wellness room part (gaps WW/L1, WW/L2, WE/N2, WE/E1) as a reversing district; shortest way 9.3 m (map) | PROPOSED (paper) | D-773; [TD] L25 |
| G-157 | TB: quarter circle R 1.09 m (43 in), length 1.71 m (5 ft 7 in), from E1 (map 891, 335) to N2 (map 852, 296); "It makes the turnout after B into a triangle"; outside both districts, no further gap; 1.55 m of N2 left west of it; 0.43 m between W-G3 and the far end of its turnout | PROPOSED | [TD] L112 to L119 |
| G-158 | TB in the layout study code: through section TC = L3 + west part of N2 + TB; TB arc radius 39.4 units ending on E1 at y 335.4; with TB, Creston and everything south start 0.15 m (5.4 units) further south | PROPOSED (simulation) | [VAR] L12, L22, L26, L29, L33 |
| G-159 | (calc) TB's E1 end at map y 335.4 is about 1.62 m south of the hatch 2 wall line (y 277); TE at y 264 is about 0.36 m inside the room | calc | [VAR] L26; [MAP] L114, L202 |
| G-160 | TB is the same piece as the "short cut-off past the wellness room" (radius 1.09 instead of 0.83 m); the long cut-off CO (8.26 m) crosses TB as drawn, never both | PROPOSED | [LSN] L106; [PRC] L33; [VAR] L14, L24 |
| G-161 | TB price 810 to 1,010 CAD, middle 910 (1.7 m track, 2 turnouts, 2 huts, 1 to 2 blocks) | E | [PRC] L19; D-793 |
| G-162 | With 2a the short new leg moves about 0.08 m further west, 1.47 m of leg beside it (was 1.55 m) | E | [H2S] L73 |

### 2.8 Every place a "triangle" is drawn or proposed near the hatches or walls

| ID | Where | What | Source and date | Status |
|---|---|---|---|---|
| G-163 | Lounge, south-west of hatch 2, on the lounge side of the wellness loop (TW, TL, TN) | Three-turnout triangle sketched by the host; "a train can turn around in the triangle", polarity section not designed | D-734 (2026-12-25 04:00 UTC); [MAP] L135, L138, L205; [FSP] README.md L39, L48, L63 | DESIGNED on the map; proposed |
| G-164 | Same lounge triangle | "didn't we have a triangle?": long trains go round the wellness room over the lounge triangle and TB while a beer is ordered | D-793 (2026-12-25 19:50 UTC); [OPT] options 2 and 3 | decided to simulate first |
| G-165 | Outside hatch 2, corner between E1 and N2 | TB turns the turnout after B (TE) into a triangle: TE (inside the room, 0.37 m from hatch 2), the TB turnout on N2, the TB turnout on E1 | [TD] L113 (2026-12-25); [VAR] L12 to L33; D-791 | PROPOSED, study first |
| G-166 | Lounge triangle on the hatch 2 option pages | "Lounge: triangle moves, same shape" with 2a; Phase 3 S-bend of 1.30 m towards the wye, 3.24 m available | [H2O p4]; [H2S] L72 | E |
| G-167 | Lounge triangle in the turning design | Phase 1 turning needs the triangle and N1 as a tail (recommended) | [TD] L31, L91; review/backing-design-2026-12-25/backing-design.md L11, L20, L462 | PROPOSED |
| G-168 | Lounge triangle electrics | rail cuts at the triangle laid with the track, that piece unfed and locked until a train may turn; the straight side needs its own swapping output (a third CSB1 or a reverser board, not chosen) | D-746; [FC] L41, L169, L182, L186, L204 to L205; [HC] L22, L57 | PROPOSED |
| G-169 | Fort Langley wye (Phase 3, not at the wellness walls) | three-turnout wye in place of the arrival leg's north part | D-703; [FSP] diagram.toml L31 to L36 | DESIGNED on the map |
| G-170 | Not a track triangle: "triangle strips" in the can cradle; "3 mm triangles" in the unloader seat | riley316's car and unloader notes | review/riley-notes-2026-12-23.md L261, L471 | not relevant to the walls |
| G-171 | The host's "NEW PROPOSED TRIANGLE THERE OPTION": its source was asked of the host; no file read for this sheet names it | | D-824; host background note | NOT KNOWN |

### 2.9 `kitt/layouts/full-size-planned` on every branch

| ID | Fact | Status | Source |
|---|---|---|---|
| G-172 | Present on origin/main (e60094dd), member/joe-braun-FLOW/track-supports, ron/dispatcher, ron/full-layout-view, ron/kitt-link-panels, ron/kitt-link-pictures, ron/planner-turn-round; README.md and map.toml are the same blob on all seven; diagram.toml and track-plan.svg are the same on six; ron/kitt-link-pictures lacks the "Fort Langley" label (older) | read | `git rev-parse <branch>:<path>`; main commit 2da46839 added the label |
| G-173 | "None of this exists"; `planned = true` makes every program that acts on a layout refuse it | DESIGNED | [FSP] README.md L3 to L29 |
| G-174 | 16 blocks: Phase 1 WW, WT (A), WQ (bypass), WE (B), N2; Phase 2 N1, NW, S1, WC (C), WB; Phase 3 ARRS, SM (D), SS, UT, NM, NS | DESIGNED | [FSP] README.md L33 to L37; map.toml L15 to L66 |
| G-175 | 16 turnouts: Phase 1 FW, FE, TW, TL, TN, TE; Phase 2 TS, CS, CN, WY.E, WY.W, WY.S; Phase 3 P1 to P4 | DESIGNED | [FSP] README.md L46 to L50; diagram.toml L9 to L44 |
| G-176 | Left out because not decided: lengths, curves, gaps, turnout sizes, IDs, detectors, readers, tags, signals; the triangle and wye polarity change is not designed; no hatch is drawn in these files | DESIGNED | [FSP] README.md L58 to L63; track-plan.svg labels |

### 2.10 Track supports: spans and loads

| ID | Fact | Status | Source |
|---|---|---|---|
| G-177 | Rails about 2.3 m above the floor; hung from the concrete beams in short steel frames; no floor posts; lowest steel about 2.14 m | DESIGNED | [289] L17 to L18 |
| G-178 | Lounge and east side: cross rails between beams 3 m apart; crossings under a beam: short hangers on the beam underside; at the hatches the shelf stops at the frame and does not touch it | DESIGNED | [289] L30 to L32 |
| G-179 | Nothing fixed to the east wall, lights, ducts, pipes or the sprayed ceiling finish (treated as hazardous) | DESIGNED | [289] L34 to L35 |
| G-180 | Shelf pieces up to 1.85 m; a 1.5 m piece about 11 kg with track and wiring | DESIGNED | [289] L38, L213 |
| G-181 | Carrier rail with a person at mid-span of 2.65 m: 68 % used; carrier tip at hatch 2, 290 deck, person 0.80 m past the last frame: 91 %, the highest; R8 trapeze 53 %; anchor worst pull 1.5 kN (about 1.8 kN at H1), sideways 0.6 kN | DESIGNED (paper, not sealed) | [289] L149 to L161 |
| G-182 | Loads: 19 kg/m single shelf, 25 kg/m at 500 wide; person 1000 N down at the edge or 500 N sideways (estimate); earthquake 1.56 x weight from assumed S(0.2) 1.3, Sp 4.0 | E | [289] L149 to L152, L168 to L170 |
| G-183 | Free under a beam about 211 mm; 44 mm kept beside a track centre everywhere (33 mm needed on straight track) | E | [289] L133 to L136 |
| G-184 | Tolerances proposed: rail step 0.25 mm or less at a joint; level 1 mm per metre; sag 1 mm or less | PROPOSED | [289] L138 to L139 |
| G-185 | R7 cannot move closer to the wall because of the duct enclosure; carrier tip at hatch 2 has 9 % in hand on an estimated track position | E | [289] L178 to L180 |
| G-186 | With the two-track option: R7 stays; turnout starts about 0.28 m south of R7; shelf end widens 250 to 290; R8 needs the wide frame, tracks about 220 to 410 mm apart there | DESIGNED for that option | [289] L290 to L297 |
| G-187 | Wall brackets: nowhere as the main support in Phase 1 (lounge leg about 1.0 m from the new wall); a bracket under the shelf end at hatch 2 would take away the 0.80 m overhang if backing goes in | PROPOSED | [289M] L140 to L152; [289] L101 |
| G-188 | A second engineer must check the load calculation before anything is fixed | decided | D-552; [289] L4 to L5 |
| G-189 | B stands between R6 and R7 with about 1.3 m free; A north of R5 | E | [289] L307 to L308 |
| G-190 | RFID readers: carrier rails start 84 mm from the track centre | E | [289] L309 |
| G-191 | Bypass at A: two loaded cars about 66 mm wide touch at 61 mm track spacing | E | [289] L304 to L305; [289C 8096264319] |

## 3. Power

Each path: wall supply to load. All PROPOSED or DESIGNED on paper; nothing is wired (G-006).

| ID | Load | Supply (model, voltage, rating) | Fuse or breaker | Wire (AWG; mm2) | Connector | Switching device | What removes power on a stop | Source |
|---|---|---|---|---|---|---|---|---|
| G-192 | All mains loads of the layout | 120 V wall circuit N17, shared, breaker not read; layout mains about 4.5 A by sums, 7.8 A by nameplates, under 12 A on a 15 A circuit | GFCI on the whole layout mains (D-331); groups G1 electronics, G2 track, G3 machines, G4 tools | not in this table | | | a GFCI trip of G3: machines rest, hatches open, all track dead; of G1: SR-M and SR-T drop, hatches open | [LH] L734 to L742; D-331 |
| G-193 | Hatch 24 V (magnet 0.25 A, relays and sensors 0.35 A: 0.6 A; hatch 1 also feeds K4a and K4b, 0.61 A) | 24 V supply, floating, 1 A now, 3 A with a motor, one per hatch (candidate GST90A24-P1M, 90 W), on G3 machine strip | 1 A fuse at the supply (W30) | W84 supply to K-S: 16 AWG, 1.3 mm2, 0.5 m; W30 to ES3 or ES4 and back: two 2-core 18 AWG (0.82 mm2, AWG table), plus in one, minus in the other, 12 m there and back, sleeve L | T (screw terminal, ferrule) | K-S1 and K-S2 contacts (master stop) in series; ES3 or ES4, one pole in plus, one in minus | ES3/ES4 press; any master stop (K-S drops, the supply itself stays on); loss of mains | [LH] L288, L420, L441, L495, L723, L726; [HC] L77, L321 to L323; [ES] L111 |
| G-194 | Holding magnet | hatch 24 V behind ES3/ES4 | as G-193 | W34: 2-core 20 AWG (0.52 mm2, AWG table), 1 m, feed 5 m | T at the node box, S (soldered or crimped) at the magnet | OPEN button (NC) in series, then K-MAG contact; diode across the magnet | OPEN button, ES3/ES4, master stop, loss of power; K-MAG coil is on the node's 5 V only | [LH] L289, L305, L424 |
| G-195 | SR1 or SR2 (hatch safety relay) supply | hatch 24 V behind ES3/ES4 | as G-193 | in the cupboard | T | ES3/ES4 poles | as G-193 | [LH] L288 |
| G-196 | K4a and K4b coils (20.8 mA each, 42 mA) | hatch 1's 24 V | as G-193 | W33, 20 AWG in the cupboard, 0.5 m | T | SR1-1 and SR2-1 in series (K4a); SR1-2 and SR2-2 (K4b) | either hatch SR dropping (panel leaves OPEN, hatch stop, a hatch's 24 V lost); hatch 1's 24 V lost | [LH] L292, L423, L726; [ES] L297 |
| G-197 | Hatch motor (NEMA 17, 1.2 A or less assumed) | 24 V hatch supply, 3 A with a motor | not designed (the hatch 24 V path above has a 1 A fuse) | not stated | Rev H J2 (motor feed), J3 (motor) | J2 feed broken by the safety relay; also by ES3/ES4, master stop, either curtain's safety output, the contact edge unit, the close timer (requirement W1); nothing switched in the motor phase leads | W1 to W4 trips latch until a person's reset; driver off at CLOSED and OPEN (W6) | [290] L234 to L237, L350 to L358; [LH] L107; [290M] L76 |
| G-198 | Light curtains and their controllers, contact edge controller | not stated | not stated | M12 5-pole cables, 3 m | M12 | | their safety outputs open the motor feed (W1) | [290] L350 to L352; [290M] L54 to L56 |
| G-199 | Hatch nodes 17 and 18 (about 0.6 A each) | GST40A12-P1J, 12 V 3.34 A, floating, one for both hatch nodes; on G1 electronics | 2 A fuse each (5 x 20 mm fast, fuse block not chosen) | W7: 18 AWG pair each (0.82 mm2), 4 to 7 m | T; C5 (5.08 mm pluggable screw terminal, 2 poles) | none | not cut by a stop: the node keeps reporting; node dark means its blocks read occupied, full stop | [LH] L340, L733; [HC] L72, L75, L291 to L292 |
| G-200 | Track: rails of the output that feeds the hatches (the wellness loop) | command station or booster output, DCC 15 V; trip 2.0 or 3.0 A (not settled) | district trip | W1: 16 AWG tail, 0.5 m, to K4a/K4b; W2: 14 AWG pair (2.08 mm2, AWG table), 10 m loop bus through sleeve T | board's own plug; T | K4a contacts 1, 2 and K4b contacts 1, 2, both rails | panel leaving OPEN, hatch stop, either hatch's 24 V lost: SR drops, K4a/K4b drop, rails dead (0.03 s) | [LH] L293, L334 to L335; [ES] L113, L125; D-822 |
| G-201 | Command station and booster (all track) | two 15 V supplies; 3.40 A and 4.15 A | not stated | W82, W83: 16 AWG (1.3 mm2), 1 m | 2.1 mm barrel plug, 5 A | K-T1 and K-T2 in series, coils from SR-T | SR-T drops on EST, master, K4a.3 or K4b.3 (hatch not proven open or hatch stop), K-V (15 V failed); all track dead in under 0.2 s | [LH] L440, L485 to L500; [ES] L73 to L74, L126 |
| G-202 | Node DCC taps | tap 1 of nodes 17, 18 ahead of K4a (D3); tap 2 behind K4b (A12) | about 32 mA fuse per node, two 510 ohm resistors, in the cupboard | W4: 22 AWG pair (0.33 mm2), 4 to 12 m, sleeve T; W5: 22 AWG pair | T; C3 (3.81 mm coded) | none (tap 2 dies with K4b) | tap 1 stays live when K4 drops | [LH] L147, L337 to L338 |
| G-203 | Stop loop (SR-M, SR-T, K-S and K-T coils; 0.34 A of 1 A) | loop supply 24 V 1 A Class 2 floating, on G1 | 1 A fuse | W81: 18 AWG (0.82 mm2), 0.5 m; W80 master loop 4 x 0.33 mm2 (22 AWG), 35 m, sleeve L | T | MS1, ES5, MS2, ES6 NC blocks in SR-M's two channels | any master button | [LH] L428, L439, L480 to L488, L728; [ES] L297 |
| G-204 | Lamp "you may close" (15 mA) | node 5 V through 220 ohm on the board | none stated | W65: 2-core 24 AWG, 1 m | KK 2 poles; S | node pin D8 | node off | [LH] L427 |

## 4. Logic connections

Node ids, addresses and pins from [LH] L147, L689 to L693 unless stated. All DESIGNED on paper (PROPOSED parts).

| ID | From (device, pin) | To (device, pin) | Means | Each state means | On a broken wire or stopped controller (only where a source says) | Source |
|---|---|---|---|---|---|---|
| G-205 | OPEN-A, contact 1 | SR1/SR2 channel 1 | W31, 4-core 22 AWG, hatch 24 V, 5 m | closed = panel fully back | one OPEN switch stuck or shorted: the other drops the SR, found at the next closing of that hatch | [LH] L290, L421, L664 |
| G-206 | OPEN-B, contact 1 | SR channel 2 | W31 | as G-205 | as G-205 | [LH] L290, L421 |
| G-207 | OPEN-A, OPEN-B second contacts; CLOSED | hatch node D30, D31 (copies of OPEN-A, OPEN-B); D28 (CLOSED) | W35, 6-core 24 AWG, KK 6 poles, node 5 V 0.5 mA, 1 m | inform only | | [LH] L147, L425 |
| G-208 | RESET 1 or RESET 2 (1 NO), K4a rest, K4b rest | SR start | W36, 2-core 22 AWG, hatch 24 V, 5 m; W33 | SR starts only if both OPEN switches are closed and K4a and K4b are at rest | | [LH] L291, L426, L568 |
| G-209 | SR contacts 1, 2 (both hatches in series) | K4a coil, K4b coil | W33, 20 AWG | both hatches proven open = K4a, K4b pulled in | K4a or K4b welded: the other cuts the loop and its channel of SR-T; RESET 1, 2 and T refused | [LH] L292, L663; [ES] L275 |
| G-210 | K4a contacts 1, 2; K4b contacts 1, 2 | both rails of the output that feeds the hatches | W1, W2 | pulled in = loop fed | | [LH] L293 |
| G-211 | K4a contact 3; K4b contact 3, then K-V1, K-V2 contacts | SR-T channel 1; channel 2 | W89a, W89b, each 2 x 0.33 mm2 (22 AWG), loop 24 V, 0.5 m | open = hatch not proven open: command station and booster off by wire | | [LH] L293, L307, L446; [ES] L53, L73 to L74 |
| G-212 | SR contact 3 | hatch node D4 ("safety relay on") | W32, 5-core 24 AWG, KK 5 poles, 5 m | SR on | | [LH] L147, L422 |
| G-213 | Stop pole optos 1, 2 (each with 15 V zener) and opto 3 ("supply present") in the cupboard | hatch node D23, D24, D22 | W32 | a press of ES3/ES4 proves both poles only if opto 3 stays lit while optos 1 and 2 go dark | hatch 24 V off when pressed: all three dark, press not counted; cable crushed: fuse blows or one pole lost, found at each press with 24 V on | [LH] L296 to L301, L670 to L671 |
| G-214 | Magnet terminals (via opto on node board, 4 mA, 5 mm from the node side) | hatch node D5 ("magnet fed") | W34 | lit = magnet fed | | [LH] L147, L424 |
| G-215 | Hatch node D6 | K-MAG coil (node 5 V, behind K-KA) | on board | on = magnet may be fed | K-MAG welded: panel stays shut, loop dead; stop button or push opens it | [LH] L147, L305, L665 |
| G-216 | Hatch node D8 | lamp "you may close" | W65 | on = may close | | [LH] L147, L427 |
| G-217 | Two 38 kHz beams | hatch node D10, D25, D26, D34, D35 | W12 (IDC, 8 wires) | beams clear and tested with their light off before a close | | [LH] L147, L347, L564 |
| G-218 | Five id straps | hatch node | on board | node id 17 (hatch 1), 18 (hatch 2) | | [LH] L147, L689 |
| G-219 | Hatch node | CAN bus | W9, Cat5e, sleeve D, 25 m chain: cupboard adapter, node A, 17, lounge huts, 18, node B | status to RONALD | | [LH] L342, L689 |
| G-220 | DCC command station | hatch node, address 117 (hatch 1), 118 (hatch 2) | DCC accessory address (100 + node id) | one direction = HOLD or "must open", the other = RELEASE or "may close"; use of 117 to 120 not checked against the repo address list | | [LH] L37, L690 to L693 |
| G-221 | Hatch motor boards (Rev H) | station bus ids 5 and 6 "later" | station bus (Cat5e proposed, D-702 (2)) | | | [LH] L693; D-702 (2) |
| G-222 | Hatch node | motor feed, t_w, magnet | none: W8 rule | the board can ask to close and step the motor, but cannot close the feed, skip t_w or hold the magnet on its own | BT10: board reset or hung mid-close, force still limited, feed cut by timer or edge | [290] L359, L401 |
| G-223 | Close request | K4a, K4b (drop, and SR-T with them) before the motor feed can close | requirement W2 | all track dead before the panel moves | | [290] L353 |
| G-224 | Rest contacts of K4a, K4b, SR-T (track proven dead) | motor feed enable, after fixed hardware delay t_w 1.5 s (A) | requirement W3 | | | [290] L321 to L324, L354 |
| G-225 | Either curtain safety output; contact edge unit output; close timer | motor feed J2 (open, latched until a person's reset) | requirements W1, W4 | trip = feed off, spring reopens (revision 9) | a curtain is chosen with self-checking outputs because a plain beam can read clear on a broken wire | [290] L232 to L233, L352, L355 |
| G-226 | Curtain trip while OPEN (optional W9) | K4a, K4b drop | requirement W9 | stops a passing train when someone reaches in | owners to decide | [290] L360, L376 to L377 |
| G-227 | K-MAG | stays on with the track dark; not released by a curtain while CLOSED; released by OPEN, a stop, loss of power | requirement W5 | | | [290] L356 |
| G-228 | Close timer | armed only with OPEN-A and OPEN-B both made at the start; a weld in its own relay blocks the next close | requirement W7 | | | [290] L358 |
| G-229 | K-KA test at a hatch node | only at run start, never while CLOSED or while the magnet is fed (K-MAG would drop, hatch would spring open) | node program | | B32: K-KA test refused while CLOSED | [LH] L149, L806 |
| G-230 | Hatch status | KITT LINK alarms and monitor | not built | shown as "source not built" | | origin/main docs/kitt-link-alarms.md L16; docs/link-monitor.md L460 |
| G-231 | Hatch in the dispatcher: riley316 suggests treating a hatch like a signal or turnout that must prove its position | | | | | review/riley-notes-2026-12-23.md L313 |

## 5. Sequence

### 5.1 Closing a motorized hatch (PR #290 section 6, after Ron's 5.3 steps 1 and 2)

| Step | What moves | What is checked | By which device | Source (ID) |
|---|---|---|---|---|
| 0 | nothing | all trains stopped and held; no train in an opening; every train at least D from a panel (D 0.15 m, 0.41 m with 3 s keep-alive); beams clear, tested light off | RONALD, hatch node beams | [LH] L467, L564 (G-232) |
| 0b | nothing | "may close" on address 117 or 118: lamp on, magnet fed | hatch node D8, D6 | [LH] L565 (G-233) |
| 1 | nothing | close request drops K4a, K4b (and SR-T): all track dead | K4, SR-T (W2) | [290] L320 (G-234) |
| 2 | nothing | fixed wait t_w = 1.5 s from track proven dead (rest contacts of K4a, K4b, SR-T); slower cut takes up to 0.2 s at hatch 2; a train rolls on about 1 s with no stored power (E) | hardware delay (W3) | [290] L321 to L324 (G-235) |
| 3 | panel closes at 50 mm/s or less | 75 mm overlap travelled before the edge reaches the opening (1.5 s); track dead to edge entering opening at least 3 s | motor, Rev H | [290] L325 to L326 (G-236) |
| 4 | panel to CLOSED: hatch 1 about 220 mm, 4.4 s; hatch 2 about 345 mm, 6.9 s | close timer 6.6 s / 10.4 s, latches if CLOSED not reached | close timer | [290] L327 to L329 (G-237) |
| 5 | driver off | CLOSED made on the hard stop; magnet holds | Rev H, magnet | [290] L330 (G-238) |

Keep-alive locomotives stay barred from the wellness loop until their run-on is measured ([290] L332 to L333;
[LH] L766; G-239).

### 5.2 Opening and reset

| Step | What moves | What is checked | By which device | Source (ID) |
|---|---|---|---|---|
| 1 | magnet released | OPEN button, a stop, loss of power; a push of 20 N or less overcomes it | OPEN button, ES3/ES4, K-S | [290] L335 to L336; [LH] L567 (G-240) |
| 2 | panel opens: spring at 100 mm/s or less (damper); hatch 1 at least about 2.2 s, hatch 2 about 3.5 s (revision 9) / belt-driven (riley316) | | spring and damper, or motor | [290] L336 to L337, L145 to L146 (G-241) |
| 3 | nothing | a person looks, sets throttles to 0, presses RESET 1 or 2; SR starts only with both OPEN switches closed and K4a, K4b at rest; track stays off | person, SR | [LH] L568 (G-242) |
| 4 | nothing | RESET T, refused while a hatch is not proven open; command station starts STOPPED, outputs off; "clear stop", speed 0 to every loco, "power on"; B needs a new RELEASE | person, SR-T, RONALD | [LH] L569; [ES] L149 to L150 (G-243) |
| obstruction | feed cut and latched; spring reopens the panel to OPEN | curtain trip, contact edge trip or close timer | W1, W4 | [290] L340 to L343 (G-244) |

### 5.3 Switching on (Ron's 5.4, the hatch steps)

| Step | Action | Source (ID) |
|---|---|---|
| 1 | Electronics on; nodes report DISTRICT DEAD | [LH] L577 (G-245) |
| 2 | Stops released, throttles 0, RESET M: machines have 24 V and stand still | [LH] L578 (G-246) |
| 3 | RESET 1, RESET 2: both hatches proven open; RESET T: command station starts STOPPED, outputs off | [LH] L579; [ES] L149 to L150 (G-247) |

## 6. Failure cases a source states, and what is not covered

| ID | Case | What happens | Covered by | Source |
|---|---|---|---|---|
| G-248 | All power lost | hatches open (spring design); no movement on return | spring, design | [LH] L599 |
| G-249 | Power lost, riley316's drive with no spring | type B stays where it was, free to push (unpowered stepper back-drives); trains safe because track is dead while not proven open; "no power means open" no longer holds. Type A tends to fall shut: weight about 1.5 N against detent about 2 N on 10 mm (A, UNVERIFIED); needs a counterweight, self-locking stage or brake | owners to decide | [290] L116 to L126 |
| G-250 | Type A descending onto a hand | edge force belt slip plus weight, about 21.5 N at 20 N slip; unpowered it may fall onto a hand or a car and trap the hand until lifted; curtains and edge cannot stop a fall | open | [290] L132 to L136 |
| G-251 | Hand-set belt tension tightened in service | slip limit rises toward motor stall about 40 N (A); belt stretch lowers it (door may not close: safe, timer runs out) | BT2, contact edge, curtains | [290] L137 to L144 |
| G-252 | Spring too weak (under about 6.7 N) | push to open over 20 N; under about 6 N may not open unpowered | BT1, BT4; not reaching OPEN in time is a FAULT, no train let in | [290] L302 |
| G-253 | Spring too strong (over about 14.5 N) | panel does not close (safe); opening edge about 24 N at a 20 N spring | BT2, BT8 | [290] L303 |
| G-254 | Clutch set too high (over about 26 N) | edge force over 20 N | BT2; contact edge and curtains cut the feed | [290] L304 |
| G-255 | Clutch seized (single fault) | edge force up to motor stall, about 40 N (A); the clutch alone does not cover it | contact edge and curtains; BT11 | [290] L50 to L51, L305 |
| G-256 | Magnet too strong (over about 25 N) | push to open over 20 N with power on | BT4 | [290] L306 |
| G-257 | Friction high (over about 5 N) | push to open over 20 N; at 5.5 N may stall unpowered | BT1, BT4 | [290] L307 |
| G-258 | Program or board fault | force still set by the clutch; close timer and edge cut the feed | BT10 | [290] L309 |
| G-259 | Test object stiffer than 10 N/mm | at 40 N/mm closing about 16.7 N, opening about 20.5 N; v_open would drop to about 90 mm/s | owner sets k | [290] L310 |
| G-260 | K4a or K4b welded | the other cuts the loop and its SR-T channel | RESET 1, 2 and T refused | [LH] L663; [ES] L275 |
| G-261 | One OPEN switch stuck or shorted | the other drops the SR | found at the next closing; monthly by a person; not at a run start | [LH] L664 |
| G-262 | K-MAG welded | panel stays shut, loop dead; stop button or push opens it | CLOSED does not end | [LH] L665 |
| G-263 | RESET at a hatch with a speed still stored | RESET 1 or 2 feeds nothing; command station off by wire until RESET T, then starts STOPPED | UNVERIFIED: ST2, ST4, B24 | [LH] L668 |
| G-264 | Hatch 24 V cable crushed | fuse blows, or one stop pole lost | each press with 24 V on; by a person monthly; B34 | [LH] L670 |
| G-265 | Hand in an open opening while a train passes | curtains stop the panel, not the train; proposed: 25 mm finger gap all round, 110 mm clear height, loco pull 1 to 2 N (E, UNVERIFIED, BT-S1); optional W9 | owners | [290] L368 to L379 |
| G-266 | A person on a stepladder at the pocket mouth | panel opens without warning near the face; pocket guard | BT8 finger probe | [290] L228 to L229, L399 |
| G-267 | Hatch that opens on power loss or a master stop ends privacy in the room | accepted by both designs; owners to accept | open point 2 | [290] L425; [ES] L36 |
| G-268 | A train over a reversing gap can feed the room until all track is off, under 0.2 s (E) | | | [REV] L59 |
| G-269 | Detector on dead rails reads empty; handled for the hatches (gate task) | | | [FC] L71 |
| G-270 | Locos with a keep-alive run on over dead rails (3 s assumed); every hard-wired dead section relies on measuring this per loco | barred until measured | U-7 open | [FC] L72; [LH] L766 |

**Not covered (stated as open by a source):** the spring question under riley316's drive (G-249); type A hold and
its fall onto a hand (G-250); a small-enough self-checking curtain (UNVERIFIED, [290] L444); contact edge size and
gap g ([290] L445); magnet hold against gap and residual hold ([290] L446); run-on of trains and the 0.2 s cut
([290] L447); car outline, loco heights and pull ([290] L448); the hatch circuit for the motor (motor card, close
timer) is not designed ([290M] L76; [FC] L38, L258, L288); keep-alive locos (G-270).

## 7. Conflicts between sources

| ID | Topic | Source 1 | Source 2 | Which is newer |
|---|---|---|---|---|
| G-271 | Opening force when power fails | Spring opens the panel; "no power means open" ([290] L48; [LH] L20; [ES] L26; D-540 passive safe state) | riley316: NEMA 17 drives both ways through a belt, no spring ([290C 8111347068] item 3, 5) | riley316, 2026-12-27; owners decide ([290] L113 to L114) |
| G-272 | Hand version vs motor | [LH] L753 recommends (a) pulled shut by hand; [REV] L46 "hand first" | D-795 motors from the start | D-795 (2026-12-25 20:00 UTC) wins |
| G-273 | Force limit element | Slip clutch 20 N ([290] L49, revision 9); Ron's slip link 25 N for the hand version ([290] L264) | Belt slip 20 N set by hand tension (riley316) | riley316 newer; not adopted in [290] ([290C 8111764244]) |
| G-274 | Magnet hold | 22 N (Ron's start value, [290] L265) | lets go below 20 N ([LH] L104); about 13 N if a 20 N push must open it fed ([290] L130 to L131); only if needed (riley316) | [290] revision 10 newest |
| G-275 | Hatch 1 wall orientation | PR #290: "north wall (W1)" ([290] L161; [290P] L321) | Layout study: hatch 1 in the W1 west wall ([LS22] L119, L393); map draws hatch 1 on a wall line running north to south at x 800 ([MAP] L114) | PR #290 newer; not resolved; site plan needed |
| G-276 | Hatch 1 rough opening | 150 x 153 mm ([290] L190) | 200 x 200 mm ([CHK] verdict); "200 mm (8 in), the same as hatch 1" ([H2S] L5) | [CHK] and [H2S] (2026-12-25 evening) are later than b546a25 but are coordinator studies, not the hatch design; PR #290 revision 10 kept 150 |
| G-277 | Rough height | 153 mm, sill 2262 (38 below rail), head 2415 ([290] L190) | 200 mm, 50 below to 150 above the rail ([H2O p1]; [CHK]) | not resolved |
| G-278 | Hatch 2 rough width for two tracks | 350 mm ([290] L190) | 370 needed, 450 nominal ([H2O p1]; [H2S] L25; [CHK] finding 1: 350 is 14 mm short to 4 mm clear) | [H2S] newer; PR #290 frozen |
| G-279 | Smallest curve near a hatch | 0.46 m (18 in) ([290] L172) | 559 mm (22 in) layout minimum (L13, proposed); 900 mm or wider asked before framing ([CHK] finding 2); 0.91 m advised for 85 ft cars ([H2O p3]) | not resolved |
| G-280 | Cost of option 2a | $21 to $34 Phase 1, $15 to $24 after Phase 2 ([H2S] L98) | $24 to $38 and $14 to $22 ([SR25] L22; [H2O p4]) | not resolved |
| G-281 | Hatch headroom | 216 and 316 mm ([LS22] L442; [267] section 1) | 191 and 291 mm ([289] L288; [290] L194) | PR #289 newer |
| G-282 | Hatch 1 headroom needed | riley316's lift-up slab needs 220 mm above rail ([267] section 1; riley notes L179) | type A slides up: about 149 mm above clear top, to about 259 mm above rail ([290] L96) | [290] newer |
| G-283 | PR #290 title | "revision 9" (PR title) | body status "revision 10" ([290] L3) | body is at head b3e1cd3 |
| G-284 | Hatch 1 clear height in the first ask | 125 x 133 clear, 150 x 143 rough ([290C 8075745321]) | 125 x 143 clear, 150 x 153 rough after the 110 mm clear height ([290C 8075955143]; [290] L189 to L190) | the later |
| G-285 | Hatch 24 V fuse with a motor | W30 1 A fuse, 18 AWG ([LH] L420) | supply 3 A with a motor ([LH] L107); motor path not designed ([290M] L76) | not resolved |
| G-286 | K4a/K4b type | G7SA-2A2B ([LH] earlier) | G7SA-3A3B ([ES] L92; [LH] L71) | 3A3B (stop design merged into [LH]) |
| G-287 | Which rails go dead | PR #267: a section on each side of each hatch with own relays | Ron: one pair K4a, K4b for both hatches, then all track ([REV] L56) | Ron's, in Phase 1 ([290] L36, pending owners) |
| G-288 | Wellness route direction | D-554: junction westbound, reversing section with auto-reverser | D-699: T-L faces eastbound, no reversing in the hatches; not final until matthew-wahl-FLOW agrees | D-699 newer; then D-773 makes the wellness room part a reversing district again for turning (paper) |
| G-289 | Car outline | riley316's 45 x 80 mm (D-511 (3)) | 66 mm wide, 80 mm high, can on its side ([290] L39) | the latter; still to be measured (D-644) |
| G-290 | Phase of the hatches | Phase 2 (D-712) | Phase 1 (D-733) | D-733 |
| G-291 | Stakeholder report layout page | "wall-mounted shelving" | supports hang from the beams ([289] L310) | PR #289 |
| G-292 | Lounge triangle on the live map | drawn, L3 not used by trains; the map's turn button does not turn trains at the triangle ([MAP] L205, L507) | turning design uses the triangle for turning in Phase 1 ([TD] L91) | design proposals; the map is not updated |

## 8. Not known (and who finds out)

| ID | Item | Who finds out |
|---|---|---|
| G-293 | Door type at each location (A or B) | hatch designer (riley316) after the site is measured |
| G-294 | Type A motion and size at 110 mm clear (tilting, folding leaves, sliding up) | hatch designer (riley316) |
| G-295 | Spring or no spring; type B's passive safe state; type A hold (counterweight, self-locking stage, brake) | host and owners, through the coordinator |
| G-296 | Motor model, belt, pulley, tensioner, magnet, damper: no model named | hatch designer (riley316) |
| G-297 | Headroom at hatch 1 (beam at 191 or 291 mm, head track, deflection gap) and at hatch 2 | track supports designer (joe-braun-FLOW), site visit [289] L271 to L279 |
| G-298 | Studs, pipes, wires, ducts at each opening; free wall beside it for the parked panel; track centres from walls and beams, both faces | track supports designer (site list [289] L271 to L277) |
| G-299 | Loaded can car width and height, tallest locomotive, longest car swing | owner matthew-wahl-FLOW (D-644); site list [289] L280 to L282 |
| G-300 | Track arrangement at hatch 2 (1 to 6, or another); the "new proposed triangle" option the host named | host (D-819, D-824) |
| G-301 | How the panel passes the rails and what supports the track through the wall (deck piece on the sill, its fixing) | hatch designer (riley316); [290] L240 to L245 |
| G-302 | Which side each panel parks on | set on site (riley316, [290] L82) |
| G-303 | Light curtain small enough with safety outputs; fit of the 266 mm curtain at hatch 1 | coordinator (Ron's wiring) and hatch designer |
| G-304 | Contact edge part and controller (sold by quote) | hatch designer |
| G-305 | Safety relay type (SR, SR-M, SR-T); whether G9SA-501 reset acts on press and release | coordinator (Ron's wiring design) |
| G-306 | Motor card and close timer circuit for the hatch; motor feed wire size and fuse | coordinator (Ron's wiring design, W1 to W9) |
| G-307 | Supply voltage and power path of the curtains and contact edge controllers | coordinator |
| G-308 | Where the RESET, OPEN and lamp boxes mount | coordinator and site |
| G-309 | Whether backing is allowed in the walls (D-542 change) | owners |
| G-310 | Trip current of the loop (2.0 or 3.0 A) | owners (D-822) |
| G-311 | Run-on of trains (1 s assumed), the 0.2 s cut, keep-alive locos | coordinator, tests ST3, ST4 |
| G-312 | Test object stiffness k for the 20 N edge figure | owner ([290] L268, L423) |
| G-313 | Panel position of the hatch 2 frame against glass and east wall (plans read to plus or minus 50 mm) | site visit |
| G-314 | Pool table, lights and sprinkler heads under the 2a leg | site visit (joe-braun-FLOW) |
| G-315 | Swapping output for the lounge triangle (third CSB1 or reverser board) and its feed | coordinator |
| G-316 | Anchor type meeting 4 kN pull, 2 kN shear at 60 mm depth; strut connection ratings | track supports designer; second engineer (D-552) |
| G-317 | Whether the side of beam 9 is reachable above the east wall | track supports designer, site |
| G-318 | Seismic S(0.2) for the site | second engineer |

## 9. Proposed connection diagrams (plain text, one page per subsystem)

Lines: `===` power, `---` logic, `###` track (rails). Arrow `>` shows the direction of feed or signal. Every block
and line is from sections 3 and 4; "(not designed)" marks a link no source has drawn.

### 9.1 Hatch n (n = 1 or 2): power and safety, revision 9 with Ron's wiring

```
 120 V wall circuit N17 (15 A, breaker not read)
   |
 GFCI group G3 machines                      GFCI group G1 electronics
   |                                           |
 [24 V HATCH SUPPLY n] floating, 1 A (3 A     [12 V GST40A12] -- 2 A fuse --W7 18 AWG==> [HATCH NODE 17/18]
   |  with motor)                              [LOOP SUPPLY 24 V 1 A] --1 A--W81==> [SR-M] [SR-T]
 1 A fuse ==W84 16 AWG==> K-S1 == K-S2 (master stop relays, coils from SR-M)
   |
   ==W30 18 AWG, sleeve L==> [ES3 or ES4]  pole 1 in plus, pole 2 in minus
   |                              |
   +==> [SR n supply]              +--- opto 1, opto 2 (15 V zeners), opto 3 ---> node D23, D24, D22
   |
   +==> [OPEN button NC] ==> [K-MAG contact] ==W34 20 AWG==> [MAGNET + diode]
   |                              ^                      |
   |                    node D6 --+ (5 V coil, via K-KA)  +--- opto ---> node D5 "magnet fed"
   |
   +==> (hatch 1 only) SR1-1 -- SR2-1 ==> [K4a coil]      SR1-2 -- SR2-2 ==> [K4b coil]
   |
   +==> [MOTOR FEED, Rev H J2] (not designed for the hatch: fuse, wire, motor card)
            ^ opened by: SR n, ES3/ES4, master, curtain A output, curtain B output,
            |            contact edge unit, close timer (W1); latched (W4); enabled only
            |            t_w = 1.5 s after K4a, K4b, SR-T rest contacts prove track dead (W3)
          [Rev H] --J3--> [NEMA 17] --belt or cord, 20 N slip--> [PANEL] <-- spring 10 N (rev 9 only)
```

### 9.2 Hatch n: logic

```
 [OPEN-A c1] ---W31 22 AWG---> SR n ch 1        [OPEN-A c2] ---W35---> node D30
 [OPEN-B c1] ---W31---------> SR n ch 2        [OPEN-B c2] ---W35---> node D31
 [CLOSED]    ---W35---------> node D28
 [RESET n]   ---W36---------> SR n start (in series with K4a rest, K4b rest)
 SR n c3     ---W32---------> node D4
 [beams x2]  ---W12 IDC-----> node D10, D25, D26, D34, D35
 node D8     ---W65 220 ohm--> [lamp "you may close"]
 node        ---W9 CAN Cat5e, sleeve D---> cupboard CAN adapter ---> RONALD
 DCC address 117 (hatch 1) / 118 (hatch 2): HOLD or "must open" / RELEASE or "may close"
 K4a c3, K4b c3 ---W89a/b---> SR-T ch 1 / ch 2 ---> K-T1, K-T2 (command station, booster 15 V)
 [curtain room face], [curtain lounge face], [contact edge unit], [close timer] ---> motor feed (W1, W4)
 Rev H hatch board ---station bus id 5 / 6 (later)---> (not designed)
```

### 9.3 Hatch n: track

```
 command station / booster output (15 V DCC, trip 2.0 or 3.0 A)
   ###W1 16 AWG### [K4a c1,c2] ### [K4b c1,c2] ###W2 14 AWG loop bus, sleeve T### wellness loop rails
                                                                      |
   tap 1 (ahead of K4a) --2 x 510 ohm, 32 mA fuse, W4 22 AWG--> node D3 / C3
   tap 2 (behind K4b)   --W5 22 AWG-------------------------> node A12

 Lounge ###[shelf end, 20 mm gap]### | wall 117.5 | ###[deck piece on sill, fixing open]###[shelf]### Room
                                      [panel plane, room face]
```

### 9.4 Hatch 2: track arrangements (plan, not to scale; wellness room above the wall)

```
 Option 1 (two tracks in the wall)          Option 2a/2b/2c (one track in the wall)
        B                                          B
        |                                          |
       TE  (0.17 m nearer B)                       |
       / \                                         |
 =====/===\===== wall, rough 450 (PR 290: 350)   ==|== wall, rough 200
     /     \                                       |
  N2 (to     E1 (kitchen, Ph 2)                   TE (toe 100 mm outside wall centre)
  lounge                                          / \
  triangle)                                     N2   E1   N2 on R 900 / 700 / 559
                                                         lounge track 0.55 / 0.39 / 0.28 m further out
 Option 3: reverse curve, two tracks 61 apart through 250.
 Option 4a/4b: curve begins 0.09 / 0.27 m inside, 200 / 225.
 Option 5a/5b: one straight track at 10 / 20 deg, 200 / 225, not placed.
 Option 6: turnout where the map draws it, 300.
```

### 9.5 Triangles near the walls (plan, not to scale, map coordinates in brackets)

```
            hatch 1 (x 800)
   WW  ######|###### WA - FW (bypass) - WT (A) - FE ######
   |                                                      #
   | (3.77 m)                                    WE (B)   #
   TN (760.5, 262)                                         #
  /  \   lounge triangle (D-734)                    TE (891.4, 264), 0.37 m inside
 L1    L2                                      ======|======= hatch 2 wall (y 277)
 /        \                                      N2 /      |
TW--L3 1.97 m--TL ----------- N2 3.21 m ----------T2 (852, 296)
 |                                                   \     | E1
 N1 (tail, Phase 2)                          TB R 1.09 m \  |
                                              1.71 m      K1 (891.4, 335.4), 1.62 m south of the wall
                                     TE - T2 - K1 = the proposed TB triangle at hatch 2 ([TD] L113)
```

### 9.6 Track supports at the hatches (section along the track)

```
   beam underside 2591 ......................................... (191 mm above rail at the haunch, 291 elsewhere)
   H1 half hanger (room, beam 8)          R1 two frames (lounge)
     |                                         |
 [deck 250, edges 100]##rail 2300##| J: 20 mm |wall|  |##[deck]## ... R5 to R7 (room east) ... R8 (hatch 2)
   carrier 41 x 82 underside 2185; trapeze underside 2144; anchors 60 mm max
```
