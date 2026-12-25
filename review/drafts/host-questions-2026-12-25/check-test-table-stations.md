# Check of test-table.md and stations.md

2026-12-24, for Ron XXIII. Read only. I opened the cited decisions, files, issues and web sources, ran the geometry script again on a copy, and added my own sums. (E) = estimate. UNVERIFIED = nobody has checked or measured it.

## Recommendation

Use both files, but correct these six points first. No answer is wrong from end to end. Two points are safety holes.

1. **SAFETY, both files: a loaded beer car is wider than they assume.** The can lies on its side along the track (D-671), so the load is about 66 mm wide (UNVERIFIED, D-644). Tracks 2 in (50.8 mm) apart do not clear it. D-643 already widens the tracks at the beer zones to about 61 mm. Neither file cites D-643.
2. **test-table.md: by its own stopping rule, no locomotive can meet another in the oval's sidings.** It says single locomotives can.
3. **test-table.md: the real unloader does not fit at B8 as drawn.** Sheet 2 can only have a stand-in there.
4. **stations.md: the next track must be about 0.21 m away, not 0.20 m,** and its depths "from the wall" are only true where the track is 193 mm from a wall. By the pool table it is not.
5. **stations.md is one decision behind.** D-719 already decides the ELEV-LOAD and ELEV-UNLOAD names and the bypass at C.
6. **stations.md: 2.7 m at place C does not fit on the host's own map** once the south leg moves. It fits only if the curves are rebuilt at 22 in.

## 1. The can is wider than the track spacing allows (SAFETY)

Half of a 66 mm can is 33 mm. Half of a locomotive is about 18 mm (E, 10 ft 3 in wide).

| Side by side | Track centres needed, before any margin | At 50.8 mm | At 61 mm (D-643) |
|---|---|---|---|
| Two locomotives | 36 mm | clear | clear |
| Loaded can beside a locomotive or box car | about 51 mm | **touches** | about 10 mm clear |
| **Two loaded cans** | **66 mm** | **hit** | **hit, by about 5 mm** |

- test-table.md used 45.5 mm between centres (NMRA RP-7.1). That is for normal rolling stock, not for a can.
- At the 54 mm that a can beside a locomotive needs (51 plus 3 mm margin), the script gives **zero** clear length in B4 and in N3 on sheet 2. So N2 and N3 are not "a true passing place" for a loaded beer train.
- Widening N3 to 61 mm repairs most of it: 0.66 to 0.70 m clear (E, my formula). A 0.45 m train needs 0.62 m, so it fits.
- **61 mm is not enough for two loaded beer trains side by side.** That needs about 70 mm, or a rule in RONALD that two loaded cars never pass there. D-691 and D-692 want several trains at once, so this can happen. I found no record that raises it. It needs a decision.
- D-643 covers both beer zones, and D-644 asks for the measurement on the oval too. D-696 puts both zones on B4. So the oval's **B4 itself** may have to move about 10 mm. test-table.md says sheet 1's sidings are "untouched". D-698 still holds: nothing moves before the host measures.

**Five-minute check for the host, no power:** put a real can on its car on B4, and a locomotive on B3 beside it. See if they touch.

## 2. test-table.md, answer by answer

### (1) What the table is today: holds
- README, drawing, D-246, D-323, D-330, D-408, D-456 and D-693 say what the file says.
- Drawing error confirmed: the north track is 2 px (8.5 mm) from the edge and the south track 22 px (93 mm). The oval is 42 mm too far north.
- "Phase 0 table": I searched the records, main, and the titles and text of GitHub issues and PRs. No hit for a test table.

### (2) Two stages: holds with a change
- The script gives the same numbers again: 284 mm clear in B4 and B6. Two 0.45 m trains cannot meet there.
- **Error:** the file says one locomotive alone (241 mm) fits. Section 3.4 of the same file takes 170 mm off for stopping. 284 - 170 = **114 mm**. A 241 mm locomotive needs 411 mm. Even with tracks 40 mm apart accepted, 387 - 170 = 217 mm is too short.
- So gate 3 ("two locomotives alone have met at a siding") **cannot be passed automatically** on the oval as drawn. As written, stage 2 would never start.
- **Correct gate 3:** two trains follow each other automatically, and one train waits in a siding while the other passes only if the measured clear length allows it. If it does not, that meet becomes the first test of sheet 2.
- It is not all new: `multi-train-logic.md` O1 already says the pair, and probably the beer trains, do not fit.

### (3) The two-sheet layout: holds with a change
What I could not break:
- All joints meet, no crossings, no curve under 22 in, nothing off the plywood, no turnout over the sheet joint. The saved drawing is identical to a fresh run.
- RV really is the only useful section to reverse. Turning works as described.
- Peco's own page gives 258 mm, 12 degrees, 1524 mm for the SL-E88.
- MAIN_AUTO and BOOST_AUTO exist in DCC-EX, and the DCC-EX page says the swap follows a short or overload.
- The 8 x 8 ft square: I tried a second way in, a turnout in the middle of the east curve. It needs 1364 mm of height and the sheet has 1219. So "does not fit" holds for the two ways tried, not for every way.

What must change:
1. **N3 needs about 61 mm to N2** (section 1), not 50.8 mm.
2. **The unloader does not fit at B8.** It needs the next track 0.19 to 0.21 m away. East of the hatch only about 0.34 m of B8 has that, and the label "UNLOADING" (x = 3440) stands outside it. On the other side the machine wants 193 mm to a wall, but the track is 38 mm from the table edge. Use a stand-in on the table, or hang a frame off the edge.
3. **Arms and zone nodes are missing.** D-651 (two arms per beer siding), D-652 (one node with its own supply per beer siding) and D-642 (an arm on the oval's north bypass) are not counted in the material list. "Seven more controllers" covers turnouts only.
4. **Power for the rest of sheet 2 is not assigned.** Option (a) says who feeds RV and the sheet 1 straights. It does not say who feeds N0, N1, N2, N3, B7, B8 and S0.
5. **The booster forgets the swap mode.** The DCC-EX booster example sets the outputs to plain BOOST each time RailSync returns. Our handler must set RV's output to BOOST_AUTO every time, and read it back.
6. **Edge:** with the track 37.6 mm from the edge, a loaded can comes to about 5 mm from it. The edge strip must stand outside the plywood, and no signal fits on the outside of that track.

### (4) Rolling stock: holds
- I read RP-11 (March 2018) in full. HO: 22 in is class I (freight cars to 60 ft with body couplers). 60 ft four-axle diesel: class J, 23 in. Six-axle diesel up to 70 ft: class N, **32 in**. 85 ft passenger car: class O, **36 in**. All as the file says.
- Small addition: RP-11 also advises a No. 6 turnout for classes N and O. A 12 degree Peco turnout is about No. 4.8 (computed). So push the long cars through the turnouts too, as the file's test list already does.

### (5) Digital copies: holds with a change
- Confirmed on main: the oval is the built-in path in `link_layout.py` line 52, `block_lights.py` line 66, `table_routing.py` line 50 and `occupancy.py` line 1741. In `link_layout.py` and `occupancy.py` it is only a default that can be changed at start.
- **Gap (SAFETY):** "if the names differ, nothing may move" does not say who stops the train. The Pi alone cannot: a train driven at the CSB1 bypasses the Pi (D-425). The command station needs its own refusal, or its track power must stay off until the names match.
- The clash with D-582 is real and correctly described.

## 3. stations.md, answer by answer

### (1) Machine sizes: holds with a change
- Confirmed: elevator frame 190 x 110 x 60 mm (I measured the file again), unloader 213.5 x 224 x 122 mm, cover 241 x 245 x 129 mm, room face 338 mm from the wall, 248 mm behind the elevator, BOS case 44 mm off the wall.
- **0.20 m to the next track is too tight.** The file says it also clears the elevator. It does not: the elevator's room face is 358 mm from the wall, so 165 mm from the track centre. Add 33 mm (half a can) and 10 mm spare: **208 mm**. The wider cover gives up to 201 mm. Use **0.21 m** (E).
- **The depth is only right with the track 193 mm from a wall.** By the pool table the main line is about 0.43 m from the wall and the sidings are on its room side (D-549). There the elevator's room face is about 0.66 m from the wall (E), not 0.45 m. The file's own section 1.4 notes the mismatch, but its table and the map rectangles do not follow it.
- Correct wording: "0.45 m and 0.35 m from the wall where the track is 193 mm from a wall (place C). By the pool table, draw the machine from the siding, not from the wall."
- D-643 (61 mm at the beer zones) belongs in section 1.4 as the least spacing where no machine stands.

### (2) Names: holds with a change
- **D-719 (01:35 UTC 2026-12-25) already decides it:** ELEV-LOAD-nn up, ELEV-UNLOAD-nn down. It reads place D as ELEV-UNLOAD-02. The file asks the host for a yes that they gave.
- The host's map page already shows the new names. Take it off the to-do list.
- The line references in `docs/equipment-tags.md` and `handoff/ron.md` are right. No tag checker exists on any branch.
- **Still to ask:** (a) close the LIFT class, (b) a tag class for the unloader, (c) is D really ELEV-UNLOAD-02 (Ron's reading).
- D-719 says ELEV-UNLOAD-01 "stands with BOS-01 at the unloading place". So BOS standing somewhere else is still a wish (D-720), not a decision.

### (3) BOS apart from the lifts: holds
- The BOS protocol confirms it: BOS sends TAP and shows a state. It has no message to a lift.
- Careful with "it never commands a machine": in the protocol's own example the Pi starts the whole delivery on a tap. A tap far from the lift still ends in moving machines. The file's four items that stay at the lift are therefore needed, not optional.
- **SAFETY:** D-509 names BOS as a station with its own stop button. Until matthew-wahl-FLOW changes that, BOS keeps one, wherever it stands.
- The BOS board has a plain serial link today. A station bus needs extra parts on it (not designed).

### (4) Third siding at D: holds with a change
- 14 turnouts checked: I count 14 on the host's map too. A third siding makes 16.
- The host asked for this siding as a wish to design (D-720). The advice is against it, so put it as a question, not as a result.
- **Two sources disagree on the space.** The study says the track is about 0.18 m from the office fronts. On the host's map it is about 0.52 m. The file gives only the first. With 0.52 m the unloader fits easily; with 0.18 m it does not. Only a measurement settles it.
- The map draws the two tracks at D about 0.50 m apart, so the 0.21 m is available there.

### (5) Bypass at C: holds with a change
- **D-719 already says it:** if C is the unloading place, a bypass is built beside it. Only the length and side are open.
- **"3.05 m as drawn" is too long.** That counts from above the wye turnout's toe. From the toe to the start of the south turn the map has 100 units = **2.77 m**.

| How counted (E) | Now | South leg moved 0.4 m for the locker doors |
|---|---|---|
| Host's map as drawn, from the toe | 2.77 m | **2.37 m** |
| Rebuilt with 22 in curves | 3.4 m | 3.0 m |
| Needed at 0.21 m spacing, gentle curves | 2.7 to 2.9 m | same |
| Needed, 20 degree version | about 2.1 m | same |

- So: "fits if the wye and the south turn are laid at 22 in; on the map as drawn it misses by 0.3 m or more after the move. The 2.1 m version fits in every case." The file says "misses by a few cm".
- Trains on the through track run above the place where a person takes the can. The file does not mention the catch that `supports.md` line 71 requires under every transfer point.

### (6) Labels: holds with a change
- The 25 feet per inch rule is on the cited page. The page gives no number for bad conditions; the 1 to 150 figure comes only from the second source's search summary (UNVERIFIED).
- **12 mm is slightly too small by the file's own safer rule.** At 2 m from the shelf the eye is 2.12 m away, which needs 14 mm. Use **15 mm**, or accept reading from 1.5 m.
- Everything else is marked (E) and is reasonable. The print and hold test at the end is the right way to decide.

## 4. Where the two files disagree
| Point | test-table.md | stations.md | Use |
|---|---|---|---|
| Space beside an unloader | not mentioned | 0.19 to 0.20 m | 0.21 m |
| Half width of a loaded car | not mentioned | 33 mm | 33 mm until measured |
| Beer train length | 0.45 m | 0.42 m | measure (D-644, D-702) |

## 5. Still open
- Can diameter, loaded car width, train lengths, real siding spacing: not measured (D-644, D-720).
- Two loaded beer trains side by side: wider tracks or a RONALD rule. Needs a decision.
- Whether the polarity swap beats the neighbour's trip (P5-402): bench test only.
- Distance from the track to the office fronts at D; height under the beam at C.
- I did not check: the traffic effect of a siding at C, tape durability, the elevator's total height.

## Sources
- D-425, D-509, D-549, D-582, D-642 to D-644, D-651, D-652, D-671, D-691, D-692, D-696, D-698, D-702, D-719, D-720; `review/zone-barrier-arms-design-2026-12-23.md` 3.7; `review/riley-notes-2026-12-23.md`; issues #172, #173; `feature/bos-1`; `out-2026-12-24/multi-train-logic.md` 4.4; `out-2026-12-24/train-paths/index.html`
- NMRA RP-11: https://www.nmra.org/sites/default/files/standards/sandrp/General/RP/rp-11_2018.03.03r.pdf (read in full)
- NMRA RP-7.1: https://www.nmra.org/sites/default/files/standards/sandrp/General/RP/rp-7.1_tangent_track_centers_and_clearance_diagrams_2019.01.pdf (13 ft Classic, 14 ft Modern)
- DCC-EX: https://dcc-ex.com/trackmanager/index.html (read) and https://dcc-ex.com/ex-commandstation/rtr-booster.html (search extract)
- Peco SL-E88: https://peco-uk.com/en-us/products/turnout-large-radius-right-hand-2 (search extract)
- Letter size: https://www.safetysign.com/determine-correct-viewing-distances (read)
