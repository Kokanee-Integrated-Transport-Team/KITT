# Light signals at the turnouts: lamps, wiring, printed parts

Written 2026-12-24 for the host. Paper only: nothing is bought, printed, wired or powered (D-451 stands).
Marks: **(E)** = estimate. **UNVERIFIED** = not checked. "The signal design" = PR #263, `docs/cror-signals.md` at c3d0692, still open and not approved. CROR = the Canadian rule book for railways.

## The answer in short

1. **Three signal masts per turnout.** F stands before the points, M on the main leg, S on the siding leg.
2. **Every mast is the same part:** two heads, one above the other, each with green, yellow and red (5 mm). **The top head speaks for the main, the bottom head for the siding.** That is the one rule to learn.
3. **12 lamps are switched per turnout,** the count already decided (D-396). M and S each get one extra red that is simply always lit. The planned Mega and two TBD62083APG chips are enough.
4. **Resistors sit on a small board in the foot of the mast,** above the plug. The LEDs share their **plus** side (common anode). The existing drawing notes say the opposite, and must change.
5. **The mast is a plug-in.** All soldering is done at a bench; on the shelf it is lifted out and pushed in.
6. **The OpenSCAD files are a good start but have the wrong layout:** all three signals are on one post. They must become three separate posts.

## Question 1. The signals and what they mean

### 1.1 Where they stand

```
            F ->|                                   |<- M     main
  single end ===|======<  points  >=================|=========
                                   \                |<- S     siding
                                    \===============|=========
   -> or <- = the way a train is going when it reads that signal
```

| Mast | Stands | Read by a train that |
|---|---|---|
| **F** (facing) | before the points, on the single end | comes to the points and can go two ways |
| **M** | on the main leg, before the two tracks get too close | leaves the main leg toward the points |
| **S** | on the siding leg, before the two tracks get too close | leaves the siding toward the points |

One post cannot do this job: F must stop a train before the points, M and S must stop it on the other side. These three places are the ones in the signal design (2.3).

**Two directions.** A signal counts only for a train that sees its front. On single track between two turnouts, only one direction may be cleared; the signals for the other direction stay red (signal design 3.2, need 8). So track that is driven both ways (D-701) needs signals facing both ways, and M, S and F together give exactly that.

**Which side of the track.** CROR 401 prefers the right side, seen by the driver, and allows the left if the signal is not then to the right of another signalled track (signal design 1.1). Advice: put M and S on the **outer** sides of the pair, not between the two tracks. Between them there is no room: a mast needs about 32 mm to each track centre on straight track (NMRA RP-7.3, HO modern, 1 1/4 in) plus its own 20 mm (E), so about 84 mm between track centres, against about 61 mm at the beer zones (D-643, itself not measured).

### 1.2 The lamps

| Mast | Top head (main) | Bottom head (siding) | Switched lamps |
|---|---|---|---|
| F | green, yellow, red | green, yellow, red | 6 |
| M | green, yellow, red | red, always lit | 3 |
| S | red, always lit | green, yellow, red | 3 |
| **Per turnout** | | | **12** |

Order in each head from the top: green, yellow, red (as in the CAD notes). One lamp per head is lit, never two.

**Why the always-lit red.** It costs no output and it makes three things right:
- M and S then show true Canadian two-head patterns. A single red head needs an extra "A" plate, because without it the rule book reads it as "stop, then go on" (signal design 2.4).
- The earlier plan for S was a low dwarf signal. On a shelf at 2.3 m the shelf edge hides low lamps from the floor: about 33 mm is hidden for a mast 100 mm back from the edge, seen from 2 m away, and 65 mm from 1 m (E, eye at 1.65 m, no raised lip).
- All masts are the same, so **one kind of spare fits everywhere**.

### 1.3 What the lights say

| Top / bottom | In plain words | Seen on | CROR rule |
|---|---|---|---|
| **red / red** | Stop. | F, M, S | 439 Stop |
| **green / red** | Main track. Go. | F, M | 405 Clear |
| **yellow / red** | Main track. Go, but be ready to stop at the next signal. | F, M | 411 Clear to Stop |
| **yellow / yellow** | Main track. Go, but the next signal sends you over a slow (siding) route. | F | 409 Clear to Slow |
| **red / green** | Siding route. Go slowly; the next signal is also clear. | F, S | 431 Slow to Clear |
| **red / flashing yellow** | Siding route. Go slowly and be ready to stop at the next signal. | F, S | 435 Slow to Stop |
| **red / flashing red** | Beer siding, for the beer train only: creep in, or creep out. | F, S at a beer siding | 438 Take or Leave Siding |
| **all dark** | Treat as Stop. | any | 27(a) |

So: **colour on top = main. Red on top with a colour below = siding.** Red below alone does not mean stop.

The patterns come from the signal design's own table (1.3), which says it was checked against the January 28, 2025 rule book (the edition chosen in D-614). I could not open the government page today (it refused the request), so my own check of the two-head patterns is **UNVERIFIED**.

A steady yellow in the bottom head is a different Canadian signal (436 Restricting), which KITT does not use. That is why the lower yellow flashes. Proposed flash: 1 s on, 1 s off (signal design Q3, open).

### 1.4 What is simplified against a real Canadian railway

- Real signals tell **speed**, not "main" or "siding". It works here because the siding leg is always the slow one.
- Two heads, not three. Lost: "slow now and slow again at the next signal" (434). KITT shows "slow, be ready to stop" instead, which is the safer one. Medium, Limited and Diverging speeds are left out.
- M cannot show yellow / yellow or a slow route. It shows yellow / red, or red, which is again safer. This matters only where the single end of one turnout runs straight into the siding leg of another.
- The always-lit red is a dummy head. The lamps are about twice real size (E): 5 mm is 435 mm in HO.
- The lights **show** what the control system has decided; they do not hold the train (D-670). Trains and hand drivers must follow them (D-626).

### 1.5 A plain siding or passing track

Two turnouts, West (W) and East (E). Six masts: WF, WM, WS, EF, EM, ES. Train 1 goes east and waits in the siding; train 2 goes west on the main.

| Step | Lights | What happens |
|---|---|---|
| 1 | WF red / flashing yellow; ES red / red | Train 1 turns into the siding, slowly, and stops at ES |
| 2 | West points go back to the main. EF yellow / red, or green / red if WM is clear | Train 2 passes on the main |
| 3 | WM green / red or yellow / red | Train 2 leaves to the west |
| 4 | East points go to the siding. ES red / green | Train 1 goes on, slowly |

- **WF and EF are never both clear into the same track.**
- A train must fit whole between its two masts. The long north siding is planned for 7.7 m of train with about 0.15 m to spare (D-705, E), so mast and block-gap positions there must be measured, not drawn.
- **Stub siding (dead end):** one turnout, three masts. The end has a marker; F shows red / flashing yellow.
- **Beer siding:** F shows only stop or red / flashing red on the route into it (D-649, D-669). Each barrier arm also gets its own signal (D-649, D-651); the same mast fits, but its lights are not designed.

### 1.6 Turnouts laid now for a later phase

D-712 wants a permanent red for the part not yet built. Advice: F keeps its two heads; the head for the unbuilt leg shows red only. Also put one mast at the end of the stub with both heads wired to always red. It uses no outputs. When the phase is built, the wiring in the hut changes, not the mast. Today's phase 1 draft (2.7) leaves that mast off, so it needs this change.

### 1.7 The wye (phase 3, D-703, D-712)

A wye is a triangle: three turnouts, single ends pointing outward. **Same set: three masts at each corner, 9 masts, 36 switched lamps, 3 hut controllers.**

- F at each corner is read by a train entering the triangle. M and S stand inside and are read by trains leaving.
- **"Main or siding" does not really exist here.** Rule: top head = the straight leg of that turnout, bottom head = the curved leg. Lay ordinary turnouts with one straight leg, not Y-shaped ones. With a Y shape both ways are "slow" and the lights could not say which way (then a letter plate would be needed).
- A wye leg may be only 1 to 2 m (E, phase 1 draft 2.8), and the long trains are 4 to 5 m (D-704, E). A long train must not stop inside. So F clears for it only when the whole way through and past the next corner is free.
- **One leg must be a reversing section** (D-703). A signal leading into it must also wait for proof that the reversing board is ready. That is **not designed**, and today's signal software refuses a wye on purpose (signal design 5.2, Q10). So the masts can be planned, the logic cannot be called ready.

### 1.8 Cost and loss of this advice

- Per turnout 3 masts, 18 LEDs and 18 resistors, of which 12 are switched. The smaller option (one-head M, dwarf S) has 12 LEDs, but three kinds of mast, two "A" plates, and a dwarf that is hard to see.
- The bigger option (three heads everywhere, signal design Q1 (a)) needs 27 switched lamps and 4 chips per turnout. The newest pin list has 14 free pins and 15 more are needed, so **it does not fit** without another part.

## Question 2. Wiring

### 2.1 Where the resistor goes

**In the foot of the mast, on a small board just above the plug.** One resistor per LED, on the minus side.

| Place | Good | Bad |
|---|---|---|
| Behind the LED in the head | protected | no room, hard to change |
| **Foot of the mast (advice)** | bench job; travels with its LEDs, so a spare always matches; a crossed wire in the shelf cable cannot burn an LED | the foot gets a bit bigger |
| Hut | easy to change the value | a cable fault can put the full 5 V on an LED; a spare with other LEDs gets the wrong value |

The CAD notes say "under the table, not in the signal". That should change.

### 2.2 Common anode or cathode

**Common anode: all plus legs (the long ones) joined.** The chosen TBD62083APG (D-408) is a "sink" chip: it switches the minus side (Toshiba data sheet, p.1, read today). A common-cathode head as in the CAD notes would never light.

- Plus: the switched 5 V lamp rail of the hut. It is cut if the controller hangs (D-397, D-585 PQ-121), so lamps go dark.
- **This also holds if the controller changes to a Nano with a PCA9685** (D-408 is not final; the lamp chip question KQ-1 waits for the report). Then keep the TBD62083APG between the PCA9685 and the lamps. Wired directly to common-anode LEDs, a PCA9685 in its standard setting pulls its outputs low when switched off (NXP data sheet, OUTNE = 00), which would **light** every lamp. So the masts stay the same either way.
- PCA9685 boards that drive lights are tagged `PWM-L-` (D-210) and never also drive servos (D-448). The TBD chips are tagged as parts of the controller, `...-DRV-01` and `-DRV-02` (D-489). Lamp colour letters are R, Y, G (D-448).

**Known weak point (P5-122):** a lamp wire that touches 0 V lights that lamp, a green included, and nothing notices. So: plastic mast, no brass tube; insulated joints; clamp the cable. The lights do not hold trains (D-670), but a person could be misled.

### 2.3 Resistor values

The LED type is **not known**. For 5 V, computed with the chip's 3.25 ohm at most:

| Resistor | Red, 2.0 V | Yellow or yellow-green, 2.4 V | Blue-green ("true green"), 3.2 V |
|---|---|---|---|
| 330 ohm | 9.0 mA | 7.8 mA | 5.4 mA |
| **470 ohm (start here)** | 6.3 mA | 5.5 mA | 3.8 mA |
| 1 kohm | 3.0 mA | 2.6 mA | 1.8 mA |

Red and yellow voltages: Vishay TLHR540/TLHY540 sheet, typical at 20 mA, maximum 30 mA per LED. Green: typical figure from search results only, UNVERIFIED. **On the bench, choose one value per colour so that all three look equally bright.** Heat is under 0.05 W, so any small resistor will do. Older drafts used 330 and 180 ohm at 10 mA. Bright clear LEDs may need 1 kohm or more.

### 2.4 Wire and connector

| Part | Advice |
|---|---|
| Inside the mast | 30 AWG wire-wrap wire, 7 pieces: 1 plus, 6 lamps |
| Plug in the foot | 10-pin, two rows of 5, 2.54 mm pitch: the one already in the CAD, keyed so it fits one way only |
| Shelf to hut | 10-way flat ribbon with pressed-on sockets, no soldering on site. One per mast, up to about 1 m (E) |
| In the hut | the small lamp terminal board already planned (test oval parts, item 67), with three 10-pin sockets |
| Protection | the planned 0.5 A self-resetting fuse in the lamp plus (test oval definition, section 4) |

Proposed pins: 1 and 8 = plus. 2, 3, 4 = top red, yellow, green. 5, 6, 7 = bottom red, yellow, green. 9, 10 = empty. The always-lit red of M and S is made **in the hut** by tying that pin to 0 V, so the mast itself never differs. Do **not** use network (RJ45) plugs: they could be put into the control bus by mistake, and Cat5e is kept for the bus (D-412).

### 2.5 Building and swapping without soldering on a ladder

1. **Bench:** build the whole mast, test every lamp and colour on a small 5 V tester with the same 10-pin socket.
2. **Shelf, once:** screw the foot socket down (screws, not hot glue as in the CAD notes) and push the ribbon in.
3. **Later swap:** lift the old mast straight up, push a spare in. One hand, no tool. Repair the old one at the bench.
4. **Keep spares:** 2 for the test oval, 3 for the full-size layout (E).

**Said plainly: this still happens at 2.3 m, so somebody has to reach it.** The host does not climb. Either another person does the swap on a ladder in a minute, or a grab pole from the floor is tried. The new foot can have a groove for a pole gripper, but that is an idea, **not proven**; try it on the bench at full height first. Lamps run at a fifth of their limit, so failures should be rare (E). A dead lamp is not sensed by the electronics (signal design 2.2), so someone must look: the control screen can show what each mast **should** show, to compare from the floor.

**Seeing them from the floor.** Use diffused, wide-angle LEDs; the Vishay type is down to half brightness at 30 degrees off centre. Heads that face straight along the wall are poorly seen from the room, so the head should be able to turn up to about 30 degrees toward the room and tilt a little down (E). This bends the "faces the train" rule; no camera or train reads the lamps.

### 2.6 Are there enough outputs?

| Per turnout controller | Need | Have |
|---|---|---|
| Signal lamps | 12 | pins D37 to D48 are already reserved for them (test oval definition, 6.3) |
| White block lights 2 to 5 (D-320) | 4 | the last 4 of the 16 lamp outputs |
| **Total** | **16** | **2 chips x 8 = 16. Enough, none spare** |
| Current, normal | about 10 lamps lit x 6 mA = 0.06 A (E) | 0.24 A planned |
| Current, all lit by a fault | 18 lamps x 9 mA = 0.16 A (E) | 0.24 A planned |

Street lamps in the hut (D-396, D-555) or a barrier-arm signal would need a third chip; there are free pins for it. The arms belong to the beer siding's own controller anyway (D-652).

## Question 3. The OpenSCAD files

### 3.1 Where

`hardware/3d/turnout-signal/` on **main** (`turnout_signal.scad`, `concepts.scad`, `README.md`, `build.sh`, ready STL files for 3 mm and 5 mm, pictures). It came in with PR #213 (D-459). The old copy in the scratch folder N is identical, and so is the `.scad` on every branch that has it: **there is only one version.** No open PR changes it. Its README calls it a "design draft" that waited for the owner on look and LED size.

### 3.2 What it already does

- One post with three heads of three lamps: one facing the points, two side by side facing the legs. 9 LEDs, 10 wires.
- Has a 5 mm setting (`led_size=5`). Its numbers in mm (5.0 body, 5.8 rim, 1.0 rim thickness, 8.6 long) match a real 5 mm LED (Vishay: 5.0, 5.8, 1.0, 8.7 mm), so **5 mm works with one setting**, if the host's LEDs are the common shape.
- Hooded lenses, hollow mast, a "relay box" foot with a keyed 10-pin plug, a socket plate for the board, no print supports.
- `concepts.scad`, look "B", already draws two heads stacked; look "C" already draws separate signals. Pictures only.

### 3.3 What must change

| # | Now | Change to |
|---|---|---|
| 1 | All three signals on one post | One post = one signal, facing one way. Print three per turnout |
| 2 | `shell_p` (1 head), `shell_l` (2 side by side) | One new shell: two heads stacked, 6 LEDs, 5 mm gap, and a plain back cover |
| 3 | `led_size = 3` as default | 5 as default; measure one LED, print one test shell |
| 4 | 3 mm wiring space behind the LEDs | about 4.5 mm (E), for 6 LEDs and 7 wires |
| 5 | Common cathode, chip feeds the plus side (README) | Common anode, chip switches the minus side (2.2 above) |
| 6 | Resistors under the table (README) | Resistor board in the foot; foot grows from 18 x 10.5 x 19 mm to about 26 x 20 x 28 mm (E) |
| 7 | Cable soldered to the socket under the board | Pocket for a pressed-on ribbon socket (measure the real part) |
| 8 | Hot glue | Two screw holes in the plate; a groove for a grab pole on the foot |
| 9 | Brass tube as an option | Remove it, or make it insulated (2.2) |
| 10 | Head fixed in line with the foot | Two new settings, turn (0 to 30 degrees) and tilt, for viewing from the floor |
| 11 | Pin list for 9 lamps, P / M / S on one plug | Pin list of 2.4, the same for F, M and S |
| 12 | Printed names P, M, S | F, M, S, as in the signal design; tags by D-448 |

Size with 5 mm LEDs, from the file's own formulas: head 8.2 mm wide and about 52 mm tall; mast about 110 mm above the shelf (E). The lowest hatch headroom noted is 216 mm (phase 1 draft, O10), so it fits.

**Distance to the track** (nearest edge of the mast to track centre, NMRA RP-7.3, HO): 32 mm on straight track, and on 22 in curves 45 mm inside and 50 mm outside. This is the largest of the "modern" and "classic" columns in the table's next smaller radius. Check with the longest real car before fixing anything; a turnout's curved leg counts as a curve.

OpenSCAD is not installed on this computer, so nothing was re-drawn or re-rendered; sizes are calculated, not printed.

## Still open

**For the host**
1. The LEDs: one of each colour in hand, clear or diffused, and any data on the pack. Then the resistor values can be fixed.
2. Is "two heads on every mast, top = main, bottom = siding" the look you want?
3. Is a flashing yellow for the siding all right?
4. Who may go up a ladder for a swap, or should the grab pole be tried?
5. Shelf depth and height of its front edge, so that mast height can be set.

**For the design**
- The 5 mm choice is not in `decisions.md` yet; the test oval parts list (item 44) still says 3 mm.
- The signal design (PR #263) needs one change for the always-lit red: D-320 says all lamps are dark at power-up, and that red would light as soon as the lamp rail is on. That is a "stop" colour, but it is a departure and needs a yes.
- F often leads into another power district. D-581 wants none to do so, and the signal design (5.2) shows that is not possible with more than one district. The oval draft solves it with a second power check per controller; not approved.
- Phase 1 counts: the draft's node table adds up to 22 signals, its text says 24. The two masts for unbuilt legs (1.6) would make up the difference; to be confirmed.
- Lamp chip choice (KQ-1) and controller board (D-408) wait for the report. The wye logic is not designed.

## Sources

- Records: D-001, D-210, D-320, D-396, D-397, D-408, D-412, D-448, D-451, D-459, D-489, D-555, D-581, D-585, D-614, D-626, D-643, D-649, D-651, D-652, D-669, D-670, D-701, D-703, D-704, D-705, D-712; system-review.md P5-122, K-9, KQ-1; out-2026-12-24/test-oval-system.md; review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md.
- Toshiba TBD62083A sheet (2026-05-13): https://toshiba.semicon-storage.com/info/docget.jsp?did=29893
- NXP PCA9685 sheet: https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf
- Vishay TLHR540/TLHY540 (5 mm red, yellow): https://www.vishay.com/docs/83012/tlhr540x_tlhy540x.pdf
- NMRA RP-7.3: https://nmra.com/sites/default/files/standards/sandrp/General/RP/rp-7.3_curved_track_obstacle_clearances_july_2017.pdf
- CROR, not opened today (403): https://tc.canada.ca/en/rail-transportation/rules/2024-2025/canadian-rail-operating-rules
