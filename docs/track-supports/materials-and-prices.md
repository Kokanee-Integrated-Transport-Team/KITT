# Track supports: material list and prices (2026-12-26)

For the host's two comments on PR #289 (2026-12-25 21:45 and 21:47 UTC). It goes with `docs/track-supports.md`.
[materials.py](materials.py) repeats every count and sum.

- Nothing was bought, ordered or quoted. Every price is from a public shop page read on 2026-12-26, in Canadian
  dollars, **without tax and without shipping**.
- "Not known yet" means no shop price was found or the part isn't chosen. Such a part is in no sum (D-813).
- **The sums are not the full cost.** Anchors, labour, drilling, surveys and the engineer's check are missing.
- Lengths come from the paper design, not from site measurements. The layout may still change.

## 1. Material list per phase

| | Phase 1 | Phase 2, added | Phase 3, added |
|---|---|---|---|
| Beam hangers, type H | 3 | 6 | 10 to 12, double |
| Cross rails, type R | 8 | 4 | 4 to 8 |
| Anchors in the beams | 52 | 64 | 96 to 128 |
| Shelf deck | 16.1 m in 13 pieces | 19.8 m in about 20 pieces | about 50 m in about 35 pieces |
| Steel 41 x 82, carrier rails | 33.9 m | 41.1 m | about 100 m |
| Steel 41 x 82, cross rails | 18.6 m | 9.3 m | not known yet |
| Steel 41 x 41: posts, trapezes, braces | 39.3 m | 35.5 m | not known yet |
| **Steel, all** | **91.9 m, about 350 kg** | **85.9 m, about 330 kg** | not known yet |
| Fire-retardant plywood 18 mm, 4 x 8 ft | 4 sheets | 4 sheets | not known yet |
| Fire-retardant plywood 12 mm, 4 x 8 ft | 2 sheets | 2 sheets | not known yet |

- Phase 1 has 12 deck pieces for the loop and 1 for the stub towards H3. The first version said about 30 m of
  carrier rail; that left out the stub.
- Phase 3 is a rough count, too rough to price.
- The 12 mm edge has to follow the 559 mm curve. How it is bent or built up there isn't designed.

## 2. Prices, Phases 1 and 2

Whole 10 ft (3.05 m) lengths and whole sheets, so offcuts are included.

| Part | Unit price | Phase 1 | Line | Phase 2 | Line | Source |
|---|---|---|---|---|---|---|
| Strut 41 x 82, half slotted, 10 ft (ABB H1200HS 10PG) | 313.49 (31.3485 a foot) | 20 | 6,269.80 | 18 | 5,642.82 | [Lumen][deep] |
| Strut 41 x 41, slotted, 10 ft (A20SL) | 30.00 | 14 | 420.00 | 13 | 390.00 | [Covalin][strut] |
| Post base for type H (A3033Z) | 21.99 | 10 | 219.90 | 24 | 527.76 | [Covalin][base] |
| Angle, 4 holes (A607Z) | 3.94 | 66 | 260.04 | 48 | 189.12 | [Covalin][angle] |
| 45 degree fitting, 2 holes (ABB AB227HDGC) | 13.8413 | 42 | 581.33 | 38 | 525.97 | [Gescan][fit] |
| Splice plate, 4 holes (A723Z) | 3.94 | 12 | 47.28 | 28 | 110.32 | [Covalin][splice] |
| Corner plate, 3 holes (ABB AB219HDGC) | 7.6042 | 8 | 60.83 | 6 | 45.63 | [Gescan][fit] |
| Spring nut 1/2 in (A900RG) | 0.88 | 494 | 434.72 | 534 | 469.92 | [Covalin][nut] |
| Bolts 1/2 x 1-1/2 in, grade 5, box of 50 | 18.48 | 10 | 184.80 | 11 | 203.28 | [Covalin][bolt] |
| Fire-retardant plywood 3/4 in, 4 x 8 ft | 142.00 | 4 | 568.00 | 4 | 568.00 | [Home Depot Canada][ply34] |
| Fire-retardant plywood 1/2 in, 4 x 8 ft | 86.18 | 2 | 172.36 | 2 | 172.36 | [BMR][ply12] |
| **Sum of the priced lines, not the full cost** | | | **9,219.06** | | **8,845.18** | |

**The deep rail is two thirds of that.** A back-to-back rail has the same outside size: two 41 x 41 rails joined
at the factory, 10 ft for 99.00 ([Covalin][strut], C20BBPJ).

| Sum of the priced lines, not the full cost | Phase 1 | Phase 2 |
|---|---|---|
| Deep rails, as drawn | 9,219.06 | 8,845.18 |
| Back-to-back rails instead | **4,929.26** | **4,984.36** |

- By calculation the back-to-back rail is slightly stronger, because it has no slots: 85 % used at the hatch 2 tip
  instead of 91 %, and 64 % at mid-span instead of 68 %. It is heavier: 5.7 kg/m instead of 4.5.
- The shop page gives no strength for the factory joint. The maker's rating is needed before this rail can be chosen.
- The fittings are candidates by shape. Their ratings aren't checked against the forces in the load check.

### Per support and per metre

Cut lengths and fittings, without anchors and offcuts. The prices are the ones above.

| | With deep rails | With back-to-back rails |
|---|---|---|
| H1, half hanger | 77.68 | the same |
| H4, H7, corner hangers | 194.64 each | the same |
| Other type H | 230.57 each | the same |
| R1, two frames | 445.63 | 281.67 |
| Other type R | 349.08 to 391.11 | 185.11 to 227.14 |
| Two carrier rails, per metre of shelf | 205.70 | 64.96 |
| Plywood, per metre of shelf | 46.03 in Phase 1, 37.31 in Phase 2 | the same |
| All priced lines, per metre of shelf | 573.16 in Phase 1, 445.78 in Phase 2 | 306.46 in Phase 1, 251.20 in Phase 2 |

### Shipping and stock

| Shop | What the page says |
|---|---|
| Lumen (Quebec) | Deep strut in stock. Shipping: not known yet |
| Covalin (Ontario) | Free over 375.00, but skid freight such as pipe is excluded. For 10 ft steel to Vancouver: not known yet |
| Gescan (has Vancouver area branches) | Shipping: not known yet |
| Home Depot Canada | 3/4 in sheets: 50.00 delivery to a Vancouver address, no pickup at the Cambie store |
| BMR (Quebec) | 1/2 in sheet: none in the store shown. Shipping to Vancouver: not known yet |

## 3. Not known yet

| Part or work | Why |
|---|---|
| 52 and 64 anchors | No type is chosen. It needs a published rating for cracked concrete, earthquake and overhead use, at least 4 kN pull and 2 kN sideways, in a hole of 60 mm at most. No Canadian shop price was found for one shown to meet that |
| Frame shims, dowels, labels, glue and paint | Not chosen |
| Hatch and machine joints, capped ends | Not drawn yet |
| Labour, lifting platform, drilling | No quote |
| Hazardous materials survey, beam and slab scans, sprinkler check | No quote |
| Second engineer's check | No quote |
| Track, wiring and electronics on the shelf | Outside this list |

## 4. What decides the steel size

**The hanging person decides it, not the earthquake.** For one carrier rail in the longest bay:

| Load | Moment |
|---|---|
| Person, 1000 N down at the edge | 1117 Nm |
| Own weight and trains | 102 Nm |
| Assumed earthquake, sideways | 128 Nm |

- The person also decides the cross rails and the posts of type R. The earthquake decides the diagonals, and
  slightly the posts of type H, but those are only 17 % used.
- **Is there a lighter version to stand behind? No**, not with beams 3.05 m apart and nothing on the floor.
  - A 41 x 41 carrier rail is enough for the shelf and the trains alone (18 % used).
  - With a person on the edge it is at 212 %. It allows 423 N at mid-span, not 1000 N.
  - It would need supports every 1.30 m or less. There is no beam to hang those from.
- The 1000 N is an estimate, not a code value. Dropping it would mean accepting that the shelf bends or falls when
  someone grabs it. That isn't recommended above a floor where people walk.
- What can be saved is the price, with the back-to-back rail, not the weight.
- **This is a paper answer, not an engineer's approval.** The second engineer decides (D-552).

## 5. Hatch 2 is still open (D-819)

Three things in this design depend on which track option is chosen there:

| | Turnout inside, two tracks in the opening (as drawn) | Turnout outside, one track, opening about 200 mm |
|---|---|---|
| Shelf end in the room | 290 wide | 250 wide |
| Highest steel use, deep rail | 91 % | 77 % |
| Frame R8 | posts 650 apart | ordinary frame, moved about 0.3 m south |
| H2 and H3 | as drawn | moved 0.55 m along their beams |
| Supports and anchors | 11 and 52 | the same by this count |
| Carrier rails and deck | as listed | about 2 m and 1 m more in Phase 1 |

For the supports, the turnout outside is the better option. Checked on paper: the longest clear span there stays
below the 2.65 m of the load check, and the tracks are about 76 mm apart at R8, which fits an ordinary frame.

## 6. Wall brackets

**In Phase 1: nowhere as the main support.**
- The lounge leg runs about 1.0 m from the new wellness wall, too far for a bracket.
- The other legs cross the new walls instead of running along them, or run beside the existing east wall, which
  gets no fixings.

**Two places are worth keeping open, if backing goes in:**
1. **A bracket under the shelf end at hatch 2.** It would take away the 0.80 m overhang, which is the most loaded
   point of the design. The rail size stays the same, because mid-span still needs it.
2. **Kitchen west wall, Phase 2.** The track runs about 0.25 m from it. Brackets could replace hangers H5 and H6 and
   save 16 holes in beam 6. That wall holds plumbing, and the stud thickness isn't known.

**D-542 stands against this today.** It leaves the wall backing, including the hatch openings, out of the fit-out.
The owners would have to change it before the walls are framed. The design works without any bracket.

[deep]: https://www.lumen.ca/en/products/11-conduit-raceway-strut/05-strut-accessories/04-single-sided-struts/p-U1VQSDEyMDBIUzEwUEc=-suph1200hs10pg-abb-h1200hs-10pg-superstrut-metal-channel-steel-pre-galvanized-10-ft-lx-1-58-in-w
[strut]: https://covalin.ca/collections/strut-channel
[base]: https://covalin.ca/products/single-channel-post-base-zinc
[angle]: https://covalin.ca/products/four-hole-angle-zinc
[splice]: https://covalin.ca/search?q=splice+plate+channel
[nut]: https://covalin.ca/search?q=channel+nut
[bolt]: https://covalin.ca/search?q=hex+bolt+1%2F2
[fit]: https://www.gescan.com/products/11-conduit-raceway-strut/05-strut-accessories/05-strut-fittings-accessories
[ply34]: https://www.homedepot.ca/product/flame-pro-3-4-inch-4x8-fire-retardant-plywood/1001613421
[ply12]: https://www.bmr.ca/en/bmr-standard-fir-fire-treated-1-2-x-4-x-8-033-7719.html

Size and weight of the back-to-back rail: maker's data for the same shape (Unistrut P1001), on a
[distributor's data sheet](https://elliottelectric.com/Media/P100010PG-USR).
