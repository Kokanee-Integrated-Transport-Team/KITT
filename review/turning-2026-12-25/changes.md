# Changes that the turning design brings to other documents, the map page and the control program

2026-12-25. For the coordinator to merge. Paper only; everything is proposed. Source: `turning-design.md`, second version ("TD"). **None of the files named here was changed.**

- (P) = from the plan, (E) = estimate, (S) = simulated. Nothing is measured.
- † = holds only if the owners say yes to the new legs TB or TS (TD section 10, questions 2 and 2a).

## 1. Numbers that are now out of date

| Old | New |
|---|---|
| Reversing sections 1.7 and 1.45 m | two districts: 11.4 m (37 ft) and 30.2 m (99 ft) (P); 29.7 m (97 ft) without TS |
| Seven gap places | **eight** with TS: P-G4 is new, setting **Y** † |
| P-G3 at 0.83 m from its toe | 0.60 m on the redrawn arrival leg † |
| TB 1.48 m | **1.71 m (5 ft 7 in)**, both ends moved 0.15 m † |
| 5.2 m between the hatches | 5.91 m (19 ft 5 in) (P); needed 5.60 m (18 ft 4 in) (E) |
| 14 turnouts at full build-out | today's map has 16 in Phase 3, 20 with TB and TS, 24 with Creston and Nelson (P) |
| Longest wait at a gap 33 to 50 s | 53 to 145 s, table in TD 5.2 (P, E) |

## 2. Report (`report/draft`)

| Page | Change |
|---|---|
| New page `46b-turning.html` | Take in after page 46. Same frame as the other new pages: 10 x 7.15 in |
| 67-wye, "Reversing Sections: Wye and Triangle" | Replaced by 46b. If it stays: delete the rows "Train length limit" and "Beer train exclusion", the drawing of the third leg, and the sentence "No train as currently planned may turn" |
| 41-fit, row "Triangle and wye" | "Reversing districts 11.4 and 30.2 m (37 and 99 ft); gaps in both rails at eight places; two added legs proposed" |
| 78-open-questions, item 8 | Replace the three options by: districts and gap places; leg TB; leg TS; triangle in Phase 1 with N1 as a tail. "No planned train may turn yet: beer trains must keep their direction and the freight train is too long" is no longer true on paper |
| 20-layout, bullet "Triangle and wye"; 15-overview, same item | "not designed" becomes "designed on paper, not tested; see Turning Trains" |
| 20-layout, plan and turnout count | draw TB and TS dashed; 16 turnouts today, 20 with both † |
| 21-test-table | Isolate the far loop, not only the diagonal; cut the programming spur behind P1; "turns clockwise trains forward; others back up once" stays true for the table and must say so for both ways |
| 90-glossary | "Reversing section" becomes "Reversing district: a length of track, longer than the longest train, with its own output that can exchange its polarity" |
| 80-cost, 82-buying | Not counted yet: four turnouts with huts, detectors, signals and tag readers for TB and TS †; one motor shield in Phase 3; soft start parts. **No prices were looked for** |
| 72c-kitt-link-full, line "Triangle and wye: automatic rail ..." | read again against TD 4 |

## 3. Other designs

**Lift and hatch design**
- Turnout after B: move it 0.17 m (7 in) towards B. The gaps W-G3 and W-G4 stay at their places.
- Hatch 2 opening: both tracks pass, about 95 mm (3.7 in) apart at the panel instead of 45 mm (E). Draw it in B15.
- Soft start for each lift section: resistor first, bridged about 0.1 s later (E). Same safety contacts for both.
- RELEASE: until test T3b is passed, only while no train stands on a gap of the same district. Needs one more condition in the RELEASE steps at A, B and D.
- Feed of A and B: from the Windermere output. Feed of D: from the Port output.

**Backing design, third version**
- 2.4, "Still unequal in Phase 3": delete once TS is agreed †. Add U7 and U8 as ways to turn.
- Section "Does it fit?": 5.91 m is confirmed by a second program.
- Guard beams at 0.90 m: taken over by TD 7.4 without change.

**Stop design**
- TD no longer asks for a contact "bridged when no cars-first route is set". It asks for the guard beams instead.
- Hatch 2: judge it by the slower cut of all track. A train over W-G3 or W-G4 feeds the room from output A after K4 has opened.
- ST3: one more line for the shield's outputs, and one run with a train on a gap at hatch 2.

**Full-size system (`full-size-phase1-system.md`)**
- 3.3 and 9: districts are outside, Windermere, Port. The split stations, loop, wellness is given up.
- O5: flags. About 350 to 370 of 256 with 20 turnouts (E). Needs its own answer, with or without the new legs.
- 2.8 and its text on short wye legs: superseded.
- Section list and detectors: draw again. Every gap place is a block limit; no detector serves two districts.

**Test table (`answers/test-table.md`)**
- Section on the wye: isolate N1, both sidings, B7 and W2; three gap places; both rails cut behind P1.

**Phase 1 track, before anything is laid**
- W-G1, W-G2, W-G3 are cut from the start, also if the triangle is not used yet.
- Keep N1 as a tail.
- Leave straight track and shelf for the TB turnout on N2, map x 852 to 861 †.

## 4. Map page (`train-paths/index.html`; work copies `map-dispatch`, `map-turn`)

| Part | Change |
|---|---|
| Track table `P`, for TB † | `N2:'M891.4 264 Q891.4 296 862 296 H852'`, `N2b:'M852 296 H796'`, `E1:'M891.4 264 V335.4'`, `CM:'M891.4 335.4 V384'`, `TB:'M891.4 335.4 A39.4 39.4 0 0 0 852 296'` |
| Track table `P`, for TS † | `S1:'... H592'`, `WLOW:'M592 469.8 A24 24 0 0 1 568 446'`, `ARRSa:'M592 469.8 A24 24 0 0 0 568 493.8 V500'`, `TS:'M568 446 V500'`, `ARRS:'M568 500 A35.75 35.75 0 0 1 496.5 500 V414.8 Q496.5 386.2 468 386.2 H452'` |
| `CR` (Creston) | first turnout at least 0.15 m (6 in) south, it stands where TB begins |
| `ends`, next-track tables, signals | entries for the new pieces and four more turnouts; the turnout at the end of S1 has moved |
| Turning | today only clockwise to counter-clockwise. Add U5 to U8. Every train gets "turn" in both directions |
| Length limits (`WLIM` in `map-turn`, 1.7 and 1.45 m) and the message for trains too long | remove |
| Laps for long trains | add: round the wellness room by L3 and TB; Port Line alone by TS and the wye |
| Dispatcher | long trains use these laps when beer runs. Standing places stay. Measure again; the old numbers do not hold |
| Bookings | two trains with gaps of one district ahead need the same setting (TD 5.2, rule 3) |
| Drawing | colour both districts, mark the gaps, show the flip as a short flash |
| Text "Clockwise is forward" and "At first, all real trains will run forward and face the same way" | reword: no direction is the normal one |
| Text on the triangle: "a track section that can swap its two rails' power" | name the two districts |
| `layout_map_figure.py` | same new pieces; roughed-in places for TB and TS |

- **Measured on the model, not on the page:** TB and TS in the page itself are not tried yet.

## 5. Control program (clone read only, nothing changed)

| File | Now | Change |
|---|---|---|
| `services/pi_services/cror_layout.py` | refuses any track that turns a train round (`reversing`), "until reversing sections are designed" | accept it when every conflict found lies at a listed gap place of a district; else refuse as today |
| layout folder, `block_signals.toml` | no districts of this kind | new entries: district, its gap places, the setting of each, the district's output |
| new: district check at load | none | sums the settings from the track itself and refuses a file whose settings do not fit. **The error of sign in the attack shows why** |
| `services/pi_services/right_of_way.py` | next block, meets at the nearest bypass | booking of a whole passage; standing places that take the full train length; rules 1 to 8 of TD 5.2 |
| the same | equal priority: the lower loco number gives way | oldest beer order first, then waiting time |
| the same | "a meet keeps its decision" | keep, but a booking may be taken back before the last stopping point if a beer needs the way |
| the same | a beer train off a delivery ranks as freight | stays; a beer train that is called to load counts as on delivery |
| `services/pi_services/occupancy.py` | trains and detections | side of the locomotive (side 1 or 2) for each train, changed at each of U1 to U8; train length with couplers |
| `services/pi_services/throttle_modes.py` | refuses AUTO modes, but allows MAIN, PROG, OFF, NONE on any output after a question | refuse all mode changes while in service. MAIN on output B would switch the flip off |
| `kitt/ex-csb1/myConfig.h` | no motor shield; trip limit line is switched off | Phase 3: `EXCSB1_WITH_EX8874`. Trip at 3.0 A for all outputs, read back |
| start block of the command station | no flip mode found | A = MAIN, B = MAIN_AUTO, Phase 3 also C = MAIN_AUTO; read back; power only after that |
| log and alarms | none for flips | count every flip; a flip without a train on a gap is an alarm |
| lift orders | RELEASE by the lift's own state | also "no train on a gap of this district", until T3b is passed |

**Tests to add (no track, no power)**
- Every mix of directions, two and four trains, never two settings at once in one district.
- No deadlock: after every booking all trains can still reach every place.
- A long train is never given a standing place in the wellness room.
- Beer first, also against a long train that is already waiting longer.
- A wrong setting in the layout file is refused at load.
- One train over P-G1 and W-G1 at once, both needing a flip.
- `rule_model.py` can serve as a second opinion. It shares no code with the control program.

## 6. Order of work

1. Owners: gap places, TB, TS, triangle in Phase 1.
2. Site: free space for TB, TS and the arrival bend; wall to wall at A and B.
3. Map page and layout plan with the new pieces.
4. Control program: districts and bookings, with tests on paper.
5. Bench: T1, T2, then T3, T3b, T3c. Only after the emergency stop is finished and the power ban is lifted.
