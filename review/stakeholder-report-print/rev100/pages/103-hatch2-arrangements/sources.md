# Sources, page 103 Hatch 2: Track Arrangements Through the Wall

Fact sheet: rev100/facts/G-hatches-layout.md (G-nnn); corrections file checked (no change to these rows).
Drawing geometry (track lines, curves, lounge track distance): study/hatch-review/hatch-2-smaller/sweep2.py and check_sweep.py through study/how-examples/hatch-2-options/geo.py (same code that drew the 23-page report page 18), read only.

| Fact on the page | Source |
|---|---|
| Status: arrangements 1 to 6 PROPOSED, none chosen | G-114 to G-123 status column; G-146; decisions.md D-819 |
| HW-2 DESIGNED, frozen until track plan chosen | G-124; G-008 |
| Nothing measured on site | G-006; G-013; section 2.7.4 intro "nothing measured" |
| 1: turnout 0.17 m nearer B than on the map; ends 200 before the panel, 150 required; needs 370 (411 if 50 further in); rough 450; panel and drive 520 needed east, room 438 to 457, does not fit; lounge track 0.52 m | G-114; G-126; G-111 |
| HW-2: 350 rough; tracks 95 apart at the panel; legs straight from 270 inside the room face; frame about 715 along wall; fit not checked | G-103; G-105; G-106; G-124; PR 290 b3e1cd34 docs/wall-hatches/make_openings.py HATCH2 block (comment "legs drawn straight from where they meet, 270 mm inside the room face", tracks_room [-47.5, 47.5], rough_w 350) |
| HW-2 coordinator check: needs 370; 350 is 14 short to 4 clear (at the far face) | G-145; G-278 |
| 3: reverse curve, both tracks parallel 61 apart before the wall; one train at a time; 6-car beer train (1.34 m) stands on the turnout; 250 rough; panel and drive 465 east (does not fit); lounge track 0.90 m (moves out 0.38 m from 0.52 m) | G-118 |
| 6: turnout where the map draws it, radius about 790; ends 31 before the panel, 150 required; 300 rough; panel and drive 450 east, uncertain within reading error; lounge track 0.52 m (moves 0) | G-123 |
| 5a: one straight track at 10 degrees, 118 x tan 10 = 21 mm wider; 200, no spare; turnout and lounge track not placed; panel and drive 395 glass (415 east), both fit | G-121 |
| 5b: as 5a at 20 degrees; 225; panel and drive 445 east / 395 glass, glass side only; not placed on the map | G-122 |
| 2a: toe 100 outside wall centre; one straight track in wall; needs 179, finished 134; 200 nominal; panel and drive 405, room to glass 457 to 476, fits; lounge track 1.07 m | G-115; G-109; G-134 |
| 2b: as 2a, curve 700; same opening; lounge track 0.91 m (0.16 m nearer than 2a, calc 1.07 - 0.91) | G-116; G-115 |
| 2c: curve 559, smallest radius proposed for the layout; lounge track 0.80 m (0.27 m nearer than 2a, calc) | G-117 |
| 4a: curve begins 0.09 m inside, turnout outside, 12 degrees; needs 193, nominal 200; panel and drive 405/405; not simulated; lounge track moves out 0.55 m (0.52 + 0.55 = 1.07 m) | G-119 |
| 4b: curve begins 0.27 m inside, 24 degrees; kitchen track lands 0.18 m further west, returns with an S-bend; needs 220, nominal 225; panel and drive 395 east, fits; lounge track 0.87 m | G-120 |
| Rough opening rule: half can 33 + sway 4 + track position 5 + finger gap 25 each side; + 12 lining + 10 framing each side; next nominal | G-109 (common basis, [H2S] L15 to L17) |
| Panel and drive rule: half finished + 75 overlap + panel (finished + 40) + 20 jamb + 60 drive | G-112 |
| Room beside the opening read from plans plus or minus 50 mm: 438 to 457 east wall, 457 to 476 glass | G-111 |
| All values estimates | section 2.7.4 intro ("All values E") |
| Opening box positions west/east of the kitchen track (drawing only): 1, 2a/b/c, 3, 4b, 5a, 6 as on the 23-page report page 18 (how-examples/hatch-2-options/p2.py list O); 4a and 5b from numbers_h2.rule() on the study geometry (rough edges -88 to 104 and -113 to 113), widened to the nominal size | drawing only, no figure printed |
