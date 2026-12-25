# Turning every train at full length, in every direction

2026-12-25, second version. Paper design, proposed. Nothing is built, powered or measured.

- This version works in the attack of the same day (`attack.md`). Section 12 says what became of each fault.
- Drawing: `turning.svg`. Report page: `46b-turning.html`. Changes for other documents and programs: `changes.md`.

**How numbers are marked**
- (P) = from the plan: the drawn track of `train-paths/index.html` at 36.1 map units per metre, with the new legs of section 3.2.
- (S) = simulated with `rule_model.py`: a simple model on paper, steady speed 154 mm/s (6 in/s), no braking curves, no lost detections.
- (E) = estimate. (D) = read in the DCC-EX documentation or program on 2026-12-25.
- (M) = measured. **There is no (M) in this file, because nothing has been measured.**
- UNVERIFIED = could not be proven on paper. The test that proves it is named.

**Words**
- *Clockwise* and *counter-clockwise* are only names for the two ways round. Neither is preferred anywhere in this design.
- *Polarity*: which rail is fed from which side of the supply. *Flip*: exchanging the two.
- *District*: a stretch of track with its own power output. *Reversing district*: one whose output can flip.
- *Toe*: the single-track end of a turnout. *Leg*: one of its two other ends.
- *Pushed*: cars first, locomotive behind. *Pulled*: locomotive first.
- Section names (WW, N2, ...) are those of the map page.

## 1. The answer in seven bullets

- **No train gets shorter.** The mistake was to isolate only the short third side of the triangle and of the wye. Isolate the long track beyond them instead: the wellness room (11.4 m, 37 ft, from gap to gap) and the whole BC Rail Port Line (30.2 m, 99 ft) (P). The longest train is 5.1 m (17 ft) (E).
- **It holds on paper.** Three programs, written separately, find no short circuit left with these gap places. The flip happens with the whole train inside, with at least 6.3 m (20 ft 8 in) of run to spare (P, E).
- **One part of the plan does work one way only: the track, not the trains.** Running forward, a clockwise train can become counter-clockwise, but never back again (proof in 3.1).
- **The cure is two more legs, laid the other way:** TB beside the wellness room, 1.7 m (5 ft 7 in), Phase 2, and TS at the arrival, 1.5 m (4 ft 11 in), Phase 3. Two turnouts each. With both, every train has the same number of ways to turn whichever way it runs: two in Phase 2, four in Phase 3, all forward, all pulled.
- **Several trains at once:** a train books its whole passage in one step, and beer goes first. In the model, 16 mixes of directions with four trains ran 192 hours without two trains on one track, without contrary gaps, and without a deadlock (S).
- **Phase 2 has one limit that is not about direction.** Only one place there takes the 20-car freight, so with both beer trains out not every move is possible (3.7). A second long track would cure it.
- **Phase 1 as planned cannot turn anything,** because it is a plain loop. It can if the triangle and 3.2 m (10 ft 6 in) of the Phase 2 track (N1) are used from the start. Beer trains load and unload either way round with four light beams at each lift.

## 2. Where the gaps go

### 2.1 Check of the finding

Programs: `turning_check.py` follows the left and the right rail one by one and reports where they meet. `attack_check.py` and `final_check.py` do the same in other ways; neither uses the others. All agree.

| Case | Result |
|---|---|
| Phase 1 as planned (loop only), no gap | clean: no reversing district needed |
| Phase 1 with the triangle in use, no gap | short circuit |
| The same, Windermere gaps | clean |
| Phase 2, no gap | short circuit |
| Phase 2, Windermere gaps | clean |
| Phase 3, only one of the two districts | short circuit |
| Phase 3, both districts | **clean** |
| Phase 3, both districts, plus TB, Creston and Nelson | **clean** |
| Phase 3, both districts, plus TB and TS, eight gap places | **clean** |

**What I correct in the finding**
- `polarity.py` has several section lengths that are too low, mainly ARRS (246 for 295), WW (128 for 136) and S1 (315 for 328). The sums become 29.5 m and 9.6 m instead of 28.1 m and 9.3 m (P). Both changes are in our favour.
- With the gaps at the real places below, not at the toes, the ways are 29.7 m and 11.4 m. With the arrival leg drawn for TS the first becomes 30.2 m.
- A joint list cannot show that turning works one way only. Section 3 does.
- Leaving out one of the gaps does not by itself make a short circuit. But then the district is joined to its neighbour and cannot flip. **All gaps of a district are needed.**

**Scale**
- The permit drawing gives the suite as 77 ft 4 in x 39 ft 6 in, that is 23.57 x 12.04 m (P, from the layout study of 2026-12-22).
- The map outline is 832.7 x 434.5 units. That is 35.3 units per metre one way and 36.1 the other.
- So 36.1 is right to about 2 %. The curves are sketched, and the report allows 15 %. Even with every length 20 % shorter, the 5.1 m train keeps 4.0 m (13 ft) of run inside the wellness room.

### 2.2 The gap table

- Every gap: **both rails, opposite each other**, about 1 mm (0.04 in) wide (E), filled so that it cannot close, rail heads level.
- Every gap lies beyond the frog of its turnout. The turnout, frog included, then belongs to one district only.
- "From the toe" = along the track, from the toe of the turnout named.

| Gap | Section, turnout | From the toe | Map x, y | Setting it needs | Needed from |
|---|---|---|---|---|---|
| **W-G1** | L1, west leg of the lounge turnout (toe on WW) | 0.79 m (2 ft 7 in), middle of L1 | 751, 288 | N | Phase 1 if the triangle is used, else 2 |
| **W-G2** | L2, east leg of the same turnout | 0.79 m (2 ft 7 in), middle of L2 | 770, 288 | W | the same |
| **W-G3** | N2, leg of the turnout after B (toe on WE) | 0.97 m (3 ft 2 in) | 877, 293 | W | the same |
| **W-G4** | E1, other leg of that turnout | 0.97 m (3 ft 2 in) | 891, 299 | N | Phase 2; cut it when E1 is laid |
| **P-G1** | NA, straight leg of the wye's west turnout (toe on NB) | 1.11 m (3 ft 8 in), middle of NA | 568, 296 | M | Phase 3 |
| **P-G2** | WYE, curved leg of the same turnout | 1.11 m (3 ft 8 in), middle of WYE | 563, 312 | Y | Phase 3 |
| **P-G3** | arrival leg, south leg of the turnout at the end of S1, as redrawn in 3.2 | 0.60 m (2 ft), middle of its 1.22 m | 573, 479 | M | Phase 3 |
| **P-G4** | TS, the new leg | 0.75 m (2 ft 6 in), middle of TS | 568, 473 | **Y** | Phase 3, with TS |

- *Setting*: each district has two. **Windermere district: N** matches the Nelson side, **W** matches the Windermere side. **Port district: M** matches the main side, **Y** matches the wye leg.
- Without TS, P-G3 stays 0.83 m (2 ft 9 in) from its toe (map 556, 472) and P-G4 does not exist.
- Every gap lies at least 0.34 m (13 in) beyond the end of a turnout 0.26 m (10 in) long (P, E).
- Hatch 2 lies 0.37 m (15 in) from its toe (P), so W-G3 and W-G4 are on the lounge and kitchen side of it. Both hatches are inside the Windermere district.
- Rails cut for the block detectors stay as they are. Each gap here is at the same time a block limit: nothing may be fed across it.
- All these places are from the map. **Mark them on the real shelf after measuring, before the track is laid.**

### 2.3 What each phase needs

| Phase | Gaps | Reversing outputs | Can trains turn? |
|---|---|---|---|
| 1 as planned: loop, no triangle | none in use | none | **No.** By hand only |
| **1 with the triangle and N1 as a tail (recommended)** | W-G1, W-G2, W-G3 | 1 | Yes, both ways, each with one back-up move |
| 2 | add W-G4 | 1 | Clockwise to counter-clockwise forward; back with a back-up move |
| **2 with TB (recommended)** | the same four, no more | 1 | **Yes, both ways, forward only** |
| 3 with TB only | add P-G1, P-G2, P-G3 | 2 | Yes, but only clockwise trains can turn away from the lifts. **Not equal** |
| **3 with TB and TS (recommended)** | add P-G4 as well, eight in all | 2 | **Yes, four ways for each direction, two of them away from the lifts** |

- Phase 1 without the triangle in use still needs W-G1, W-G2 and W-G3 **cut now** and bridged with a wire link. Cutting laid track later at 2.3 m height is the thing to avoid.
- The tail N1 is Phase 2 track laid earlier, not extra track. Freight with 6 cars needs about 2.5 m (8 ft) of it, 3.2 m is there (P, E).

## 3. The moves

### 3.1 Why the drawn track turns trains one way only

- A track without a change of direction can be run backwards in time. If a clockwise train could reach counter-clockwise by some way, then the same way run in reverse also starts clockwise and ends counter-clockwise.
- So a leg that turns clockwise trains can never bring them back. Both the triangle and the wye are drawn that way.
- The programs confirm it: in Phases 1, 2 and 3 a clockwise start reaches both ways round, a counter-clockwise start reaches only its own.
- In the model of Phase 3 without new legs the 16 mixes of directions fall apart into separate groups: a train that has turned to counter-clockwise can never bring back the mix it came from (S).
- The cure must therefore be **a leg laid the other way**, not a rule. One for each place: TB for the triangle, TS for the wye.

### 3.2 The two new legs, proposed

**TB (turn-back leg at the wellness room), Phase 2**
- **Where:** the corner between E1 and N2, just outside the wellness room, over the lounge floor by the demising wall. It makes the turnout after B into a triangle.
- **From** E1, map 891, 335 **to** N2, map 852, 296. Both ends moved 0.15 m (6 in) against the first version, because the turnout on N2 needs 0.26 m (10 in) of straight track and had 0.13 m.
- **Shape:** quarter circle, radius 1.09 m (43 in), length 1.71 m (5 ft 7 in) (P). That is wider than the 0.91 m (36 in) advised for 85 ft passenger cars.
- **Needs:** two turnouts with huts, and shelf in a corner of about 1.1 x 1.1 m (3 ft 7 in).
- **Power:** outside both districts, on the ordinary output. **No further gap, no further flip** (checked).
- 1.55 m (5 ft 1 in) of N2 is left west of it: a beer train can stand there. Between W-G3 and the far end of the new turnout 0.43 m (17 in) is left (P).
- **To check on site:** free corner, door swing, sprinklers. If Creston is built, its first turnout must move at least 0.15 m (6 in) south, because it is drawn at the same spot.

**TS (turn-back leg at the arrival), Phase 3**
- **Where:** straight on south from the end of the C siding (map 568, 446) to map 568, 500. Length 1.50 m (4 ft 11 in), no curve (P).
- **It fits after a redraw.** The attack's trial curve crossed the C siding. Here TS begins where the siding ends, the two turnouts stand toe to toe, and the siding stays as it is.
- **The arrival leg changes:** it leaves the end of S1 as the mirror image of the west corner, joins TS at map 568, 500, and runs round to the offices in a half circle of 0.99 m (39 in) radius. Today that bend is 0.39 m (15 in) as drawn.
- The turnout at the end of S1 moves 0.17 m (7 in) east, to map 592, 470. Both its legs then have 0.66 m (26 in) radius instead of 0.35 m.
- **Price in space:** the lowest point of the arrival bend moves 0.24 m (10 in) towards the suite entry, to map y 536. The wall line of the suite is at 554.5, 0.52 m (20 in) further (P).
- **Power:** one more gap place, P-G4, both rails. **No third district.** Its setting is **Y**. The attack says M; that is an error of sign (12.2). With M in the program's table, two trains could be let onto P-G4 and P-G3 at once, and all track would stop.
- **To check on site:** entry door swing, headroom, sprinklers, the wall opening beside S1.

**What the two legs also give: laps without the lifts and without any flip**

| Lap, both ways round | Length (P) | Passes |
|---|---|---|
| Round the wellness room: N1, L3, N2, TB, kitchen, west leg | 26.2 m (86 ft) | C; not A, B or a hatch |
| Port Line alone: Port Line, TS, west leg at C, wye | 34.8 m (114 ft) | C, D; not A, B, a hatch or the kitchen |
| Big lap round the wellness room: Port Line, N1, L3, N2, TB, kitchen | 52.2 m (171 ft) | D; not A, B or a hatch |
| Nelson Line through the wellness room, as before | 34.4 m (113 ft) | A, B, both hatches |

- So a long train needs the wellness room only when somebody wants to see it there. The dispatcher should use the other laps when beer runs.
- On the Port Line lap P-G4 and P-G2 are 4.49 m (14 ft 9 in) apart. A long train stands on both at once. Harmless: both need Y.

### 3.3 The eight turning moves, all forward, all pulled

"Free run" = way from the moment the last wheel leaves the previous gap with the other setting, until the first wheel touches the next one. In between the whole train stands inside the district. The flip happens at the end of that run.

| Move | Way | Phase |
|---|---|---|
| **U1** clockwise to counter-clockwise | wellness room, N2, L3, N1 west | 2 |
| **U2** clockwise to counter-clockwise | N1, L3, N2, wellness room | 2 |
| **U3** clockwise to counter-clockwise | C, WYE leg, Port Line | 3 |
| **U4** clockwise to counter-clockwise | Port Line, WYE leg, C | 3 |
| **U5** counter-clockwise to clockwise | kitchen (E1 north), TB, N2, L2, wellness room | 2, TB |
| **U6** counter-clockwise to clockwise | wellness room, L2, N2, TB, kitchen | 2, TB |
| **U7** counter-clockwise to clockwise | west leg southwards, TS, Port Line | 3, TS |
| **U8** counter-clockwise to clockwise | Port Line, TS, west leg northwards | 3, TS |

**U1, step by step**
1. The train enters the wellness room clockwise over W-G1 (from Nelson, setting N) or W-G2 (from the loop, setting W).
2. It passes A by its bypass, then B. The last car leaves the entry gap. The whole train is now inside.
3. The locomotive reaches W-G3, which needs W. After W-G1 **the district flips here**; after W-G2 nothing flips.
4. N2, straight on over L3, N1 westwards. The train now runs counter-clockwise, to C or to the Port Line.

**U2**
1. Clockwise on N1, straight on over L3 to N2.
2. Over W-G3 into the wellness room, counter-clockwise, setting W. If the district stood at N, it flips at this first touch; no other train may be on a gap then.
3. It leaves over W-G2 (no flip) or W-G1 (**flip**, whole train inside).

**U3 and U4**
1. U3: from C over the WYE leg and P-G2 (setting Y), then NB and the Port Line counter-clockwise.
2. It leaves over P-G3 (setting M): **flip**, whole train inside.
3. U4 is the same track the other way: in over P-G3 with M, out over P-G2 with Y, **flip** there.

**U5**
1. Counter-clockwise through the kitchen, north on E1, left over TB to N2. The train now runs clockwise.
2. L2, W-G2 (setting W), wellness room.
3. It leaves over W-G3 (no flip) or W-G4 (**flip**, whole train inside).
4. Since its own last touch of W-G1 the train has run 25.9 m (85 ft) outside (P): it can never stand on W-G1 and W-G2 at once.

**U6**
1. In over W-G4 (setting N) or W-G3 (setting W), counter-clockwise past B and A.
2. Out over W-G2, setting W. After W-G4 **flip here**, whole train inside.
3. N2 eastwards, TB, south on E1: clockwise.

**U7 and U8**
1. U7: counter-clockwise from N1 down the west leg, straight on over TS and P-G4 (setting Y) into the Port Line, now clockwise.
2. It leaves over P-G1 (setting M): **flip**, whole train inside. 30.4 m (100 ft) from gap to gap (P).
3. U8 is the same track the other way: in over P-G1 with M, out over P-G4 with Y, **flip** there.
4. They are the mirror image of U3 and U4: no lift A or B, no hatch, no corner of the wellness room.

**Proof by length** (gap to gap less the full train length, couplers included; P and E)

| Train | Length | Windermere district, 11.4 m | Port district, 30.2 m |
|---|---|---|---|
| BEER-01, BEER-02 | 0.47 m (1 ft 7 in) | 10.9 m (35 ft 9 in) free | 29.8 m (98 ft) free |
| FREIGHT-01, 6 cars | 1.84 m (6 ft) | 9.5 m (31 ft) | does not run there |
| PASS-01 | 4.9 m (16 ft) | 6.5 m (21 ft) | 25.3 m (83 ft) |
| FREIGHT-01, 20 cars | 5.1 m (17 ft) | **6.3 m (20 ft 8 in)** | 25.1 m (82 ft) |

- In the program's walk along each move, contrary gaps under one train at the same time: **none, in any case**.
- N2 and L2 together are only 3.0 m (10 ft) between W-G3 and W-G2. A long train on the Windermere loop therefore stands on both at once. That is harmless: both need the same setting.

### 3.4 Every train, every direction

Plain running never turns a train. It flips only where the table says so.

| Way through | Clockwise | Counter-clockwise | Flip |
|---|---|---|---|
| Round the Windermere loop | in W-G2, out W-G3 | in W-G3, out W-G2 | none |
| Nelson Line through the wellness room | in W-G1, out W-G4 | in W-G4, out W-G1 | none |
| From Windermere to Nelson | in W-G2, out W-G4 | in W-G3, out W-G1 | one, at the exit |
| From Nelson to Windermere | in W-G1, out W-G3 | in W-G4, out W-G2 | one, at the exit |
| Port Line, straight through | in P-G3, out P-G1 | in P-G1, out P-G3 | none |
| Port Line lap over TS and the wye | in P-G4, out P-G2 | in P-G2, out P-G4 | none |

If another train used the district before, one more flip can come at the entry, at the first touch. The rule in section 5 makes that safe.

| Train | Is clockwise, wants counter-clockwise | Is counter-clockwise, wants clockwise |
|---|---|---|
| BEER-01, BEER-02 | U1 or U2; in Phase 3 also U3, U4 | U5 or U6; in Phase 3 also U7, U8 |
| FREIGHT-01, 20 cars | the same | the same |
| PASS-01 (Phase 3) | U3 or U4 (away from A and B); also U1, U2 | U7 or U8 (away from A and B); also U5, U6 |
| Phase 1: BEER-01, FREIGHT-01 with 6 cars | 3.6 | 3.6 |

### 3.5 Turning back without the new legs

One back-up move at the triangle. The shortest ones found (P, E):

| Train | Way | Run cars first |
|---|---|---|
| Beer train | wellness room, L1, N1 west; back over L3 into N2; forward over L2 | 3.0 m (10 ft) |
| PASS-01 | wellness room, L2, N2 east until the last car is clear of the turnout; back over L3 into N1 and WTOP; forward | 5.5 m (18 ft) |
| FREIGHT-01, 20 cars | the same | 7.6 m (25 ft) |

- Steps for the long trains, with polarity:
  1. In over W-G4 (N). Whole train inside. Out over W-G2 (W): **flip**, 6.3 m of free run.
  2. N2 eastwards, back into the wellness room over W-G3. Same setting W, no flip.
  3. Stop when the last car is 0.28 m (11 in) past the turnout. The locomotives then stand about 2.2 m (7 ft) inside, past B. So B must be clear and live, and nobody may unload.
  4. Points to L3. Back up slowly, last car first, over L3 and N1. No car runs over B or A cars first.
  5. Stop when the locomotive is clear of L3. Forward over L1: clockwise.
- It works on paper and is the fallback. It is not my choice: 16 passenger cars pushed through three turnouts and 0.56 to 0.78 m (22 to 31 in) curves is the likeliest way to a derailment (E, test T9).

### 3.6 Phase 1

Track in use: the loop, the bypass at A, L1, L3, and N1 as a dead-end tail with a buffer stop.

| Turn | Steps | Run cars first |
|---|---|---|
| Clockwise to counter-clockwise | 1. Past B, over W-G3 (W), N2, L3, into the tail. 2. Back over L1 and W-G1 into WW. W-G1 needs N, the whole train has long left W-G3: **flip**. 3. Forward over W-G2 (W), whole train inside: **flip** | beer 2.6 m (8 ft 6 in), freight 4.0 m (13 ft) |
| Counter-clockwise to clockwise | 1. Past A, over W-G1 (N), into the tail. If the train came in over W-G3 (W): **flip**. 2. Back over L3 into N2; it stops 0.7 m (2 ft 4 in) before hatch 2 (P). No gap is touched. 3. Forward over L2 and W-G2 (W): **flip** if the district still stands at N | beer 3.0 m (10 ft), freight 4.4 m (14 ft 5 in) |

- In step 2 of the first row the last car ends 1.7 m (5 ft 5 in) before hatch 1 (P). No car goes near A or B cars first.
- **Meeting in Phase 1, either way each:** the beer train stands in the siding at A, clear length 1.16 m (3 ft 10 in) (P), the freight passes on the bypass. The freight gets a route only when the beer train is in the siding, or when both can reach their places without meeting.
- Without the triangle in Phase 1 both trains still run both ways, one of them cars first. FREIGHT-01 cars first through B needs the protection in 7.4.

### 3.7 Meeting and standing, any mix of directions

| Place | Takes (clear, P) | Used by |
|---|---|---|
| Bypass at A | 1.16 m (3 ft 10 in) | beer trains, both ways |
| Siding at C | about 1.2 m (4 ft) | beer trains, both ways |
| South side of the kitchen (S1) | about 8.6 m (28 ft) | one long train, both ways |
| Two sidings each on the north and south side of the offices | 6.1 m (20 ft) or more | long trains against each other |
| Wellness room, W-G1 to the end of the bypass | 6.6 m (21 ft 7 in) | a 5.1 m train fits wholly inside while a beer train stands at A |

- Two long trains can meet in the office sidings, or one on S1 while the other passes on the Port Line lap.
- **The wellness room is a place to pass through, not to wait in.** A 4.9 or 5.1 m train cannot stand there with both hatches and B free (P). Only FREIGHT-01 with 6 cars could.
- **Phase 2, the limit found by the model (S):** S1 is the only standing place for the 20-car freight.
  - Freight with one beer train out: it turns both ways as often as wanted, 298 times in 24 hours of model time.
  - Freight with both beer trains out: no beer train gets past S1, because S1 is always kept for the freight. The freight still turns both ways, but only while the second beer train stands parked at C. The beer trains cannot change their own direction meanwhile.
  - Cure: a second long track beside S1, about 6.7 m (22 ft) with two turnouts. With it every one of the 8 mixes of directions can be reached from every other (S). Not placed on the plan, space UNVERIFIED.
  - Until then the second beer train is parked while the freight turns. This is a limit of number, the same for both directions.
  - Recorded in `backing-design`: in Phases 1 and 2 all trains run the same way round at one time, either way. Then the limit hurts only while the freight turns.
- No place depends on the direction. **R.O.N.A.L.D. chooses the place, never a direction.**

## 4. How the polarity flips

### 4.1 Choice

**One output of the command station or booster for each reversing district, in the mode that flips by itself (MAIN_AUTO).** A separate automatic reversing module is the reserve.

| | Output in MAIN_AUTO (chosen) | Separate reversing module |
|---|---|---|
| Parts | none in Phases 1 and 2; one EX-MotorShield8874 in Phase 3 | one module per district, 5 A or more, solid state |
| Data | on the same clock as its neighbour | same |
| Seen by R.O.N.A.L.D. | current and trip of the district | nothing |
| Speed | first check after the short; time UNVERIFIED | by its own electronics; type not chosen, UNVERIFIED |
| Weak point | shares a supply with the output it is shorted against | drops some voltage; a part more to fail |

**Outputs**

| Output | Phase 1 and 2 | Phase 3 |
|---|---|---|
| Board 1, A | everything outside the districts, plain MAIN | the same |
| Board 1, B | **Windermere district, MAIN_AUTO** | the same |
| Board 1, C and D (shield) | not fitted | C: **Port district, MAIN_AUTO.** D: spare |
| Board 2 | programming track; spare | the same, or booster for the Port district if the current asks for it |

- This replaces the older split "stations, loop, wellness". Nothing outside a district may hang on its output.
- If a booster is used, its signal comes from output A, never from an output that flips.
- A booster needs its flip mode set again each time its input signal returns, and read back (found earlier for the test table).

### 4.2 What DCC-EX supports (D)

- MAIN_INV and MAIN_AUTO are documented track modes. The page says an output in MAIN_AUTO will "act as a DCC Auto Reverser".
- **After every start the board makes output A the main track and output B the programming track** (recorded from the program, 5.6.6). So B is wrong until our start block has run.
- In a program: `SET_TRACK(B,MAIN_AUTO)` in the start block. Changing a mode switches that output off, so power on is a separate step. That fits KITT: outputs stay off until a person starts them.
- **Corrected:** the page does not advise gaps in both rails for reversing. Our need for them stands on its own: one common rail would join the district to its neighbour, and after a flip that rail would short.
- MAIN_INV is only named there, not explained. This design does not use it.
- The EX-CSB1 manual allows auto-reverse per output, and a stacked EX-MotorShield8874 gives four outputs in all. The program knows both boards together (`EXCSB1_WITH_EX8874`). All free pins are then used.
- Release notes of 5.4.6 (2025) call auto-reverse on this processor family beta. The 5.6.0 notes do not mention it. **State today: UNVERIFIED, test T3.**
- **Lock:** all modes and trip limits are read back before any power-on. Not as expected: power stays off. No mode change is accepted while the layout is in service. Output A is never AUTO or inverted.
- The reply to `<=>` shows the mode, **not which way round the output stands now**. So our logic must never need to know it. It does not (section 5).

### 4.3 Flip against trip

From the program on the project's main branch, read through a summarizing reader. Read it again in the exact version that is loaded:

| Event | Time (D) |
|---|---|
| Output in MAIN_AUTO sees fault or too much current | flips at the **first** check |
| Outputs are checked one after the other | one per program loop; loop time UNVERIFIED |
| Output with fault signal **and** too much current | switches off after about 5 ms |
| Output with only one of the two | after about 100 ms |

- So the flip must be done within 5 ms, else the neighbour (output A) trips first. In 5 ms a train at 154 mm/s (6 in/s) moves 0.8 mm.
- One data packet is spoiled by the flip. Decoders and huts get the next one. Locomotives keep their direction, because a decoder does not care which rail is which. Not true for a locomotive that runs on plain direct current: none may run here.
- **Shared supply:** the short lies between two outputs of one 5 A supply. If its voltage sags, the command station could restart. UNVERIFIED, T3. Cures, in this order: a large capacitor at the board, a second supply with the booster, the separate module.
- A flip by order (MAIN to MAIN_INV) while the train is inside would avoid the short. I reject it as the main method: it switches the output off, and the lift node cuts its rails for good after 250 ms without power.

**The flip does not ask why.** It answers every overload, not only a train on a gap.
- After a RELEASE at a lift a locomotive is put back on a live output and draws a short pulse. If the pulse reaches 3.0 A, the district flips. Its size is UNVERIFIED.
- With no train on a gap that does no harm. With another train rightly on a gap, the flip makes a short, no second flip comes, and all track stops.
- The same can happen at power-on with a train on a gap.
- **Cure in hardware (chosen):** soft start in the feed of each lift section: the first contact feeds through a resistor, the second bridges it about 0.1 s later (E). Both are cut by the same safety contacts. To be drawn by the lift design.
- **Cure by rule until T3b is passed:** no RELEASE while a train stands on a gap of that district. In the model this costs 3 s per RELEASE on average, 61 s at worst (S). So a beer can wait up to a minute. That is the reason for the hardware.
- **Every flip is counted.** A flip without a train on a gap is an alarm.

### 4.4 Current per district

Assumed: locomotive 0.5 A moving, 0.1 A standing; dim lights 20 mA per car. All (E). Rule of the project: moving load at most 70 % of the trip.

| District | Worst load | Trip | 70 % |
|---|---|---|---|
| Windermere, Phase 1 | freight 1.0 + beer 0.5 = 1.5 A | **3.0 A** | 2.1 A |
| Windermere, Phases 2 and 3 | freight 1.0 + two beer trains 1.0 = 2.0 A | 3.0 A | 2.1 A |
| Port | freight 1.0 + PASS-01 0.8 = 1.8 A | 3.0 A | 2.1 A |
| Outside | much the same trains, not all at once | 3.0 A | 2.1 A |
| **All together, Phase 3** | 2 locomotives + PASS-01 + 2 beer trains + boards, about **3.2 A** | supply 5 A | 3.5 A |

- PASS-01 with old-style lamps (100 mA per car) would need 2.1 A alone. It gets dim LED lights, or the Port district gets board 2 with its own supply.
- As shipped the outputs trip at 5 A (D). The 3.0 A must be in our build and be read back.
- 3.0 A needs the 2.1 mm² (14 AWG) bus already planned, and the coin test at the far end.

## 5. The rule for two trains

### 5.1 The rule

> At any moment, all gaps of a district that have a train on them must need the same setting.

- It says nothing about direction. Trains may use a district in any mix of directions.
- Any number of trains may stand or move **inside** while it flips. A flip only matters to a wheel on a gap.
- Two trains on gaps of the **same** setting are allowed. Example: one leaves by W-G4 while another enters by W-G1.

**Metal wheels and lit cars**
- Every metal wheel joins the rails on both sides of a gap for an instant. So every car, not only the locomotive, needs the right setting.
- A lit car that collects current at both ends joins them over its whole length, 297 mm (11.7 in). A locomotive does the same over 241 mm (9.5 in) (E).
- Resistor wheelsets draw a few mA from rail to rail and join nothing along the track.
- Therefore the rule counts **the full length of the train, couplers included**. This is on the safe side.

### 5.2 How the signals enforce it

For each train R.O.N.A.L.D. keeps one **booking**: the track, the turnouts, the gaps with their settings, and the standing place at the end.

1. **One step.** A train books its whole passage, up to a standing place that takes its full length. If one part is missing, it stays where it is.
2. **No sharing.** Two bookings never hold the same track or turnout. Track is given back piece by piece behind the last car.
3. **One setting.** Two bookings that both have gaps of the same district under or ahead of them must need the same setting at all of them. A train that needs both settings in one passage is alone at that district's gaps.
4. **No deadlock.** A booking is given only if afterwards every train can still reach every place, one after the other.
5. **Beer first.** A beer train with an order goes before all others, the oldest order first. The others go by waiting time. Nothing is booked that would hold up a beer.
6. **Taken back.** A booking may be taken back until the train passes its last stopping point.
7. **No long train waits in the wellness room.**
8. **No RELEASE at a lift while a train stands on a gap of that district,** until T3b is passed (4.3).
9. **Proof of leaving:** a gap is free only when the detector behind it reads clear, the next one has seen the train, and the tag of the last car was read.
10. **Unknown counts as occupied:** a dead detector, a lost tag or a restart keeps the booking until a person has confirmed all positions.

- The signal before a gap shows proceed only with a booking. Otherwise it stays at stop.
- The rule never asks which way a train runs.
- **What fell away:** "first come, first served", and holding a long train inside the room. The second would have locked two trains for good (12.1, F1).
- P-G1 and W-G1 lie 5.12 m (16 ft 10 in) apart, so a long train can touch both districts at once. That is allowed. Because the passage is booked in one step, no order between the districts is needed.

**What the model shows (S)**, `rule_model.py`, results in `rule_model_results.txt`. Four trains, 16 mixes of starting directions, 192 hours in each row, an order every 4 minutes on average, 45 s at each lift:

| Case, Phase 3 | Contrary gaps or two trains on one track | Order to delivery: middle, 90 % | Turns to clockwise, to counter-clockwise (long trains) | Longest stand of a long train |
|---|---|---|---|---|
| **TB and TS, this rule** | **none** | 11.3, 24.2 min | 647, 663 | 34 min |
| TB and TS, first come first served | none | 21.2, 36.1 min | 739, 752 | 28 min |
| TB only, this rule | none | 16.8, 36.8 min | 435, 468 | **170 min** |
| Settings ignored on purpose | **1,740 steps** | | | |

- The last row proves that the check sees the fault when it is there.
- **TS is worth its price:** without it long trains finish 812 journeys, with it 2,133.
- The delivery times are only good for comparing rows. The map page has a better dispatcher.
- **Not in the model:** braking, lost detections, a person, points 6 and 9, back-up moves, Phase 1.

**Waiting times for a 5.1 m train (P, E)**

| Setting held | At 154 mm/s (6 in/s) | At 103 mm/s (4 in/s) |
|---|---|---|
| One gap only | 33 s | 50 s |
| Windermere loop, W-G3 and W-G2 overlap | 53 s of each 93 s lap | 79 s of each 140 s lap |
| Port Line lap, P-G4 and P-G2 overlap | 62 s of each 226 s lap | 93 s of each 338 s lap |
| From S1 to clear of W-G4 | 58 s | 87 s |
| From S1 to clear of W-G1 | 97 s | 145 s |

- Before a long train leaves S1 or the office sidings, its table time is compared with the arrival of every beer at the same track.
- A car lost on a gap keeps its detector occupied (all cars get resistor wheelsets), so the booking stays. The known weak spot, a car that draws no current, stays weak here too.
- **If the program is wrong,** two contrary gaps are bridged, the output flips once, still sees a short and trips. Everything stops. No damage is expected, but this is not a wired lock. T6 proves it.

### 5.3 What happens when something goes wrong on a gap

| Event | What happens | Way back |
|---|---|---|
| Train stops on a gap, power on | nothing: both sides match, the booking holds. The two outputs stay joined through the train; whether that harms them is an open question of the test oval | drives on |
| Power lost and back, one train on a gap | output starts in its first setting. If that is wrong, it shorts and flips at once. A right setting can be flipped wrong by the switch-on pulse; then all stops (T3b, T8) | a person confirms positions; then power: outside, Windermere, Port, one after the other |
| One district off, its neighbour on, train on the gap | the live side feeds the dead one through the train. A "dead" district can then be live | program switches **all** outputs off at every trip, as today |
| Derailment or short inside a district | one flip in vain, then off after 5 to 100 ms; full stop, latched. Latched only with KITT's own build: the stock program switches on again after 40 ms | a person |
| The same, while another train is rightly on a gap | the vain flip adds a second short; off all the same | a person |
| Derailment on a gap | as above. The flip cannot cure it | a person; car off the gap first |
| Flip fails | output A trips, full stop | swap to the reserve module |
| Stop button | supplies cut, all outputs dead, as in the stop design. The flip has no part in it | RESET, speeds at zero, no train starts by itself |

## 6. What this changes

### 6.1 Detectors, tags, huts

- Each block detector (BD20) sits in the feed of its block, inside one district. It works with alternating current and does not care about a flip (UNVERIFIED, T5).
- Every gap place splits what is one turnout block on the map. The outer piece joins the next block, so most need no new detector. **The wye needs at least one more (E):** its west turnout lies in the Port district, the other two do not, and one detector may not serve two districts. The section list has to be drawn again.
- Frogs take their power from the district their turnout lies in. A frog fed from the other side shorts at each flip.
- "Track is live" taps: one for each district, on its own bus. They only see "power there", so they work in both settings. The huts also read orders from the rails: they must accept both polarities (T5).

### 6.2 Lifts A, B and D, hatches, emergency stop

- **A and B lie in the Windermere district, D in the Port district.** Their rail cuts open both rails, so a flip never reaches a train being loaded.
- The lift feed "board to loop bus" must come from the Windermere output. The tap before the cut is on the same output.
- A flip is far shorter than the 250 ms after which a lift node drops its rails for good. It must stay so: T5.
- The machines run on 24 V and do not notice a flip.
- **Hatches:** the fast rail cut K4 breaks one output only, about 0.03 s. Hatch 2 now has the Windermere output on one side and output A beyond 0.6 m (2 ft). Either a second relay pair for output A, or the slower cut of all track in under 0.2 s must be enough. At 154 mm/s the difference is about 26 mm (1 in). To be decided by the stop design. **A train standing over W-G3 or W-G4 feeds the room from output A after K4 has cut it.** So no claim is made for the fast cut at hatch 2: the hatch is judged by the slower cut, and ST3 is run with a train on the gap.
- **Emergency stop:** unchanged. It cuts the supplies ahead of all outputs, whatever their setting. One more output (shield) means one more line in test ST3.

### 6.3 Drawings and texts

| Where | Now | Change to |
|---|---|---|
| Report, page "Reversing Sections" (`report/draft/flat/wye.html`), footer | "No train as currently planned may turn." | **"On paper every train is short enough to turn at full length, whichever way it runs: the two reversing districts are 11.4 m (37 ft) and 30.2 m (99 ft) long, the longest train 5.1 m (17 ft). Running forward in both cases requires two added legs of 1.7 m (5 ft 7 in) and 1.5 m (4 ft 11 in), not yet decided. Not tested. Suitability of the curves for the passenger train is to be confirmed."** New page: `46b-turning.html` |
| The same page, table and drawings | section = third leg, 1.7 and 1.45 m; train length limit; beer trains excluded | new drawing with eight gap places and two districts; delete both rows; add the claim rule |
| Chapter 41-fit, row "Triangle and wye" | too short for every train | "Reversing districts 11.4 and 30.2 m; eight gap places; two more legs of 1.7 and 1.5 m proposed" |
| Chapter 78, question 8 | leg isolated, trains barred | the questions of section 10 |
| Chapters 15, 20, 50, 21 (test table), glossary | "not designed"; reversing section = one leg | point to this design |
| Map page (`map-turn`) | limits of 1.7 and 1.45 m; "too long" message | remove the limits; show both districts and the flip; add TB and TS when decided |
| Track power drawings, full-size system, sections 3.3 and 9 | districts stations, loop, wellness | outside, Windermere, Port |
| Signal program `cror_layout.py` | refuses any track with a wye | add districts, bookings and the rule of section 5, with tests |
| `backing-design`, third version | already equal both ways; still names TB alone for Phase 3 | add TS, U7 and U8 |

**Turnouts, counted on today's map (P)**

| | Phase 1 with triangle | Phase 2 | Phase 3 | with Creston and Nelson |
|---|---|---|---|---|
| as drawn | 5 | 8 | 16 | 20 |
| with TB, then TS | 5 | 10 | **20** | **24** |

- The older estimate already found 14 turnouts too many for the command station: about 290 flags of 256 (E). With 20 it is about 350 to 370 (E). **This must be solved with or without the new legs,** for example by keeping routes in R.O.N.A.L.D. and only the locks in the command station. UNVERIFIED.
- Each new leg also needs two huts, about two detectors, signals on three sides and tag readers (E). They are not in any parts list yet.

## 7. Beer trains either way round at the lifts

### 7.1 Principle

- **The mark is the centre of the car**, not the nose of the train. Car centre = lift centre in every case.
- After a turn the car is still a car with a can in the middle. Only the locomotive stands on the other side.
- So the machine needs nothing new. The sensors, the dead rails and the record of the train must be the same on both sides.

### 7.2 Four arrivals, two pictures

Taken from `backing-design`, which already shows that this works. Here all four are equal.

| Arrives | Locomotive stands | Beams b1 b2 b3 b4 at the mark (1 = blocked) | Stop beam |
|---|---|---|---|
| from side 1, pulled | side 2 | 0 1 1 1 | b1 clears |
| from side 2, pushed | side 2 | 0 1 1 1 | b2 blocks |
| from side 2, pulled | side 1 | 1 1 1 0 | b4 clears |
| from side 1, pushed | side 1 | 1 1 1 0 | b3 blocks |

### 7.3 What must be the same on both sides

| Part | At A, B and D (also C, Creston and Nelson if built) |
|---|---|
| Light beams | **four, from the first day:** 104.5 and 120.5 mm (4.1 and 4.7 in) from the lift centre, on both sides (E, for a car of 225 mm) |
| Arm beams | both sides, same distance |
| Reader | under the lift centre, reads the car's own tag |
| Signals | one from each side |
| Dead rails at B | 1.10 m (43 in) on **each** side, as proposed |
| Dead rails at A | **1.00 m (39 in) on each side**, not 0.83 and 1.00 m |
| Machine | car outline symmetrical. riley316 to confirm that nothing on the machine is one-sided |

- **Record of the train:** R.O.N.A.L.D. keeps "locomotive on side 1 or 2" and changes it at each turning move. It expects the picture and the order of tags from it. At the lift the beams and tags prove it. If they disagree: no loading, a person looks.
- **Both are accepted at once.** The record is a cross-check, never a reason to refuse a train that stands right.
- A beer train never has to turn to load or to deliver. It may turn while an order is open; the can stays in its cradle.
- **Fallback at A:** if only 1.65 m (65 in) fits, 0.825 m each side, all four arrivals still work. A pushed car then can stop 12 to 14 cm past the lowered arm, but 21 to 24 cm before the machine (E, from `backing-design`). The arm must be able to bend aside.
- **Does it fit?** Between the two hatch walls the track is **5.91 m (19 ft 5 in)** long (P). Needed: **5.60 m (18 ft 4 in),** or 6.54 m (21 ft 5 in) for locomotives with 3 s of stored power (E). So it fits by 0.31 m (12 in), and such locomotives stay barred.
- **The turnout after B moves 0.17 m (7 in) towards B.** Today it ends 0.11 m (4 in) before hatch 2, less than the 0.15 m the lift design asks for. Moved, it ends about 0.27 m (11 in) before it, and 0.17 m is left to the dead rail of B (P, E). The gaps W-G3 and W-G4 stay where they are, so no length in this file changes. Both tracks pass hatch 2 through one opening: their distance there grows from 45 mm to about 95 mm (3.7 in) (E). The opening must be drawn for that (B15).
- The siding as drawn (1.77 m from toe to toe) is too short **in any case**, turned trains or not. This needs the scale drawing already asked for (lift design, B15).

### 7.4 Long trains through B, either way round

- The first version cut all track by wire "when a route is set for a train with cars first". **Withdrawn:** only a program knows what leads, and a wrong record is the very fault to be covered.
- **Now: a guard that asks nothing about the train.** Taken from `backing-design`, third version (2.3):
  - One guard beam 0.90 m (35 in) from the lift centre on each side of B.
  - **Wired rule:** guard beam blocked and B not released = all track dead. Broken wire = blocked.
  - It works for every train, both ways round, cars or locomotive first, and for a car that rolls.
- The attack put the guard on the two arm beams. **That place is rejected:** the lowered arm covers its own beam, so every unloading would stop the layout. The idea is right.
- Dead rails and guard are the same on both sides. No direction waits for anything the other does not wait for.

### 7.5 What changes in `backing-design`

- Its third version has done most of this section already. Left to do: add TS, U7 and U8, and delete the sentence "Still unequal in Phase 3" once TS is agreed.

## 8. Test plan on the test table

Only after the emergency stop is finished and the power ban is lifted. T1 and T2 need no track power. A meter and hand-pushed cars are enough.

**The table can test the real principle.** The planned second sheet isolates only the diagonal (1.55 m, 5 ft), so trains to about 1.2 m. **Isolate the far loop instead:** N1, both sidings, B7 and turnout W2. Three gap places: on N1 beside W1, and on both legs of W2. The table's own check finds no short circuit left. Way from gap to gap about 3.8 m (12 ft 7 in) (P). FREIGHT-01 with 6 cars (1.84 m) then turns at full length.

- **The programming spur behind P1 lies inside that district.** Cut both rails of the spur behind P1, and never programme while the far loop is live.
- The gap on N1 falls in a piece about 12 mm (0.5 in) long between two turnouts (from the attack, not checked again). Use insulated joiners at that rail joint.

| No. | Test | Pass |
|---|---|---|
| T1 | Meter: with all links out, each rail of the district against each rail outside | open everywhere |
| T2 | Measure every train and every way from gap to gap | way less train 1.0 m (3 ft 3 in) or more |
| T3 | Bench: outputs A and B on a short piece of track, one car pushed over the gap with the wrong setting. Scope on both outputs and on the supply | flip done in under 2 ms after the short; A never trips; supply stays above 12 V; board does not restart; 200 times. **All four outputs on, shield fitted, full program, network and screen running.** Record the longest flip, not the average. Over 2 ms: use the separate module |
| **T3b** | 200 RELEASEs with each locomotive and a lit car; then power-on of a whole district. Current on a scope | peak under half the trip; no flip in the log |
| **T3c** | Start of the board 50 times, also with the start block taken out | modes and trips read back; wrong = power stays off |
| T4 | The same with each locomotive, a lit car and a full train at 50, 103 and 154 mm/s, **both ways** | no trip, no stop, no sound break, 20 crossings of each gap each way |
| T5 | Huts and lift node during 200 flips | no false occupied or clear, no missed order, K-H stays in |
| T6 | Program told a lie: two trains on contrary gaps | all outputs off, latched; nothing warm |
| T7 | Booking logic of the real program, without power, then with: four trains, two each way, beer first; 1,000 random runs in the model and 50 on the table with two trains. `rule_model.py` is a first model, not this test | never contrary gaps; no train waits for ever |
| T8 | Power off and on with a train on each gap, each setting | flips by itself or stays off with a clear reason |
| T9 | FREIGHT-01 with 6 cars turns both ways, 20 times each, also the back-up move | no derailment |
| T10 | Beer train loads and unloads (stand-in machine) in all four arrivals, before and after a turn, 50 each | within 8 mm (0.3 in); picture and tags as recorded |
| T11 | Derailment on a gap, made by hand | off, latched |
| T12 | Coin test at the far end of each district | trips |
| T13 | Guard beams at B: a car pushed by hand against closed plates, from each side, 50 times | all track dead before the arm; no false stop in 200 unloadings |

At full size: repeat T1, T2, T4, T8 and T12, then T9 with PASS-01 and 20 cars.

## 9. Alternatives, and why they lose

| Alternative | Why not |
|---|---|
| Isolate only the third leg (as before) | 1.7 and 1.45 m for trains of 1.84 to 5.1 m |
| Shorter trains, or splitting them | ruled out by the host |
| Move the cuts a little further out | any place between is still a leg plus a turnout; the first long clear stretch is the one chosen |
| Cars with plastic wheels or no lights | the locomotives still join the gap, detectors no longer see the cars, PASS-01 goes dark |
| One reversing district instead of two | short circuit remains (2.1) |
| Port Line without its own district, turning only at the triangle | the wye leg would have to go. Possible, saves one output and three gap places; loses the turning place away from A and B |
| TS alone, without TB | nothing can turn back in Phase 2 |
| TB alone, without TS | Phase 3 is then not equal: counter-clockwise trains can turn only through the wellness room and past B; long trains stand up to 170 min in the model (S) |
| TS as an S curve from the middle of the C siding (the attack's trial) | crosses the siding |
| A balloon loop of its own for turning | new track of 5 m and more, no wall for it |
| Turntable | a 5.1 m train would need 5.1 m of table |
| Locomotive at each end, never turn | real option for beer trains (always pulled, car in the middle); needs one more locomotive and decoder per train, and does not use the wye the host wants. Keep in mind |
| Flip by order before the train leaves | switches the output off for a moment (4.3) |
| Separate reversing module | good reserve; R.O.N.A.L.D. cannot see it |
| Hand turning in Phase 1 | not a design; needs a person on a ladder |

## 10. Questions for the owners

| # | Question | Recommendation |
|---|---|---|
| 1 | Wellness room and Port Line as reversing districts, eight gap places? | **Yes.** Fix the places before Phase 1 track is laid |
| 2 | Turn-back leg TB, 1.7 m and two turnouts, in Phase 2? | **Yes.** It is the only way to turn back without pushing a long train, and it gives a lap round the wellness room |
| 2a | Turn-back leg TS, 1.5 m and two turnouts, in Phase 3? | **Yes.** Without it Phase 3 is not equal both ways. Then draw the arrival leg as in 3.2 from the start |
| 2b | A second long track beside S1, about 6.7 m, in Phase 2? | **Not now.** Needed only if the 20-car freight shall turn while both beer trains are out |
| 3 | Use the triangle in Phase 1, with N1 laid early as a tail? | **Yes.** Else no train can turn before Phase 2 |
| 4 | Outputs as in 4.1, with the older split of districts given up? | **Yes**, after T3 |
| 5 | Four beams and equal dead rails on both sides, at every lift, from the start? | **Yes** |
| 6 | Guard beams at B, wired to the stop of all track (7.4)? | **Yes**, stop design to draw it |
| 7 | Soft start at each lift section (4.3)? | **Yes**, after T3b has shown the pulse |

## 11. Not proven

- All lengths: map and estimates only. Nothing is measured.
- MAIN_AUTO on this board: maturity, flip time, effect on the shared supply (T3).
- Current pulse at a RELEASE and at power-on, and whether it flips the district (T3b).
- The DCC-EX program was read on the main branch and in 5.6.6, not in the version that will be loaded.
- Outputs joined through a standing train for a longer time (open question of the test oval).
- Space, height and fixings for the corner of TB, for TS and for the wider arrival bend; the length at A and B.
- Flags and program size of the command station with 20 turnouts.
- Curves for PASS-01, 0.91 m (36 in) advised:
  - Wellness room corners: 0.39 m (15 in) as drawn, 0.56 m (22 in) as true quarter circles. U1, U2, U5 and U6 use them.
  - U3, U4, U7 and U8 and the Port Line lap: 0.56 m as drawn at the corner by the offices, 0.79 m (31 in) there as a true quarter circle; 0.78 m (31 in) on the wye leg (P). Better, still under the advice.
- The booking rule: simulated in a simple model only. The real program, late or lost detections and Phase 1 with its back-up moves are not (T7).
- Detectors and huts during a flip (T5). Guard beams (T13).
- Whether shorter back-up moves than those of 3.5 and 3.6 exist.

## 12. What became of the attack

### 12.1 Fault by fault

| # | Checked how | Result |
|---|---|---|
| F1 deadlock | own reading of the rule; lengths computed again by its program | **Accepted.** Rule replaced (5.2) |
| F2 beer not first | against the working rule of the project | **Accepted.** Beer first; the waiting times are now in 5.2 |
| F3 Phase 3 not equal | own program `final_check.py` | **Accepted,** TS added and drawn so that it fits. **Its gap setting M is rejected** (12.2) |
| F4 unwanted flips | against the recorded program facts and `oval-A-track.md` | **Accepted.** Soft start, rule 8, T3b |
| F5 lap round the room | computed again: 26.2 m with TB as moved | **Accepted.** TS gives a second one, 34.8 m |
| F6 cut at B needs a program | against `backing-design`, third version | **Idea accepted, place rejected:** guard beams at 0.90 m, not the arm beams (7.4) |
| F7 both districts at once | computed again: 5.12 m | **Accepted as a fact. The fixed order of districts is rejected as needless:** the passage is booked in one step, and the model finds no deadlock |
| F8 length at the lifts | computed again: 5.91 m | **Accepted.** Turnout after B moves 0.17 m; the gaps do not move with it |
| F9 start of output B, T3 | against the recorded program facts | **Accepted.** Lock and read-back (4.2), T3 harder, T3c new |
| F10 promise in the report | own reading | **Accepted,** new text in 6.3 |
| F11 TB does not fit exactly | computed again | **Accepted,** both ends moved. **The count is corrected:** today's map has 16 turnouts in Phase 3, not 14; with both legs 20 |
| F12 fast cut at hatch 2 | own reading | **Accepted** (6.2) |
| F13 claims about DCC-EX | TrackManager page read again on 2026-12-25 | **Accepted** (4.2) |
| F14 programming spur | own reading; the 12 mm not checked again | **Accepted** (8) |

### 12.2 Why P-G4 needs Y

- A train that runs from the Port Line over TS onto the west leg, then over the wye leg back onto the Port Line, has made one full lap. It points the same way as before.
- So the Port Line may keep one setting all the way: P-G4 and P-G2 need the **same** setting, Y.
- P-G3 joins the same end of the Port Line to S1, and that way needs M.
- `final_check.py` computes it from the drawn curves: P-G2 and P-G4 equal, P-G1 and P-G3 the other. The attack compared TS with the west leg without counting that the two run in opposite senses.
- It matters. With M in the table the program would refuse the Port Line lap to long trains, and would let two trains onto P-G4 and P-G3 at once. The second is a real short.

### 12.3 New faults found while doing this

- Phase 2 has one standing place for the long freight (3.7).
- The attack's rule 7 (no RELEASE while a gap is occupied) can hold up a beer for up to a minute. Hence the soft start (4.3).
- Moving the turnout after B changes the width of hatch 2 (7.3).

**Sources:** `final_check.py`, `rule_model.py`, `turning_figure.py`, `attack.md`, `attack_check.py`, `turning_check.py`, `polarity.py`, the map page, `backing-design`, lift, arms and stop designs, `answers/test-table.md`; dcc-ex.com: TrackManager page, EX-CSB1 operating manual, news of 5.4.6 and 5.6.0; DCC-EX CommandStation-EX program files MotorDriver, MotorDrivers and TrackManager.
