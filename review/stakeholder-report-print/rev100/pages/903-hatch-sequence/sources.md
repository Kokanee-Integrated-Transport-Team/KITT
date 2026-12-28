# Sources, page 903 Wall Hatch: Open, Close and Power Loss

Fact sheet rev100/facts/G-hatches-layout.md (G-nnn).

| Fact | Source |
|---|---|
| Closing sequence DESIGNED in the hatch design; opening, reset, switching on PROPOSED in the coordinator's designs | section 5.1 heading (PR 290 section 6); sections 5.2, 5.3 ([LH], [ES]) |
| Times are assumptions; nothing measured | G-006; G-235 (E) ; G-032 (A) |
| Close request drops K4a, K4b (W2) | G-234; G-223 |
| Rails dead 0.03 s after a hatch stop or the panel leaving OPEN (SR 20 ms + K4 10 ms, estimate); all track under 0.2 s; time from a close request not known (W2 circuit not designed): coordinator | emergency-stop-design.md 3.4 Times; G-200; G-201; G-235 ("slower cut takes up to 0.2 s at hatch 2"); PR #290 docs/wall-hatches.md L320 to L324, L353 (Fable check, 27 December: "after the K4 drop" was wrong) |
| Fixed wait t_w 1.5 s from track proven dead (rest contacts K4a, K4b, SR-T) | G-235; G-224 |
| Panel 50 mm/s or less; 75 mm overlap travelled before the edge reaches the opening (1.5 s); track dead to edge entering at least 3 s | G-236 |
| Hatch 1 about 220 mm, 4.4 s; hatch 2 about 345 mm, 6.9 s | G-237 |
| Close timer 6.6 s / 10.4 s; latches if CLOSED not reached | G-237; G-040 |
| Timeline points 1.7 s, 3.2 s, 6.1 s, 8.6 s, 8.3 s, 12.1 s: calculated on the page from 0.2 + 1.5 + travel or timer times; timer start point not stated in the source (stated in the foot) | calc from G-235 to G-237 |
| Step 0: trains held, none in an opening, each at least D = 0.15 m from a panel (0.41 m with 3 s keep-alive); beams clear, tested light off; R.O.N.A.L.D., node beams | G-232 |
| Step 1: "may close" on address 117 or 118, lamp on, magnet fed (node D8, D6); close request drops K4a, K4b, SR-T | G-233; G-234 |
| Step 2: train rolls on about 1 s with no stored power (E) | G-235 |
| Step 4: CLOSED made on the hard stop; driver off; magnet holds | G-238; G-024 |
| Opening 1: magnet released by OPEN button, hatch stop ES3 or ES4, a master stop (K-S), loss of power (see last row); push of 20 N or less | G-240 |
| Opening 2: spring at 100 mm/s or less (damper), hatch 1 at least about 2.2 s, hatch 2 about 3.5 s (revision 9); belt-driven (lift designer) | G-241 |
| Opening 3: person looks, throttles to 0, RESET 1 or 2; SR starts only with both OPEN switches closed and K4a, K4b at rest; track stays off | G-242 |
| Opening 4: RESET T refused while a hatch is not proven open; command station starts STOPPED, outputs off; clear stop, speed 0 to every loco, power on; B needs a new RELEASE | G-243 |
| Obstruction: curtain trip, contact edge trip or close timer: feed cut and latched; spring reopens to OPEN | G-244 |
| Switching on: electronics on, nodes report dead (source wording replaced, banned word); stops released, throttles 0, RESET M: machines 24 V, stand still; RESET 1, RESET 2, RESET T: starts STOPPED | G-245; G-246; G-247 |
| Power loss, spring design: hatches open, no movement on return; magnet and motor lose power together | G-248; G-240 |
| Belt drive no spring: type B stays, free to push (unpowered stepper back-drives); trains safe because track dead while not proven open; "no power means open" no longer holds; type A tends to fall shut, weight about 1.5 N against detent about 2 N (A, UNVERIFIED); needs counterweight, self-locking stage or brake | G-249; G-015 |
| Type A may fall onto a hand or a car; curtains and edge cannot stop a fall | G-250 |
| Owner decision passive safe state stands until owners decide | G-271; G-295 |
| GFCI trip of G3: machines rest, hatches open, all track dead | G-192 |
| Master stop or power loss opens the hatch, ends privacy: owners to accept | G-267 |
| Keep-alive locos barred from the wellness loop until run-on measured | G-239 |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Spring drive "kept in revision 10" until the owners decide | PR #290 docs/wall-hatches.md b3e1cd34 lines 3 to 5, 65, 152 ("Section 5's numbers assume a spring and are kept until the owners decide 2A.4") |
| "Lift designer, 27 December: belt both ways, no spring" | G-015; G-271; PR #290 lines 75 to 77 |
| Owner decision in force: passive safe state proven with power removed; spring meets it; belt drive: door A does not (tends to fall shut, "not a passive safe state as D-540 words it"); door B: owners decide whether "stays put, free to push" is accepted | G-271; PR #290 docs/wall-hatches.md L113 to L126, L433 to L434 (D-540) |
| "24 V lost or a master stop: machines rest, hatches open (spring design), all track dead" replaces "GFCI trip of G3" (groups not set for one 24 V main) | G-192; G-193; G-196; host decision of 27 December (one 24 V main) |
| Sketch of the two drives, no power: spring opens (clutch 20 N, spring 10 N); lift designer: door B stays put, belt slips at 20 N both ways | G-033; G-035; G-034; G-249 |
| Opening step 1: magnet released by the OPEN button, hatch stop ES3 or ES4, a master stop (K-S), loss of power; EST and the station stops ES1, ES2a, ES2b leave the hatches energized | emergency-stop-design.md section 2 table; lift-and-hatch-design.md 4.2 hatch circuit (L286 to L292) (Fable check, 27 December: "any stop" corrected) |
