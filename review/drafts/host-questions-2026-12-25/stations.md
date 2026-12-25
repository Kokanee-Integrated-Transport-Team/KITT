# Stations: machines, sizes, names, bypass, labels

2026-12-24, for Ron XXIII. Paper only; nothing was changed, posted, bought or powered. (E) = estimate. UNVERIFIED = I could not check it. All machine sizes are model values by riley316: nothing is printed, built or measured. Map figures use the scale in the page's own code (36.1 units = 1 m).

**Place letters.** This file uses D-714: A, B, C, D as on the map, and "pool table" for the two places on the east wall. The phase 1 system draft 2 still calls the pool table "D".

## Short answers
1. Draw loading as **0.40 m along the track x 0.45 m deep** and unloading as **0.30 m x 0.35 m**, both (E), both measured from the wall.
2. Adopt ELEV-LOAD-01 and ELEV-UNLOAD-01. No tag is registered yet, so it costs only text changes. Wording is in section 2.
3. Yes, BOS can stand anywhere. What must stay at the lift is the "taken" confirmation, the stop button and the hand sensor.
4. No third siding at D now. Unload on one of the two tracks already planned there.
5. The bypass at C needs about **2.7 m** of straight (E), or about 2.1 m with tighter curves. The straight is 2.65 to 3.4 m (E): it just fits, or misses by a few cm.
6. 3D-printed plates on the shelf edge for reading from the floor; embossed tape for things read at arm's length.

**The most important new finding:** the unloader as designed is wide. The next track must be about 0.19 m away, centre to centre (E), not the usual 0.05 to 0.06 m. The draft's 1.5 m sidings by the pool table cannot open that far. See 1.4.

## 1. What stands at each station, and how big it is
### 1.1 Loading
| Machine | Size found | Source |
|---|---|---|
| Elevator, bottom frame | 190 x 110 mm, 60 mm high | Measured by me in `feature/bos-1:hardware/beer_elevator/bottom_frame/bottom_frame_v2_preview.json` (PR #189) |
| Elevator, lit panel | 182 wide x 212 high x 25 proud, on one mid section | #173, 2026-12-22 05:07 |
| Elevator, total height | **Not recorded.** At least about 2.45 m (E): rail 2.30 m (D-523) + car + can | my sum |
| Fridge can box | 285 x 246 mm, 1018 high; motor 63 mm more at the back. 1268 high with the first cooling unit | #172, 2026-12-20 |
| Small whole fridge on top of the box | **Not chosen, no size.** Replaces the first cooling unit | #173, 2026-12-22 item 8 |
| Space for the fridge between wall and elevator | about 248 mm | #173, 2026-12-23 item 1 |

The elevator's long side (190 mm) must lie along the track. The can lies along the track (D-671) and is about 122 mm long (E), so it cannot fit across the 110 mm side. This is my deduction, not a drawing.

Depth from the wall: 248 + 110 = **358 mm**. Along the track: 285 + 63 = **348 mm** if the fridge box lies that way, or 246 mm if turned, but then its 285 mm side does not fit the 248 mm gap.

### 1.2 Unloading
| Machine | Size found | Source |
|---|---|---|
| Unloader ("Glacier Station") | 213.5 mm across the track, was 285; 224 along; 122 high | #173, 2026-12-22 00:07 and 05:56 |
| Its rock cover | 241 across x 245 along x about 129 above the board | #173, 2026-12-22 and 2026-12-23 |
| Track centre from the wall | 193 mm; about 205 would be easier | #173 |
| Cover's room face from the wall | 338 mm with the earlier 228 mm cover; not restated for 241 (338 to 351, E) | #173 |
| Wall lift ("gondola") | rail 40 x 80 mm, 1500 long; cart plate 125 x 125; can taken out at about 1.05 m | #159, #173 |
| BOS-1 ordering station | 90 wide x 140 high x 44 mm off the wall | `hardware/bos1/housing/rev2/README.md` (PR #189) |

The basket's own size is not in any text I read. The lift stands between the track and the wall, so it is inside the 338 to 351 mm depth.

Heights above the rail: the cover needs about 125 to 129 mm. Under a beam there are about 316 mm, in a ceiling coffer about 750 mm (layout study section 7, from drawings, not measured). PR #153 and #160 give only board sizes (100 x 40 mm), too small to matter here.

### 1.3 The two rectangles for the map
| | Along the track | Away from the wall | On the map (units) | Range (E) |
|---|---|---|---|---|
| **Loading** | **0.40 m** | **0.45 m** | 14 x 16 | 0.35 to 0.50 by 0.36 to 0.55 |
| **Unloading** | **0.30 m** | **0.35 m** | 11 x 13 | 0.25 to 0.60 by 0.34 to 0.50 |

- The high ends allow for a floor frame and a bigger fridge. The system draft's frames (0.8 x 0.5 and 0.6 x 0.5 m) were guesses made without reading the designs.
- Show a thin dashed square of 0.8 x 0.8 m (E) in front of each: a person restocks the fridge, or takes the can.
- Do not draw the siding as part of the machine. It is separate: at least 1.67 m for loading (system draft 2.4, E); for unloading see 1.4.
- Trains on the map are drawn 1.26 times too big, so machines at true size will look a little small beside them.
- riley316's rough spacing between elevator and unloader is about 610 mm (#173, 2026-12-22). That was one straight track, before the station sidings of D-549.

### 1.4 The machines and the route do not match yet
1. **Wall side.** Both machines assume a track 193 mm from a wall. On D-549's route the main line runs next to the wall (about 0.43 m) and the sidings lie on the room side. The lift then has no wall to stand on. Its design must be mirrored onto a floor frame, or the siding must go on the wall side.
2. **Width.** From the track centre the cover reaches 145 mm towards the room (338 - 193). Add half a wide car (33 mm) and 10 mm spare: the next track must be about **0.19 m** away (E). I use 0.20 m. The same spacing also clears the elevator.
3. **What 0.20 m costs.** With large Peco turnouts each end of the siding needs about 1.18 m to move over that far, plus 0.3 m straight at the machine: **about 2.7 m in all** (E). In a 1.5 m siding the tracks get only about 0.08 m apart.
4. **So the pool table wall cannot hold both** as designed: 1.67 + 2.7 = 4.4 m against about 3.1 m available (E). This supports the system draft's advice to unload at C.
5. The 12 units on that wall (0.46 m deep, 0.76 m with a door open) also stand where the machines go (review/full-size-plan-sizes-2026-12-24.md; the host allowed the bike rack to move, D-523).

**Open:** elevator total height, fridge choice, basket size, which way each box faces, and the design PR that riley316 was asked for on 2026-12-22 and 2026-12-23. A drawing from riley316 with four numbers per machine would replace every (E) here.

## 2. The names ELEV-LOAD-01 and ELEV-UNLOAD-01
**Recommendation: adopt them now, before any label is made.** The names say what each machine does and fit the existing shape `<CLASS>-<where>-<nn>`. I found no tag in `hardware/wiring/inventory.toml` on main, and the tag checker the rules describe (`kitt_tags.py`) is on no branch, so nothing has to be converted.

What it loses: longer labels (12 and 14 characters), and "lift" in speech no longer matches the tag. D-524's words stay true: the lift is the thing that brings the beer down.

### Every place it touches
| Place | What is there | Change |
|---|---|---|
| `docs/equipment-tags.md` line 43 | example `LIFT-01-LSW-02` | `ELEV-UNLOAD-01-LSW-02` |
| line 58 | class `LIFT-` = track lift, `LIFT-01` | mark closed: no track lift on the full layout (D-524) |
| line 59 | class `ELEV-` = elevator, `ELEV-01` | two kinds: LOAD and UNLOAD |
| line 66 | `LIFT-01-MTR-01` | `ELEV-UNLOAD-01-MTR-01` |
| line 69 | `LIFT-01-LSW-01` (up), `-02` (down) | same pattern |
| line 178 | list of `area` names with `LIFT-01`, `ELEV-01` | the two new names |
| Shape table in section 1 | "named by its block, turnout or end" | add "or its job" |
| Decision D-524 | "lift" means the wall lift | stays; add the tag |
| Decision D-714 | letters E and F for the pool table | already replaced by D-715 |
| Decision D-715 | loading = ELEV-01, unloading = **BOS-01** | replaced: unloading = ELEV-UNLOAD-01 |
| Host's map page | ELEV-01, BOS-01, and **ELEV-02 at place D** (labels, buttons, legend, status line) | ELEV-LOAD-01, ELEV-UNLOAD-01, ELEV-UNLOAD-02 |
| `handoff/ron.md` lines 122 and 129 | the old names, and "to confirm: which lift?" | close that question |
| Full-size system draft 2 | "wall lift", place "D" = pool table, stops ES1 and ES2 | next draft |
| PR #127 and related branches | `docs/kitt-link-bms.md` (area lists), `tests/unit/test_link_bms.py` (`LIFT-01`) | when that work resumes |
| `inventory.toml` lift items (`lift_board`, `lift_stepper` ...) | the **track** lift, planned only | must not be renamed to ELEV-UNLOAD; they belong to the dropped lift (obsolete check) |
| Elevator firmware (PR #189) | greets as `HELLO BOS-ELEV 1.0` | change with the Rev H firmware; it wrongly ties the elevator to BOS |
| #153 question 4 | which tag the elevator's board takes | still open |

No folder, file or branch needs a new name. On main, `firmware/lift_controller` is the track lift.

### Proposed wording of one decision
> **MINOR. Names of the two beer elevators (amends D-715; adds to D-524).** The machine that takes beer up to the train is **ELEV-LOAD-01**. The machine that brings beer down to people is **ELEV-UNLOAD-01**; in speech it may still be called the lift. Further ones count up in their own row: the one at place D is ELEV-UNLOAD-02. The numbers ELEV-01 and ELEV-02 are withdrawn and not used again. The class LIFT- is closed: it meant the track lift, which the full layout does not have. The ordering station keeps BOS-01, but that tag names only the ordering station, never an unloading place. Parts take the machine's name first, for example ELEV-UNLOAD-01-MTR-01. Places A to D keep their letters.

**Ask in the same breath:** the unloader that lifts the can off the car has no tag class. Either count it as part of ELEV-UNLOAD-01, or give it its own class, for example `UNL-01`. I advise its own: it has its own motor, board and hand hazard (D-482). A new class needs the owner's yes (tag rules, section 2). The LIFT- and ELEV- classes were approved by matthew-wahl-FLOW, so tell them of the change.

## 3. Can the ordering station stand anywhere?
**Recommendation: yes. Treat BOS as a doorbell. It asks for a beer and shows the status; it never commands a machine.** That is already how its messages work, so most of the tie is only in drawings and names. D-501 already asks for more BOS stations later.

### What ties them together today
| Tie | Today | How to cut it |
|---|---|---|
| **Place** | The owner's sketch says "BOS-1 and lift?". The study and the draft put BOS on the unloading frame. D-715 used its tag as the name of the unloading place | Section 2's decision; draw BOS as its own small dot |
| **Wire** | A USB serial link, 5 m or less, behind a USB isolator (`BOS1_PROTOCOL.md`, D-503) | The station bus on Cat5e (D-501, D-702; the design is not confirmed). Then BOS goes wherever a cable goes |
| **Power** | Its own 5 V supply, not from the Pi | Already separate; it needs an outlet or a feed at its place |
| **Software: order** | BOS sends a card tap. The Pi answers accepted, queued, refused or done. No message goes from BOS to a lift | Nothing to cut |
| **Software: where to deliver** | An order has **no "deliver to" field** (`services/pi_services/beer_orders.py`) | Add it once there are two unloading places, and show on BOS where the beer will arrive |
| **Taken confirmation** | Typed `TAKEN` on the Pi's keyboard, in sight of the pickup (D-574, D-511). The draft also allows "or BOS-1" | Delete "or BOS-1". Confirm at the lift |
| **Emergency stop** | D-509 lists BOS as a station with its own stop | BOS moves nothing. Give the lift its own stop, and ask whether BOS still needs one |

### What must stay at the lift, for safety
1. **The taken confirmation.** Someone ordering 20 m away cannot see whether the can or a hand is still in the basket. It must be given by a person who sees the pickup, or by the lift's own sensors.
2. **The hand sensor and guard** (D-482, D-583), the lift's own stop button (D-509) and its hold without power (D-540).
3. **The chain unloader to lift:** the unloader lets go only when the basket is at the top and empty, by a direct wire.
4. **RONALD's checks before every step.** An order only joins the queue. Each run still needs a person present and supervised (D-518), so "order from anywhere" does not mean "runs with nobody there".

### The better way to confirm, for a decision
Put one wired **CONFIRM button** at ELEV-UNLOAD-01 and let it count only when the lift's sensors read "basket empty, hand clear". Ron advised a wired button before; the owner chose the keyboard instead (D-574), so this needs a change of D-574. It also frees the control box from having to stand near the pickup. Cost: one button, one input, a little code. Whether the lift's board has a free input is UNVERIFIED.

**Limits that stay:** no radio links (D-553), so every BOS needs a cable. Ordering by phone or web is a later project (D-501). BOS-1 has not been tested with a Pi yet (PR #189).

## 4. A third siding at place D, only for the unloading lift?
**Recommendation: no, not now. Unload on the track nearest the offices and send other trains over the second track beside it.** The two tracks already planned there are 7.8 m long; that is a bypass already.

| | Use the two planned tracks | Add a third siding |
|---|---|---|
| Extra turnouts | 0 | 2 |
| Extra turnout controllers (one each, D-387) | 0 | 2 |
| Extra train detectors and readers | 0, plus the station's own | about 3 to 5 of each (E) |
| Station's own node, dead track section, arms (D-652, D-506, D-651) | needed | needed |
| Length | none | about 2.7 m (E). It fits: about 3.4 m is free on the west side of D and 4.4 m on the arrival side (E, map) |
| Shelf depth | about 0.45 to 0.5 m (E) | about 0.55 m (E) |
| Trains passing during a delivery | one track open | two tracks open |
| Total turnouts in the full build | 14 (D-554) | 16. D-396 sized for 11 |

- **It does not help the 24-car siding (D-705).** That train goes on the north siding (about 8.0 m clear). The south siding has about 6.9 m clear, and a third track beside it makes it no longer. The two extra turnouts also cut the long south main into pieces, so a long train resting there would block the way to the lift.
- **What we lose without it:** while a beer is unloaded, no other train may use that track, and if a long train is parked on the other one, the south side is shut. RONALD must keep one of the two free during a delivery.
- **The bigger lever is time, not track.** Under D-574 the train waits until a person takes the can, which can be many minutes. If the train may leave as soon as the unloader is proven clear, the track is blocked for about a minute (E). That is a rule change, not hardware.
- D-506 wants a dedicated siding for unloading. Stopping at D on the main line (D-708) does not meet that wording. The two-track use keeps its purpose, but it needs a clear yes.

**To check when phase 3 is designed:** the track is only about 0.18 m from the office fronts (0.6 ft, layout study 6.3b), less than the 0.193 m the unloader needs. The fronts may be glass, so the lift needs a floor frame. Moving north brings the track closer to the sprinkler band. The two tracks must be 0.20 m apart at the lift. **Reopen the question** if the traffic model shows jams with a long train parked on the south side.

## 5. A bypass if unloading is at C, on the west leg
**Recommendation: yes, it needs one, and it is worth keeping C open for it. Reserve 2.7 m of straight now.** Put the unloading siding on the wall side and the through track on the room side. Then the machine fits as designed, with the wall behind it.

| Length of the siding, end to end (E) | |
|---|---|
| Only to let a beer train stand clear | 1.3 m |
| With the dead track section held inside it (system draft 2.4) | 1.67 m |
| **With the unloader as designed (tracks 0.20 m apart), gentle curves** | **2.7 m** |
| Same, with tighter curves at the ends (22 in radius, bent to 20 degrees) | 2.1 m |

Based on a beer train of about 0.42 m and turnouts 258 mm long with a 12 degree angle and 1524 mm radius. Shops list these turnout figures; I could not open the maker's page.

### Does it fit between the wye and the south turn?
| How the straight is counted | Straight left (E) |
|---|---|
| As drawn on the map (wye turnout to the end of the south turn) | 3.05 m |
| Computed: 4.8 m between the two legs, minus two 22 in curves, minus the wye turnout | 3.4 m |
| **The same two, if the south leg moves to 1.1 m from the corridor wall** (needed for the locker doors, sizes note item 3; the map has 0.70 m) | **2.65 to 3.0 m** |

So: **between 5 cm too short and 0.7 m to spare.** If it comes out short, the 2.1 m version fits in every case. The wye's turnout and the siding's north turnout then stand toe to toe and share one track section where no train may stop. Nothing else fits on that straight.

**Other limits at C**
- Height: a beam runs above it, about 316 mm over the rail; the unloader needs about 129. It fits. The study's proposed rule L17 wants stations out from under beams, so C needs an exception.
- The wall holds plumbing, has no backing (D-542), and its west face is also proposed for company signage and a screen. A floor frame is the safe assumption.
- The through track then runs about 0.39 to 0.41 m from the wall. The map draws it at 0.91 m.

**What it needs:** 2 turnouts, 2 turnout controllers (D-387), 1 station node with its own 12 V supply (D-652), 2 arms with signals (D-651), a dead track section (the owner has still to decide this for unloading, PQ-301), about 3 more detectors and 3 more readers than plain track (E), 2 machine boards and a stop button. If unloading **moves** from the pool table to C, the turnout count does not change. If C comes on top, add all of it.

**What it gives and takes.** It gives a passing place on a stretch that has none; long trains run through on the outer track. It takes a resting place: the west leg can hold a train of about 3.8 m today, but beside the siding only about 1.7 m (E). The traffic model must be run again.

**Before phase 3** there is no wye, so the siding can be built in phase 1. Keep the space for the wye's turnout free from the start.

## 6. Labels: embossed tape or 3D-printed?
**Recommendation: use both, each for its job.** Print plates for everything read from the floor. Use embossed tape for things read at arm's length. Neither suits wires: the printed-label maker of D-449 is still needed for cables.

### Can it be read from the floor?
A common sign rule is 1 inch of letter for 25 feet of distance in good conditions, which is about 1 to 300. An older rule for sign headings asks for double (1 to 150). A person standing 1 to 2 m from the shelf is about 1.2 to 2.1 m from a label at 2.3 m (eye at 1.6 m, E).

| Letter height | Read from (good light) | Safer figure |
|---|---|---|
| 4 to 5 mm (embossed tape, E) | 1.2 to 1.5 m | 0.6 to 0.75 m |
| 8 mm | 2.4 m | 1.2 m |
| **12 mm** | 3.6 m | **1.8 m** |
| 25 mm | 7.5 m | 3.75 m |

So embossed tape is too small for the shelf. Use 12 mm letters there, and 25 mm for the short name.

### Which for what
| Thing | Label | Text |
|---|---|---|
| Turnout | Printed plate on the shelf front edge | `T3` at 25 mm |
| Turnout controller | Printed plate on the shelf edge below its box, embossed tape on the box | `MEGA-NODE-` over `TC-01`, 12 mm |
| Signal | Printed plate at the foot, or on the shelf edge below | short name large; the full lamp tags stay in the registry and on tape at the plug |
| Machines (elevators, fridge, BOS) | Printed plate at eye height | the tag, 12 mm |
| Boards, supplies, sockets, inside boxes | Embossed tape | the tag |
| Wires | Printed wrap or sleeve | cable tag |

A signal needs one short name for its plate. The rules only name each lamp (such as `L-B3-B4-T2-CCW-G-01`), not the whole head. That is a small open point for the tag rules.

### Sizes for real tags (E)
| Tag | Characters | Embossed tape, 9 mm wide | Printed, 12 mm letters |
|---|---|---|---|
| `MEGA-NODE-TC-01` | 15 | about 60 to 70 mm, one line | about 155 mm; two lines: about 95 x 35 mm |
| `ELEV-UNLOAD-01` | 14 | about 55 to 65 mm | about 145 mm; two lines: about 85 x 35 mm |
| `L-B3-B4-T2-CCW-G-01` | 19 | about 75 to 90 mm | about 195 mm: too long for a signal |

### Strengths and weak points
| | Embossed tape | 3D-printed plate |
|---|---|---|
| Smallest useful letter | fixed by the tool | about 5 mm; 8 mm and up is safe. Strokes about 1.2 mm wide |
| Contrast | white on black by stressing the plastic | two colours, white on black; or raised letters painted |
| Life indoors | sellers claim it resists water, wear and sun; no test data found | years; the plastic (PLA) softens at about 55 to 60 C (general knowledge, UNVERIFIED), so not on warm supplies. Use PETG or ASA there |
| Fixing | sticks to smooth, clean surfaces; it may lift on rough prints, wood or curves (UNVERIFIED) | screws, clips or tape; can slide into a holder, so it can be changed |
| Effort | seconds | minutes of drawing plus print time; many can be printed at once |

The team already has a two-colour printer (#159, PR #189), and the BOS-1 case uses 8 mm letters with 1.2 mm strokes.

**Rules to add:** text comes from the registry only. Fit shelf plates on the bench before the shelf goes up, so nobody needs a ladder. Matt black and white only; no red, yellow or green near signals. Never cover a rating plate or an air vent, and keep plates clear of trains.

**Test first:** print `MEGA-NODE-TC-01` at 8, 12 and 25 mm, emboss it once (check that the tool has a hyphen), hold all four at 2.3 m, and choose from the floor.

## 7. Clashes with existing decisions
- **D-715** uses BOS-01 for the unloading place: replaced by section 2.
- **D-506** wants a dedicated siding at unloading; **D-708** has the train stop on the main line at D. Needs a ruling (section 4).
- **D-574** (keyboard, and the train waits for TAKEN) blocks a CONFIRM button and an early train release.
- **D-549** (sidings on the room side) does not match the machines, which are designed for a wall (1.4).
- **D-396** sized for 11 turnouts, **D-554** counts 14, a third siding makes 16.
- The system draft's stopgap of a tray at rail height, emptied from a ladder, breaks the host's "no ladder" rule. Without the wall lift there is no full-size unloading that respects it.

## 8. What only the host can give
1. A yes to the wording in section 2, and whether the unloader gets its own tag.
2. Whether BOS needs its own stop button once it stands alone (D-509).
3. CONFIRM button at the lift in place of the keyboard, yes or no.
4. May the train leave once the unloader is clear, before the can is taken?
5. Measurements: beer train length; the straight outside the kitchen wall; height under the beam there; distance from the office fronts.
6. From riley316: elevator height, fridge model and size, basket size, and which way the boxes face.

## Sources outside the records
- Letter height, 25 feet per inch: https://www.safetysign.com/determine-correct-viewing-distances (a seller's reading of ANSI Z535; the standard itself was not read). Older 1 to 150 rule, from a search summary: https://iaeimagazine.org/features/safety-signs
- Printed text sizes, from search summaries: https://www.sovol3d.com/blogs/news/3d-printing-text-and-logos-how-to-emboss-engrave-and-print-clean-details and https://ms-kb.msd.unimelb.edu.au/the-fablab/3d-printing/fdm/modelling-for-fdm
- Turnout figures (258 mm, 12 degrees, 1524 mm) and tape durability claims came from search summaries of retail listings. No links are given, because the rule is no shops. Embossed letter size: no source found.
