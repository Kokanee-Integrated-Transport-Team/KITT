# Check of signals.md and track-electrics.md

Written 2026-12-24 by the checker. Read only: nothing was changed, posted, built or powered (D-451 stands).
Marks: **(E)** = estimate. **UNVERIFIED** = I could not check it.
"FS" = `review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md` (a draft). "OVAL" = `test-oval-system.md` (a draft).

## Result first

Both papers are sound in their main lines. No answer is wrong as a whole. **All seven need a change before they go to the host.** The five that matter most:

1. **Signals, safety:** the proposed plug pins put a 0 V wire right beside the wire of the main GREEN lamp. One bridged pair of wires would light a false "go". Change the pin order (section A2).
2. **Programming siding:** it cannot do the first reads that the paper uses to justify it. Loco 645 may not be driven before CV122 is read (D-373, D-491), and the siding must be driven into. The first reads need a loco placed by hand (section B1).
3. **Programming siding:** it is a dead end, so every loco must go in or come out in reverse. Reverse is not allowed yet for any loco (D-301, D-693, D-702) (section B1).
4. **24 V line:** a 5 A fuse is too big for the low-energy class that the paper itself relies on. At 24 V the limit is about 4.17 A (section B3).
5. **Both papers miss the newest decisions, D-718 to D-720.** They were recorded at 18:35, one or two minutes before the papers were saved.

## What D-718 to D-720 change

| Decision | What it says | What it changes |
|---|---|---|
| D-719 | 5 mm LEDs are confirmed for the signals, with a yellow light | signals.md: "the 5 mm choice is not in decisions.md" is out of date. OVAL item 44 still says 3 mm: that part is right |
| D-719 | New tags ELEV-LOAD-nn and ELEV-UNLOAD-nn | none of the answers depends on it |
| D-720 | "No ladder ever, so a drive-on programming track or programming on the main" is a **wish to design, not decided** | track-electrics.md: "never climb a ladder is not in the register" is out of date. The clash with D-522 L11 (stepladder) is real and still open |
| D-720 | 24 V along the track **by a Red Seal electrician** (also a wish) | track-electrics.md section 3: "ask the electrician whether to do the 24 V too" is already answered by the host |

---

## A. signals.md

### A1. Question 1, what the signals mean: HOLDS WITH A CHANGE

**Checked and right**
- All two-head patterns used match the table in PR #263 at c3d0692 (still open, same head today): 405 G/R, 411 Y/R, 409 Y/Y, 431 R/G, 435 R/flashing Y, 438 R/flashing R, 439 R/R in line. I checked them against the PR, not against the government rule book.
- 12 switched lamps per turnout is the D-396 count (4 heads of 3 lamps).
- Placing M and S on the outer sides agrees with rule 401 as PR #263 puts it.
- The space sum (32 + 20 + 32 = 84 mm) is right, and so are the NMRA figures. I read the RP-7.3 table again: 1 1/4 in straight; 1 3/4 in (45 mm) inside and 1 31/32 in (50 mm) outside for a 22 in curve.
- The 22 heads in the FS table are right. The FS text says 24.
- The signal software does refuse a wye (`cror_layout.py`, `reversing`).

**What must change**
1. **The software already on main has three heads, not two.** `services/pi_services/cror_aspects.py` (from #264, merged) says `HEADS = 3` and gives Stop as R/R/R. The paper does not say so. Two-head masts need their own small table in the code. Dropping the middle head is not enough: 409 (Y/Y/R) would become Y/R, which is 411. That is the safe side, but it is not what the paper promises. This is SAFETY code, so it needs its own PR and approval.
2. **"Three masts per turnout" is not true everywhere.** Where two turnouts stand toe to toe, FS 2.7 leaves out four F signals, because no train ever stops between them. Say "up to three".
3. **The wye has a second length problem.** The paper says a long train must not stop inside. The bigger point is in FS 2.8 and O6: the reversing leg must be **longer than the longest train with metal wheels, about 5.2 m (E)**, and a wye leg is only 1 to 2 m (E). Otherwise one train joins both ends and the reversing board cannot settle. No signal cures this. Either long trains are barred from that leg, or the gaps go further out. Not designed.
4. **The two hatches also have signals** (two each in FS 2.7). They have no turnout, so the "top = main, bottom = siding" rule has no meaning there. The paper does not cover them.

### A2. Question 2, wiring: HOLDS WITH A CHANGE (one safety hole)

**Checked and right**
- The Toshiba sheet (2026-05-13) says "sink type", 8 channels, at most 3.25 ohm. So common anode is right, and the README's common cathode is wrong for this chip.
- The Vishay sheet: red 2 V and yellow 2.4 V typical at 20 mA, 30 mA maximum, half brightness at 30 degrees. All as quoted.
- I redid the resistor table. All nine numbers are right.
- Pins: D37 to D48 for signals; D49, A0, A1, A2 for block lights; 16 lamps on 2 chips, none spare; 14 spare pins against 15 needed for three heads everywhere (OVAL 6.3).
- The "18 lamps lit by a fault" sum is right: 12 switched + 2 always red + 4 block lights.

**The safety hole**
- Known weak point P5-122: a lamp wire that touches 0 V lights that lamp, and nothing notices.
- The paper makes the always-lit red by **tying a pin to 0 V in the hut**. That puts a 0 V wire inside the ribbon, all the time.
- On mast M the tied pin is 5 (bottom red). **Pin 4, the next wire in the ribbon, is the top green.** One crushed spot or solder bridge between 4 and 5 gives green over red: "Main track. Go."
- The lights do not hold trains (D-670), but people driving by hand must follow them (D-626).

**Fix (my proposal, to be tested on the bench):** put a plus wire on both sides of each green.

| Pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Use | bottom red | plus | top red | plus | top yellow | bottom yellow | plus | top green | plus | bottom green |

- A tied red now lies beside plus. A bridge there blows the lamp fuse and the signal goes dark, which means Stop.
- A green bridged to plus stays dark.
- All ten pins are used. The mast stays the same for F, M and S.
- Other way out: make the always-lit red inside the mast. Then the masts are no longer all the same.

**Smaller points**
- The LED kit is not quite "unknown". Main names the kit of the first owner in several files (for example `hardware/3d/turnout-signal/README.md`) and says its size and values are not known. Whether the host's 5 mm LEDs are that kit is **not known**. Ask.
- A train in front hides the bottom head. A 55 mm high car standing between the viewer and the mast hides everything up to about 70 mm, seen from 2 m away, and 84 mm from 1 m (E). The bottom head is at about 58 to 81 mm. For a mast on the wall side, make the mast about 30 mm taller (E) or turn it toward the room.

### A3. Question 3, the OpenSCAD files: HOLDS WITH A CHANGE

**Checked and right** (read on origin/main): three heads on one post, `led_size = 3` as default, a working 5 mm setting (5.0 / 5.8 / 1.0 / 8.6), 3.0 mm wiring space at 5 mm, a 2 x 5 keyed plug, common cathode, resistors under the table, hot glue, brass tube as an option. From the file's formulas I get a two-head shell of 51.9 mm and a head width of 8.2 mm. Both match the paper. No open PR has a title that touches these files.

**What must change**
- Use the pin order of A2 in the new pin list (row 11 of the paper's table).
- The mast height of about 110 mm puts the bottom head where a train hides it (A2). Make the mast height a setting and fix it after the shelf is measured.
- The LED size is now decided (D-719). What is still open is the exact LED.
- Nothing was drawn or printed, by the author or by me.

---

## B. track-electrics.md

### B1. Question 1, programming track: HOLDS WITH A CHANGE

**Checked and right** (DCC-EX v5.6.6-Prod source, read today)
- `DCCWaveformRMT.cpp`: the RailCom switch for this chip returns "false" with a to-do note. So the CSB1 cannot read settings on the main.
- `DCCACK.cpp`: a read or write un-joins the tracks and joins them again without asking.
- `TrackManager.cpp`: the 250 mA limit is lifted while JOIN is on and during each read or write.
- So "do not use JOIN" is good advice. KITT's documents block it (N8 in `docs/permission-modes.md`).
- The length sum is right: 0.26 + 0.11 + 0.90 + 0.10 = 1.37 m (E).

**What must change**
1. **The main reason given does not work.** The paper says the siding is needed because CV122 of 645 and CV29 of every loco must be read back. Those reads must come **before** the loco is driven:
   - 645 is refused until its CV122 read is recorded (D-373, D-491, D-494).
   - OVAL step 22c makes the CV29 read a gate before any loco goes on the layout.
   - So each new loco needs **one first session on a bench track at table height**, then a careful placing on the layout by whoever does the work at 2.3 m.
   - The drive-on siding is only for **later** changes.
2. **It is a dead end, so it needs reverse running.** D-702 lets every train run forward only at first, and reverse one loco at a time after a recorded test. D-301 holds 3176 and 688 to forward only. FS 7.6 says reverse is not approved for 6313 and that 645 is forward only. **So on day one no loco may use the siding.** A siding open at both ends would avoid this, but costs a second turnout and more length.
3. **The straight is shorter than stated.** The paper says about 8 m. FS 2.3 gives 8.1 m for the south-east corner **and** the south leg together. A 22 in corner is about 0.9 m, so the straight is about 7.2 m (E). It still fits.
4. **Costs that were left out:** up to three signal masts for the new turnout, and new track sections with detectors and readers for both directions (D-701). The new turnout also cuts the south leg into two sections. That leg is the only place in phase 1 where the 5 m passenger train can rest (FS 2.9), so the traffic model must be run again.
5. **DecoderPro is outside the JOIN block.** The block covers KITT's throttle and permission modes. DecoderPro (D-004) is a separate program with its own link to the command station. Whether it can send JOIN is UNVERIFIED. Check before the siding is used.
6. **D-582 is a weak source** for "programming on output B". It is about moving the oval's boards to phase 1. D-440 and `docs/full-size-layout.md` are the right ones.

**Better order of work:** bench track at table height first, needed in any case. Programming on the main for small trims. Leave space for the siding now; build it once reverse running is approved.

### B2. Question 2, 120 V on the rails: HOLDS WITH A CHANGE

**Checked and right**
- #261 and #278 are merged. #267 is open at ae45ca0. The first two check drawings only.
- Only unplugged feeders save the board when 120 V sits across both rails. This matches OVAL 9.3 and the older protection study (4b, 4c).
- Four outlets are drawn at 2,400 mm, on one circuit (layout study 2.5). The rail is at about 2.30 m (D-523).
- Isolation does not protect people. The paper says this clearly, and that is the most important line in it.

**What must change**
1. **FS 3.1 already has a labelled tool outlet** behind the layout's own GFCI, "the only place a mains tool is plugged in" (D-327). The paper does not mention it, and its "no corded tool at all" rule clashes with it. Suggested wording: no corded tool near the track; if one is ever unavoidable, feeders out first (D-436) **and** the tool on that outlet only.
2. **"Unplug the feeders" is more than two plugs.** On the oval it is five: two on each board and the booster's RailSync plug (OVAL 6.2). The same count must be made for the full size. The proposed hand switch must open all of these wires, or it gives false comfort.
3. A switch can be left on by mistake; a plug in the hand cannot. The switch is an extra layer. **It must not replace the unplug rule** (D-208, D-436).

### B3. Question 3, a 24 V line: HOLDS WITH A CHANGE

**Checked and right:** I redid every cell of the voltage table. All agree within rounding. The limits of 5 % and 8 % are D-578. Six machines at 3 A is 432 W. One supply per machine matches D-333, D-540 and FS 3.1.

**What must change**
1. **Fuse size.** The paper starts at "4 A or 5 A" and also wants the low-energy class (Class 2). The code commentary it cites limits a circuit of 20 to 30 V to 100 VA. At 24 V that is **about 4.17 A, so 5 A is too big** unless the supply itself is a marked Class 2 type. Start at 4 A, and check that it does not blow when a motor starts. I read the commentary, not the code itself.
2. **Class 2 comes from the supply, not only from the fuse.** Add to the supply's requirements: "marked Class 2, Canadian mark, floating output". The electrician confirms.
3. The host already wants the 24 V done by the Red Seal electrician (D-720). Take out the open question.
4. The 95 m in the table: I searched the review files and did not find it either. For real planning use the 12, 20 and 30 m rows.

### B4. Question 4, reader lead: HOLDS WITH A CHANGE

**Checked and right:** the sum. I get a delay of 0.055 bit per metre and about 0.17 bit left, so the limit is about 3.2 m (E). The paper says 3 m.

**What must change**
1. **1 m is not proven either.** The paper asks for a bench test only above 1 m. J-15 says the Mega's 2.1 % speed error is already more than the chip maker's advised 1.5 % (UNVERIFIED there), and asks for a bench check at 115,200 **at any length**. Write: "1 m, after the bench test; up to 2 m only if the real cable passes too."
2. **A slower speed does help in part.** J-15 names 38,400 as the fallback. At that speed one metre costs only 0.018 bit, and the Mega's speed error is 0.16 %. The catch is right: the reader starts at 115,200 after each power-up, so the first command must still get through at the fast speed. So slower speed makes a working lead safer; it does not make a too-long lead work.
3. The advice to use a reader node on CAN for far places agrees with J-16 and P5-130. It is still advice: PQ-112 waits for the report (D-547).

---

## Missed by both papers

- **Who does the hands-on work at 2.3 m** is still the biggest open point: first placing of a loco, derailments, mast swaps, wheel cleaning. The papers each mention it for their own part. It needs one answer from the host.
- **Bench programming place.** D-582 moves the oval's boards to phase 1. After that the test table has no command station of its own. The bench track for first reads then needs a board, or must be fed from the enclosure at table height.
- **Signals for the programming siding's turnout** and for the hatches are in no count.

## Not checked

- The rule book itself, the Canadian Electrical Code itself, the NXP PCA9685 sheet, the isolator sheets, UL 943, the TI and NXP cable notes and the NMRA programming standards.
- Any OpenSCAD drawing: not re-rendered.
- Any real length, LED, decoder or board: nothing has been measured (D-720 says no measurements exist).

## Sources read today

- Records at coordination e85ee1a1: decisions D-004 to D-720 as quoted; `system-review.md` J-14 to J-16, K-9, P5-118, P5-122, P5-130, L-15; the layout study; FS; OVAL.
- origin/main 52f7dcc9: `hardware/3d/turnout-signal/`, `services/pi_services/cror_aspects.py`, `cror_layout.py`, `docs/`.
- DCC-EX: https://github.com/DCC-EX/CommandStation-EX/tree/v5.6.6-Prod
- Toshiba: https://toshiba.semicon-storage.com/info/docget.jsp?did=29893
- Vishay: https://www.vishay.com/docs/83012/tlhr540x_tlhy540x.pdf
- NMRA RP-7.3: https://nmra.com/sites/default/files/standards/sandrp/General/RP/rp-7.3_curved_track_obstacle_clearances_july_2017.pdf
- Class 2 commentary: https://electricalindustry.ca/latest-articles/guide-to-the-canadian-electrical-code-part-section-16-class-1-class-2-circuits/
