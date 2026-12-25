# Changes that arrivals from either side, pulled and pushed, bring to the lift, arms and stop designs

2026-12-25. For the coordinator to merge. Paper only; everything is proposed. Source: `backing-design/backing-design.md`, **third version** ("BD"), which knows no normal direction. LH = `lift-design/lift-and-hatch-design.md`. AD = `arms-design/barrier-arms-design.md`. AC = `arms-design/changes-to-lift-design.md`. ES = `stop-design/emergency-stop-design.md`. (E) = estimate. TD = `turning/turning-design.md`. None of these files was changed.

**State used:** LH and AD as of 2026-12-25 02:15. AC is not merged into LH yet: merge AC first, then this file. Where both touch a row, the text here already contains AC's change and says so.

**Not decided yet** (BD section 10): 2 (four beams), 3 (which car), 4 (length at A), 5 (node cuts at an overrun), 8 (shared receiver lines), 9 (FREIGHT-01 turns), 10 (raise by time), 11 (guard beams at B). Rows marked † hold only if the answer is yes. Beam places are given for the 225 mm car; for a 200 mm car use 92 and 108 mm.

## Part 1. Lift design

### 1.1 Pins, LH 3.1

Replace two rows, change one and add one. AC's sums: A stays 64 of 65, **B becomes 64 of 65** †.

| Pin | Dir | Use | Broken wire or reset means |
|---|---|---|---|
| D10; D25, D26 | out | 38 kHz to the enable input of a decoder (74HC238, UNVERIFIED); D25, D26 = beam number. 10 k pull-downs on all three † | no light: every beam reads blocked |
| D34 | in | receivers b1 and b4, 22 k to 5 V † | blocked |
| D35 | in | receivers b2 and b3, 22 k to 5 V † | blocked |
| **D27; D36, B only** | out; in | D27 = third decoder input, 10 k pull-down; D36 = receiver of the can beam, "car empty" | not empty |
| **D16, B only** † | in | "a guard beam is blocked": rest contacts of K-GB1 and K-GB2 side by side, 10 k pull-up | not blocked; found at the next train, which must be seen |
| D31, D4, B only † | in | rest contacts of K-GR1 and K-GR2 in series with those of K-R1 and K-R2 | not at rest |

- **A:** D27 and D36 belong to the arms (timer; bypass hut line). The decoder's third input is strapped to 0 V.
- Add below the table: "One beam is lit at a time, 2 ms each, then a dark slot. The receiver line that is not addressed must read blocked, else FAULT. b1 and b3 shine one way, b2 and b4 the other."

### 1.2 Parts, LH section 2

| Part | Was | Now |
|---|---|---|
| Light beams, 38 kHz, hut type | A 2, B 3, hatches 4: 9 | A 4, B 5, hatches 4: **13** (AC's 4 arm beams come on top) † |
| Decoder 74HC238, UNVERIFIED | none | 2 |
| Transistor for a sender, hut type | | 4 more |
| Post on a slide, 85 to 125 mm (3.3 to 4.9 in) from the centre | none | 8 |
| **Guard beam**, 24 V light barrier, output on while it sees light, 50 mA or more, answer within 10 ms (the wall lift's kind); not chosen | none | 2, at B † |
| **K-GB1, K-GB2**: G7SA-3A1B 24 V, 15 mA, with socket P7SA-10 | none | 2 † |
| **K-GR1, K-GR2**: G7SA-3A1B 12 V, 30 mA, with socket P7SA-10 | none | 2 † |
| Hold button "guard bypass" at B, 2 NO contacts | none | 1 †, not drawn |

### 1.3 K-H, LH 4.1

| Row | Add |
|---|---|
| opens within 20 ms and **stays open** | "in the mode 'stop expected' also: at an **overrun** (at the mark, the second beam of the free-end pair changes); if no mark is reached within **35 s** of the near arm beam; if the far arm beam is reached; at a wrong or missing first movement on departure. The arms then stay up" † |
| closes | "never by itself after one of these: a new RELEASE is needed" |

New paragraph after the table:

> **Mode.** The node is in "stop expected" after every start and after every departure. "Pass" is set by an order for one train and ends when the section is empty. The node reports its mode in every SPOT frame. R.O.N.A.L.D. sends no train to A or B until the reported mode matches the order; a train that only passes, from either side, only on a reported "pass". This needs one more rail address per place (free numbers beside 119 and 120, not chosen).

### 1.4 Wires, LH 4.3

| # | Change |
|---|---|
| W12, beams | the 8 wires become 5 V, 0 V, four senders, two receiver lines; plug unchanged |
| **W102**, new † | loop supply (stop design) to B, 24 V, 0.15 A: 2 x 0.33 mm² (22 AWG), 4 to 8 m, terminals |
| **W103a, W103b**, new † | channels 1 and 2 of SR-T to B and back, 24 V, 0.05 A: two leads, each 2 x 0.33 mm² (22 AWG), 4 to 8 m, terminals |
| **W104**, two, new † | guard beam; K-GB coil. 24 V, 60 mA. 4 x 0.20 mm² (24 AWG), 1 m, terminals |
| **W105**, new † | K-GB rest contacts; node D16. 5 V, 0.5 mA. 2 x 0.20 mm² (24 AWG), 1 m, terminals |
| **W101**, B only, new | node; can beam. 5 V, 20 mA. 4 x 0.20 mm² (24 AWG), 1 m, own coded plug, type open |
| W59, A | place of the beam "can on train": **30 to 50 mm (1.2 to 2.0 in) above the rail, at the lift centre.** Above the empty deck, below the locomotive roof (about 55 mm, E) |

### 1.5 Length of the dead rails, LH 4.4

| Row | Was | Now |
|---|---|---|
| A, both ways | 1.65 m (65 in) | **2.00 m (79 in): 1.00 m (39 in) on each side** of the lift centre. If it does not fit: 1.65 m, 0.825 m on each side, **only with guard beams at A** (BD 5.1) † |
| B, both ways, FREIGHT-01 never pushed | 1.97 m (78 in) | Row name becomes "**B, from either side, every train**": 2.20 m (87 in), 1.10 m on each side (as AC), **and guard beams at 0.90 m (35 in) on each side** † |

- "A at 1.65 m needs about 2.39 m clear between its two turnouts" becomes "A at 2.00 m needs about 2.74 m (9 ft)" (E).
- Add: "At B the dead rails alone stop a train whose last live pickup is at most 0.47 m (18.5 in) behind its front: beer trains both ways, FREIGHT-01 with both locomotives in front. Every other train is stopped by the guard beams. The rule is the same from both sides."
- Add: "The dead sections are level. On a slope of 1 in 100 a car that has lost its locomotive does not stop by itself (E)."
- Add: "A pushed car whose coupler has opened may touch the lowered arm at A with 1.00 m (from 2 cm past it to 0.5 cm before, worst sum, E). It does not reach the machine."
- Reason: a pushed car is ahead of the locomotive that dies. With 0.825 m it nominally stops 12 to 14 cm past the arm and in the worst case reaches the machine (0.4 % of the simulated runs, E). With 1.00 m the worst case ends 14 cm (6 in) before the machine. A car may lead from either side, so both sides get 1.00 m.

### 1.6 Loading at A, LH 5.1

| Step | Change |
|---|---|
| Before 1 | New 0, only at the start of a run or after a restart: "A train stands inside. Picture 0111 or 1110 and the car's own tag: proving move at creep past both beams of the free-end pair and back, about 8 s. Any other picture: no CS (BD section 5)" |
| 3 | Add: "node reports 'stop expected'" |
| 4 | "at Slow" becomes "at Slow to the near arm beam, then 50 mm/s, then creep at 15 mm/s (BD section 4)" |
| 5, what proves it | Replace by: "own tag read now, and the car length in its record equals the length the posts are set for; picture b1 to b4 as recorded for this train (0111 or 1110); near arm beam cleared after the first deck beam blocked; first tag as recorded; both arm beams clear; after a pushed arrival the stop beam is proven by a short move. All for 0.5 s; each beam seen both ways since the last visit, or step 0 done" |
| 5, proof missing | "leg timeout, train held. A correction starts only within 31 s of the raise; with 1.00 m of dead rail on the entry side an arrival takes 32 to 35 s, so in practice a person comes" |
| 6 | Add: "The stop order is given at the beam event in every case. The tag decides CS only" |
| 8, 9 | "beams, tag" stays; it now means the whole picture |
| 10 | Add: "'can on train' beam sees **nothing** (else a locomotive or a can stands over the lift): no GO" |
| 16 | Add: "First 1 to 14 mm at creep: the right beam must change first (direction). Free-end pair unchanged and the joint pair opens: car lost, stop" |
| 17 | "both beams clear" becomes "all four beams and both arm beams clear" |

### 1.7 Unloading at B, LH 5.2

| Step | Change |
|---|---|
| 2 | Add: "node reports 'stop expected'; for a train that only passes, from either side, 'pass'. First tag read before B = as recorded; both guard beams were seen dark and light again with the train before" |
| 3 | "As loading 4 to 9" stays and takes over the new text. Add: "can beam at 65 mm (2.6 in) blocked". Two corrections are allowed; no 60 s limit |
| 10 | As loading 16. Add: "towards either side only if the next signal on that side shows proceed" |

### 1.8 Faults, LH section 6, new rows

| Fault | What happens | Found by |
|---|---|---|
| Pushed car: stop beam blocked by a fault or a hand in the last 30 mm | train stops short, picture looks right | proving move, before CS |
| Pulled car: inner beam dies after the nose passed, and the train overruns | up to 30 mm past, not seen | **weak**, two faults; next departure |
| Locomotive without its car, or a turned train, at the mark | picture looks right | tag; "can on train" or can beam; order of events |
| Car of another length | picture looks right, 10 to 15 mm off (E) | length in the tag record |
| Mode "pass" lost | rails would be cut under a passing train | train is not sent |
| Train runs at B while B is not released, from either side, whatever leads | guard beam: all track dead in 0.25 s; front ends 5 cm or more before the arm (E, simulated) | wired; RESET T |
| Guard beam: wire cut, dark, dirty | reads blocked; all track dead as soon as B is not released | D16 |
| Guard beam stuck "light", or K-GB or K-GR welded | one channel or none left | D16, D31, D4 do not change with the next train: FAULT, no RELEASE |
| Node B restarts under a passing train | all track dead; a person holds the bypass button and presses RESET T | D16 |
| Coupler opens while pushing | car rolls on at most 54 mm (2.1 in), level track (E) | joint pair open: no CS |

### 1.9 Other places in LH

| Where | Change |
|---|---|
| 1, line 1 | "the light beams" becomes "four light beams, a pair at each end of the car" † |
| 7.1 | B: D16 used; 1 more rail address per place |
| 4.1, fuse of the clear lines | B: 174 mA of 0.25 A with K-GR1 and K-GR2 (E); 0.5 A if the latch of question 18 (b) comes too † |
| 8, question 10 | A 2.00 m, 1.00 m on each side † |
| 9 | Add BD T1 to T16; T5, T9, T10, T14 and T16 from both sides before the first delivery. B16: add uncoupled cars and the slope of the section. B17: "30 mm" stays; the tag is no proof of position |
| 12 §A7 | arrival at A about 10 to 12 s longer than with one speed (23 s planned, now 33 s pulled, 35 s pushed, from the raise, from either side, E) |
| Unloader, track lift | openings for light at 10 mm (0.39 in) above the rail, 104.5 and 120.5 mm (4.1 and 4.7 in) from the centre, on both sides. At B the outer one is 1.5 mm from the end of the cover (122 mm): a notch. For the designer of the machines: does a stop error of ±11 mm do harm? |

## Part 2. Arms design

| Where in AD | Change |
|---|---|
| 1, line 10 | **Overtaken by AD, third version:** the arms cost no time any more. The slow arrival remains: 12 to 15 s against one smooth braking (E); it is not caused by the arms |
| 3, table | "Dead rail in front of the arm": A **0.55 m (22 in) on both sides** †. Row "Needed without keep-alive", B: "FREIGHT-01, locomotives in front, 0.56 m, from either side". New row: "Guard beam: B, 0.42 m (17 in) outside each arm" † |
| | **The next six rows are overtaken by AD, third version** (raise 20 s before the clear point; timer counts live rails, 47 s) |
| 4, loading, row "0 s" | "train 1 m before the signal" becomes "**8.5 s before the train reaches the signal, by its speed measured in the block before**" † |
| 4, row "23 s" | "**32 s pulled, 34 s pushed**: can car at its place, speed 0" (33 and 35 s if the raise stays at 1 m) |
| 4, rows after it | each 9 s later pulled, 11 s later pushed |
| 4, "Limit on entry" | 38 s stays. "Planned: 23 s" becomes the line above. Add: "A train slower than 78 % (pulled) or 88 % (pushed) of its speed table does not meet 38 s; with the raise at 1 m: 87 % and 94 %. R.O.N.A.L.D. measures the train in the block before and holds it at the signal, arms down, if it is slower" |
| 4, 60 s timer | "about 38 s on entry" becomes "about 47 s pulled, 49 s pushed" (E); it runs out between 52 and 58 s. HOLD must still come within 39 s |
| 4, hand-driven train | the driver stops at the signal; the program drives the last metre, else 9 s to spare no longer holds |
| 5, beam row | "across the track, **10 mm (0.39 in) above the rail**; a tab on the lowered blade covers it (blade present)". Just under the blade (16 mm) it may miss an empty flat car. The same beam also starts the slow-down and the creep |
| 6, blade | add the tab: from 16 mm down to 8 mm above the rail (E); it must not touch a rail or a coupler |
| **7, last line** | Exact replacement in 2.1 below |
| 7, new row | "Uncoupled car pushed at A: may touch the lowered arm, which bends aside" |
| 9, T5 | pushed arrivals too; pass 38 s |
| 9, T8 | beam at 10 mm; every vehicle and the coupler |
| 9, T10 | "stops before the arm" also with the car leading, coupled and uncoupled, **and from both sides**; FREIGHT-01 with its locomotives in front; every train with the guard beams (BD T16) |

### 2.1 The sentence that no train is pushed through B (AD section 7, last line)

**Take out, exactly:**

> Dead rails cannot stop cars pushed ahead of a locomotive, so nothing is pushed through B.

**Put in, exactly** †:

> Dead rails stop a locomotive, not the cars pushed ahead of it. So B has a second wired stop on each side: a guard beam 0.90 m (35 in) from the lift centre. If a train blocks it while B is not released, all track goes dead, whatever leads, however long the train is and whichever side it comes from. With it every train may pass B in both directions, at Slow, also with cars first. The long trains still run with their locomotives in front and turn before they change direction, because then the dead rails hold them as well (backing design, sections 2 and 5.2; calculated, not tested: T16).

**Until the owners have said yes to the guard beams (BD question 11), put in instead:**

> Dead rails stop a locomotive, not the cars pushed ahead of it. So a train passes B, from either side alike, only if its last current pickup that can feed a motor is at most 0.47 m (18.5 in) behind its front. That holds for beer trains with locomotive or car in front, and for FREIGHT-01 with both locomotives in front, with 6 or 20 cars. Any other train is turned before it comes to B; this is no question of direction.

**Why it changes:** the old sentence was read as a ban on one direction for FREIGHT-01, and it also forbade the pushed beer car, which the dead rails do stop.

## Part 3. Stop design

| Where in ES | Change |
|---|---|
| 3.6, step 7 | Add: "a train that stands at A or B is not loaded or unloaded before its proving move (BD section 5), if it was moved by hand or the node was off" |
| 3.7, first row | Add: "a running correction or proving move counts as a waiting order and is deleted. The mode of node A and B falls back to 'stop expected' when the node restarts" |
| 3.7, new row | "after a stop in the middle of an arrival: no correction by itself. The train leaves pulled, at creep, or a person decides" |
| 5, new row | "Node cuts the rails at an overrun: as a station stop for the track only. No button, no SR, no RESET of the machine; a new RELEASE is needed. Its cut is a program's work: **weak**, T6" |
| 7, ST10 | Add: "also in the middle of a pushed arrival and of a proving move, from either side" |
| 2, new row † | "**Guard beams at B**, no button: a train blocks one while B is not released. De-energizes: command station and booster, all track. Stays energized: machines, hatches, huts. Reset: RESET T, with the bypass button at B held while the train moves out" |
| 3.2, SR-T † | channel 1: "K-V2.1 - EST.1" becomes "K-V2.1 - **[ K-GB1.1 - K-GB2.1 or K-GR1.1 ]** - EST.1". Channel 2: "K-V2.2 - EST.2" becomes "K-V2.2 - **[ K-GB1.2 - K-GB2.2 or K-GR2.1 ]** - EST.2" |
| 3.4, new row † | "Guard beam at B: all track dead. Beam 10, K-GB 10, SR-T 20, K-T 10, boards' capacitors to 100 ms: 0.15 to 0.25 s" |
| 6, loop supply † | 0.34 A becomes about 0.5 A of 1 A (two relays 0.03 A, two beams 0.12 A, E) |
| 7, ST3 † | Add: "guard beams at B, from both sides" |

## Part 4. Points for the coordinator

1. **Tightest limit now:** the arms' timer with a pushed arrival at A, from either side. AD's third version solves it: the timer counts live rails only, 47 s; a pushed arrival needs 38 s (AD question 8). Keeping the pushed arrival out is no way out: it would forbid one direction to a beer train that has not turned.
2. **FREIGHT-01 is settled for every direction and phase** (BD section 2): locomotives in front, turned before it changes direction, guard beams at B. If the triangle does not come in Phase 1: one locomotive at each end, guard beams at A and B.
3. **TD 7.4** (a cut of all track armed by the program) is replaced by the guard beams. The attack on TD (its F6) puts them at the arm beams; that does not work, because the lowered arm covers its own beam. They sit 0.42 m (17 in) further out.
4. The report pages on the lifts and on unattended running show **two** beams and 1.65 m at A. They change if questions 2 and 4 are answered yes.
5. The arms drawings (`fig/barrier-arms`) do not show guard beams †.
6. **PASS-01:** lit cars that collect current at both ends can keep dead rails live (BD 5.2). This touches the hatches and lift D too; the stop design should take it up.
7. The numbers W101 to W105 are free in LH, ES, `hardware-check`, AD, AC and TD as of today.
