# Review of pull request 267, wall hatches (checked)

2026-12-25. Nothing was posted, changed or approved on GitHub.

**Pull request 267 cannot be approved as it is.** After one short text update it can be, as research for the later motor, not as the design to build. I read revision 7 at ae45ca0. Its checks pass. Ron's last review was of revision 6. The four small pushes after revision 7 had no separate checker (Joe says so), and the final review by Fable (D-659) is still needed.

## Is it right, safe and complete?
- **Right:** mostly. What is unproven is marked. One slip, in section 3 item 3, condition 4: the push needed to open a shut panel leaves out friction, so the real push is higher.
- **Safe:** the principle is sound. No power means open, a hand is released, and no computer sits in the stop. The note says itself that its train hold does not yet cover trains with cars leading.
- **Complete:** no. It proposes limits (20 N, 50 and 100 mm/s) but has no drawing, opening size, spring or magnet value, or chosen part. It does not say how the panel passes the rails, or what carries the track through the wall.
- **Out of date:** phase, hatch 2, reversing section, headroom, fire.

## Decided, or only proposed?
- **Decided:** hatches are in Phase 1 (D-733, which also says the openings are not agreed yet). Walls are not fire-rated (D-792). Trains may run with people in the room, and a shut hatch stops them (D-751). Deliveries run unattended after acceptance (D-750). A person starts every run (D-752) and resets after every stop (D-750).
- **Still proposals:** shut by hand first, open without power, the stop design, the wider hatch 2.

## Faults in our own design, found by this comparison
1. **The hatch would not stay shut.** Part 3 drops the magnet when the track goes dark. The newer stop design makes all track dark whenever a hatch is not open. The magnet must stay on with the track dark.
2. **30 mm (1 1/4 in) of panel overlap is too little.** The fast cut takes about 0.03 s, and a panel pulled at 1 m/s covers 30 mm in that time. At hatch 2 the slower cut counts, up to 0.2 s. The train then rolls on for about 1 s (estimate, no stored power). Overlap alone cannot cover a fast hand. It needs a damper on closing, and a catch that lets go only on "may close".
3. **Nothing limits the closing force of a person.** Whoever pulls the panel cannot see a hand on the other side of the wall, and the hand version has no light curtain or contact edge. The pull rod needs a link that slips, so that the edge never pushes with more than 20 N (4.5 lbf).

## Which document leads
- **`docs/wall-hatches.md` (Joe's):** opening, panel, frame, forces, drawings, hatch tests. It becomes the only hatch design.
- **Our lift-and-hatch and stop designs:** wiring, relay and pin names, stops, resets.

## What Joe does next, after the track supports (due Saturday 2026-12-26, 18:00 Vancouver)
All of it is paper work for one person: no power, no purchase, no cutting, no site visit of its own.

| # | Task | Done when |
|---|---|---|
| 1 | **Short update of 267:** a status box at the top, and friction added to condition 4. The body stays, because task 6 rewrites it | New head pushed, description matches, no new circuit |
| 2 | **Opening sizes, most urgent:** the walls are not built yet (his supports draft). Start values (estimates): hatch 1 125 mm (5 in) wide; hatch 2 250 mm (10 in) at the panel, perhaps 300 to 350 mm (12 to 14 in) through the wall; both 100 mm (4 in) clear above the rail | One dimensioned drawing per hatch, both wall faces: car outline, overhang of the longest car, both tracks, three cable sleeves, studs, backing, side room for the open panel |
| 3 | **Hatch lines for the site list he already has** (supports draft, section 8): studs, what runs in the wall at each opening, clear height above the rail, where the track crosses | Lines added, same visit |
| 4 | **Forces.** Start values (estimates): spring 10 N (2.2 lbf), magnet 22 N (5 lbf), slip link 25 N (5.6 lbf), closing at most 50 mm/s (2 in/s), overlap 75 mm (3 in) | Every condition met with a margin; the parts named by rating only, no sellers or prices |
| 5 | **Hand version drawn,** agreed with riley316, whose area the mechanics are | Open, shut and section views; how the panel passes the rails; what carries the track through the wall; riley316 has reviewed the openings (D-536) |
| 6 | **One document:** `docs/wall-hatches.md` rewritten in a new pull request, hand version first, motor as a short later part | No second hatch design left; wiring by reference |
| 7 | **Bench test plan** for one hand-pulled hatch, from his H1, H7, H8, H11, H12, H15 and our B20 | Steps, tools and pass figures written; the test waits for the owners' yes |

## Comparison

| Topic | Joe's note (267, section) | Our design | What should hold, and why |
|---|---|---|---|
| Phase | Phase 2, D-712 (top) | Phase 1 | **Phase 1.** D-733 replaced that order |
| Fire | W1 "not rated"; "if either wall proves to be rated" the design must change (2.9) | Same doubt, south wall less sure | **Neither is fire-rated** (D-792). Close the point in both |
| Panel | Slides sideways, spring opens it (3 item 1) | Same | **Same.** Gravity cannot close it, and little height is needed |
| How it closes | Motor from the start (3 item 2) | Pulled by hand, magnet holds; motor later | **Hand first**, if the owners agree. It departs from L6 (D-522), but needs no light curtains, contact edge or close timer |
| Closing force | Slip clutch, 20 N (4.5 lbf) at most (3 item 3) | "The person's own hand"; no limit | **Joe's limit, for the hand too:** a slipping link in the pull rod. The person pulling cannot see the other side |
| Later motor | Full design, one Rev H per hatch (2.6) | Short outline based on Joe's | **Keep Joe's as research.** A person resets after every opening, so a motor alone would not make the hatch automatic |
| Force values | All conditions and proposed limits, no part values (3 item 3) | One limit: push to open 20 N | **Take over Joe's list** and fill in numbers. Add friction to condition 4 |
| Hard stop, brush seal, pocket guard | Yes (3 items 3 and 6) | Missing | **Take over.** The opening panel can pinch where it slides into the frame |
| Speed | Opening 100 mm/s (4 in/s), closing 50 mm/s (2 in/s) at most, proposed | Damper named, no figure | **Take over both** |
| Dead rails before the panel arrives | Rails off, fixed wait, then the panel moves (3 item 4) | 30 mm (1 1/4 in) overlap, no wait | **Ours is too thin.** Damper, catch, about 75 mm (3 in) overlap. At hatch 2 count 0.2 s, not 0.03 s |
| Beams and a shut hatch | Curtains "do not act on the magnet" (3 item 4) | Part 3: a broken beam or dark track releases it | **Joe's way.** Otherwise the panel does not stay shut, or opens beside a person |
| Proof of open and shut | OPEN-A, OPEN-B, CLOSED (2.5) | Same | **Same.** Joe's fault rules are fuller: take them over |
| Reset | Own circuit KR, KM, TE, reworked in revisions 5, 6 and 7 (2.7) | Bought safety relay | **Bought relay**, simpler to prove. The type is not chosen. Joe's circuit is the fallback |
| Which rails go dead | A section on each side of each hatch, own relays (3 item 8) | One pair (K4a, K4b) for both hatches, then all track | **Ours in Phase 1.** Sections of the needed length do not fit in the room. Cut the rails for later sections anyway |
| Pushed trains, approach beams | Not designed; asked of Ron, still open (top) | No separate beam relay; the dead track stops them too | **Ours in Phase 1**, if the owners accept it in place of the beam cut in D-702 (3) |
| Hatch 2 | One track assumed, "not confirmed" (section 1) | Two tracks, about 95 mm (3 3/4 in) apart at the panel, was 45 mm (1 3/4 in); turnout moves 0.17 m (7 in) towards B | **Wide opening.** The tracks spread further inside the wall: about 120 to 200 mm (4 3/4 to 8 in) at the far face (my estimate from the map). Joe's supports draft has 60 to 165 mm before the move |
| Polarity gaps | Old reversing section with one auto-reverser (section 1) | Gaps outside hatch 2, lounge and kitchen side | **Ours.** A train over a gap can feed the room until all track is off, under 0.2 s (estimate) |
| Space between hatches | Not covered | 5.91 m (19 ft 5 in) from the plan, 5.60 m (18 ft 4 in) needed | **Check on site.** Only 0.31 m (12 in) to spare |
| Headroom at hatch 1 | 216 or 316 mm (section 1) | Same | **191 or 291 mm (7 1/2 or 11 1/2 in).** Joe's supports draft puts the beam 25 mm (1 in) lower |
| Height of a loaded car | Can on its side, outline to be measured (section 1) | About 80 mm (3 1/8 in) | **80 mm, estimate** (D-671: can on its side). Joe's supports draft still counts an upright can, 137 mm (5 3/8 in), which would not pass a 100 mm opening |
| Stops | ES3, ES4, ES5 wired into the hatches; cut the hatch sections (2.7) | Hatch stop opens that hatch and cuts all track; the room button is a master stop | **Ours**, once approved. Neither passes through a computer |
| Controller | Rev H (2.6) | Hut controller; Rev H only with a motor | **Ours in Phase 1.** No motor to drive |
| Cables | Channel in the fixed frame (2.6) | Three sleeves: track, low voltage, data; no 120 V | **Ours, in Joe's frame.** Nothing through the moving panel |
| Rails past the panel, track through the wall | Not covered | Not covered | **Missing in both.** The supports draft stops the shelf 20 mm (3/4 in) before the frame. Joe draws the rest |
| Tests | 26: H1 to H17, S1 to S9 (4) | A few hatch tests | **Joe's lead**, cut down to the hand version |
| Walls | "Nothing is cut under this task" (2.9) | Assumes openings | Joe's supports draft says the walls are **not built yet**. Framed openings are easier than cutting later |

## What this check corrected in the first review
- Added: the closing force of a person is not limited (fault 3).
- Added: hatch 2 must be judged by the slower cut, up to 0.2 s (turning design, section 6.2).
- Added: 250 mm at hatch 2 fits at the panel only; the tracks spread further inside the wall.
- Added: the supports draft counts an upright can; D-671 has the can on its side.
- Removed: asking Joe whether the walls are built. He answered that in the supports draft.
- Merged: the wall survey, into the site list of the supports draft. The update of 267 is shorter, because the rewrite follows.
- Changed: the mechanics are riley316's area in both designs, so Joe agrees the drawing with him.
- Changed: "force values missing" was too strong; Joe proposes limits. The reset stage dates from revision 5, not from seven revisions.

## Basis of the start values (estimates)
- Push to open: 22 N magnet less 10 N spring plus friction. It stays at 20 N with up to 8 N of friction.
- Edge force: 25 N link less 10 N spring = 15 N, below 20 N, friction ignored.
- Overlap: 0.2 s cut plus about 1 s run-on at 50 mm/s = 60 mm, so 75 mm. Not enough for a locomotive with stored power; those stay barred until measured.
- Hatch 2, far face: curve of the map behind the turnout, moved 0.17 m, wall 117 mm thick: about 120 to 200 mm between the tracks.

## Open points
- **Host:** may the first hatches be pulled shut by hand, with the motor later? This departs from L6 (D-522, two motorized hatches).
- **Host:** should a hatch open when power is lost? Both designs say yes. The price: a power cut or a master stop ends privacy in the room.
- **Host:** approval of the two wall openings. Joe says the walls are not built yet, so they could be framed. D-542 kept backing for the hatch openings out of the fit-out scope and would have to change.
- **Host:** is dead track while a hatch is not proven open enough in Phase 1, in place of the beam cut in D-702 (3)?
- **Host:** who draws the mechanics, Joe or riley316? The message has Joe draw and riley316 agree and review.
- **Host:** the outline of the trains and of a car with a can is still to be measured (D-644).
- **Host:** D-684 says matthew-wahl-FLOW has Joe's site measurements; Joe's supports draft says none exist. Which is right?
- **Ron:** correct our design: magnet stays on with the track dark, a broken beam does not open a shut hatch, more overlap with damper and catch, slipping link, hatch 2 judged at 0.2 s, walls not fire-rated (question 5, test B23).
- **Ron:** after Joe's update, review 267 and have the final review by Fable (D-659) at that head.
- **Not checked:** no datasheet was opened, nothing was measured, and the KR, KM and TE stage was not traced again.
