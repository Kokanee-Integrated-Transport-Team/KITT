# BDT-1 bottom catcher, simplified

**CONCEPT ONLY, DRAFT. Nothing here is to be printed, ordered or installed yet.** Made 2026-12-24. Sizes in mm. Heights are above the gondola seat with the cart on its bottom stop unless stated. EST marks an estimate; UNVERIFIED marks a value nobody has measured.

Question asked: why are the peg bolts so low, and is there a simpler design?

Pictures: `why_pegs_are_low.png`, `catcher_options.png`, `catcher_recommended.png`, `gondola_for_catcher_draft.png`.

## 1. Why the pegs are low

1. The pegs are fixed to the catcher and the cart comes down over them, so every part of them has to be below the cart until it arrives.
2. The can lies on the floor. At the peg line (6 on the wall side of the can centre) its underside is 0.5 above the seat, so the pegs touch nothing until the cart is about 12 to 15 from its stop. That is why they act only at the very end of the travel.
3. The lip sets the peg height. To tip the can over the 2.5 step of the present gondola the peg top has to end 10.2 above the seat, plus 2 spare: 12.2. On the closed container sheet the lip is 3.8, the can tips at 13.2 and the pegs are set at 15.2. A taller peg does nothing more, and under a roof it jams the can.
4. The bar has to stay under the 20 deep belly at the hard stop, 6 lower, so its top is at least 32 below the seat. The sprung version adds a 39 spring and a 20 guide: bar 54 below.
5. Each bolt is therefore about 62 long (rigid) or 95 long (sprung, EST), and only the top 12 to 15 does any work. The drawing is right; the length follows from pushing the can out from below with a fixed part.

## 2. What is complicated or fragile in the peg concept

- Two holes of 14 through the floor and two through the belly, on a floor that also has the finger slot.
- Two pegs must be the same height and must both meet the straight part of the can. A can off centre along its length meets one peg at the neck.
- The ledge has to be re-cut to fall to the room (it rises 0.7 now), which changes the part that holds the can in at the top.
- Under a closed roof the pegs must be sprung: 14 loose pieces, 2 sliding parts, 2 preloads to set (4 N each, EST).
- Full tray: the second can cannot leave, the pegs lift it, and it meets the roof 0.5 before the bottom stop. Rigid pegs stall the cart at about 108 N, 6.4 N.m, 120 percent of the seller's 5.338 N.m figure.
- Firmware has to slow the last 20 and refuse a descent with the tray beam blocked, as a second line of defence.

## 3. Options checked

All keep the fixed tray and the clamp on the C-beam side slots (4 x M5 x 10 and 4 T-nuts, no wall holes). Geometry is from `gondola_cart_mount/gondola_long.py`, `basket_gondola_print/gondola_print.py` and `container_cart_concept/ccc_model.py`; the numbers for C are computed in `cs_model.py` and saved in `catcher_numbers.json`.

| | C Fixed tongue through the finger slot | E Rigid pegs on one bar | D Front fork | F Sprung pegs (present) | B Gate on the cart, fixed finger | A Floor sloped to the room, fence |
|---|---|---|---|---|---|---|
| Rank | 1, recommended | 2 | 3 | 4 | 5 | 6, does not work |
| Parts beyond the clamp | 1 print, no hardware | 1 print, 2 long M5 screws, 2 dome nuts, 4 nuts | 1 print | As E plus 2 springs, 2 washers, 2 stop nuts | Gate, hinge pin, tail lever, weight or catch, finger | Fence about 1350 long, 4 or more brackets (EST) |
| Moving parts | 0 | 0 | 0 | 2 | 1 on the cart, plus the catch | 0 (1 with a flap) |
| Adjust on site | Catcher height only | Two peg heights and catcher height | Catcher height | Two heights, two preloads, catcher height | Finger height, gate closing force | Fence gap over the whole height |
| Full tray | Second can waits on the tongue. No force on the cart | Second can is lifted and leans on the first. Open gondola only | As C | Springs hold the force to 20 N (EST) | Gate opens, can cannot leave, gate closes on it going up | Can leans half out, caught under the fence going up |
| Hand in the tray | Tray is outside the cart path. Tongue is under the cart | As C. 108 N on two domes if something is under the can | Worse: tongue 46 into the cart path at tray height | 20 N at most | A gate swings at hand height | Can rolls out when the fence ends |
| Top hand-off | Not changed (re-checked, section 6) | Ledge re-cut: retest needed | Front edge loses its middle 44: not checked | As E | Needs a second finger at the top | Fails: the can enters from the fence side |
| Gondola print | Slot 7 longer, belly opened below it | 4 holes of 14, new ledge | 44 wide cut through skirt, stripe and belly | As E | New floor, new front, hinge | New floor, no step |
| Firmware | Go up only when the cart-empty beam is clear | No descent of the last 15 with the tray beam blocked | As C | Slow last 20, no descent with the tray beam blocked | Gate-shut check, but no sensor is allowed on the cart | Nothing it can do at the top |

Notes on the two that fail the owner's rules. B is a moving part with a pin and a lever on the cart, the kind already ruled out. A hinged flap in place of the fence in A is the tipping or moving floor family, also ruled out. They are shown so the comparison is complete.

## 4. The pick: C, fixed tongue through the finger slot

The gondola floor already has a finger slot under the can, 44 wide, from 38 to 73.5 in front of the hanger face. C puts one fixed printed wedge, 36 wide, up through that slot. Its top falls 3 degrees to the room (EST). The cart lowers the can onto it and keeps going down; the can rolls off into the tray under its own weight.

Why C:

1. It has no hardware, no moving part and one setting.
2. It does not push. The cart cannot be stalled by a can, a second can or a hand in the tray. The full-tray case needs no spring and no current rule.
3. The step, ledge and front edge that hold the can on the ride and at the top are not touched.
4. The gondola change is small and cannot be seen from the room.

What C gives up: the can leaves by gravity on a 3 degree slope, not by a positive push. This is UNVERIFIED and has to be tried with a real full can on a printed ramp before anything else is printed. The tongue can be made steeper without changing the gondola.

It is the same family as the "fixed sweep" kept for comparison in `container_cart_concept/README.md` (two fins, the can drops about 8). The differences are one tongue in the slot that already exists, and a tray entry 0.5 below the tongue line, so there is no drop at the hand-over.

Main numbers (all from `catcher_numbers.json`):

- Tongue 36 x 36.5, from 34 to 70.5 in front of the hanger face. 4 clear each side in the slot, 3 at each end. Least gap to the draft gondola on the solids, at the bottom stop, switch trip and hard stop: 3.0.
- Tongue line 3 above the cart front edge with the cart on its stop. This is the one set-out value; it works from 1 to 8.
- The tongue takes the can 8.8 before the bottom stop. The can is free of the cart 3.0 before the stop. The cart needs 0.19 s for that travel; the can needs about 0.40 s to roll to the front edge (EST), so nothing pushes it.
- Gap from tongue to tray 9.5; the can sags 0.34 across it. Speed at the tray stop about 0.29 to 0.32 m/s (EST).
- Cross plate under the cart: 14 below the belly at the bottom stop, 8 at the hard stop.
- Tray moved 8 further out than the peg concept so that a waiting can clears the roof edge: tray front 222.6 from the wall (was about 213), can centre 181.1 from the wall.
- Full tray: the second can rests on the tongue, clear of the cart floor, with the cart-empty beam blocked. Least gap from that can to the gondola on the solids: 4.5 at the bottom stop, 4.9 at the hard stop, 2.0 with the can 8 off centre along its length.
- Loads (EST): 0.33 N.m at the arm pads with a can on the tongue; 4.9 N.m with a can in the tray and a 20 N hand on the front. None of it reaches the cart.

If the roll test fails at any slope that fits, the fallback is E (rigid pegs on one bar) for an open gondola, or F for a closed one.

## 5. Draft gondola

`GONDOLA_FOR_CATCHER_DRAFT_DO_NOT_PRINT.3mf`, made by `cs_build.py`, a modified copy of `gondola_cart_mount/cm_build.py`. Nothing in `gondola_cart_mount` was edited.

- Only the tub changes. Floor slot lengthened from 38 to 31 (7 toward the wall), 44 wide. Belly skin opened under the slot, 31 to 73.5, 44 wide with pointed ends.
- 5.96 cm3 removed. Tub 79.63 cm3 (was 85.59), one watertight piece, print size 84.7 x 104.0 x 143.0, unchanged.
- End walls, roof, stripe, lock cap and hanger are the current parts.
- Without the change the gondola would overlap the tongue by 2895 mm3.
- 3MF written with `print_file_load_fix/bambu_out_fixed.py`: 3 named plates, settings taken from the current gondola file.
- NOT RUN: slicing. Bambu Studio was not started, so "prints with no supports" is not confirmed. One new flat edge 7 long bridges when the tub prints on end (EST).
- Strength of the opened belly: not checked.

## 6. Checks

Top hand-off re-run on the draft gondola (`cs_handoff_check.py`, results in `check_handoff_draft_gondola.json`): **10 passed, 1 FAILED.**

| Check | Result |
|---|---|
| Draft gondola is where the unloader expects it (gap 3.3, land 3.03 above the sill) | PASS |
| Floor, step, ledge and front edge unchanged at three places along the can | PASS |
| All removed floor is behind the seated can's contact line | PASS |
| Can path, 19 positions, no overlap with the draft gondola | PASS |
| Floor under each half of the can at every position over the slot (same as the current tub; one position loses the middle 44 and keeps both ends) | PASS |
| Off-centre entry limit same as the current gondola (10.0 straight, 8.9 turned 3 degrees) | PASS |
| Can 6 out enters without guide wings | PASS |
| Can stays in, 2D roll model, 10 cases (the 2D model has no slot in it) | PASS |
| Can rests on the pad over the set-out range, 25 of 25 | PASS |
| Cart moment while the can rolls in, against 70 percent of the seller's 5.338 N.m: nominal 1.21 to 3.25 N.m; sill 5 below the land with the stiffest cart 4.54 N.m, 85 percent (EST) | **FAIL** |
| Seated can contact line stays 5.9 in front of the lengthened slot | PASS |

The FAIL row failed in the same way in `handoff_check` before this work and is not caused by the draft gondola. The existing `handoff_check` record stands at 10 passed, 5 failed (along-track entry without wings, cart moment, shelf notch, ceiling and arm, ski towers against sensor brackets); those rows were not re-run and are not affected by the bottom catcher.

Bottom catcher on the solids (`cs_model.py`): no overlap between catcher and draft gondola at riding, set-down, bottom stop, switch trip and hard stop. PASS.

Build (`cs_build.py`, `build_result.json`): tub is one watertight piece and fits the bed, PASS. 3MF opens as a zip with 3 named plates, PASS. Sliced with no supports: NOT RUN.

Not simulated: the can rolling down the tongue in 3D, the pick-up after a full tray, a dented or wet can.

## 7. Firmware for C

1. Go up only when the cart-empty beam is clear. If it stays blocked, hold and show it on the light bar.
2. Optional: do not start a descent while the tray beam is blocked.
3. No slow zone and no current rule are needed for the catcher.

## 8. Open questions for the owner

1. The tray front is 222.6 from the wall, 8 more than the peg concept. Acceptable?
2. Roll test: does a full can start and keep rolling on a 3 degree printed ramp? What slope does it need?
3. Can diameter 66.2 and length 123 are model values. Measure the cans that will be used.
4. Real cart side play and the real bottom stop position on the bought C-beam.
5. May the draft file be sliced in Bambu Studio to confirm no supports?
6. Arm pad against the bottom limit switch (open from the peg concept, unchanged).
7. Keep the peg holes out of the gondola altogether, or keep pegs as a fallback?
8. The cart moment FAIL row: which seller figure applies to the cart that was bought?

## 9. Files

| File | What |
|---|---|
| `why_pegs_are_low.png` | Annotated section, the answer to section 1 |
| `catcher_options.png` | Six options side by side, ranked |
| `catcher_recommended.png` | Option C in detail |
| `gondola_for_catcher_draft.png` | Current and draft tub |
| `GONDOLA_FOR_CATCHER_DRAFT_DO_NOT_PRINT.3mf` | Draft print file, not sliced |
| `stl/tub_cart_DRAFT_for_catcher.stl` | Draft tub |
| `cs_model.py`, `catcher_numbers.json` | Geometry and numbers |
| `cs_handoff_check.py`, `check_handoff_draft_gondola.json` | Top hand-off re-check |
| `cs_build.py`, `build_result.json` | 3MF build and its checks |
| `cs_draw_lib.py`, `cs_draw_why.py`, `cs_draw_options.py`, `cs_draw_recommended.py` | Pictures |

Buy list addendum: `buy_list_2026-12-26/BUY_LIST_v4_ADDENDUM_catcher.md`.
