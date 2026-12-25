# Notes for 30-power.html

Short names: DEC = KITT-coordination/decisions.md; LONG = kitt-stakeholder-report-draft3.md (frozen at D-624); FS = review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md (phase order is OLD, power tree used only for principle); OVAL = review/drafts/test-oval-2026-12-24/test-oval-system.md; TE = review/drafts/host-questions-2026-12-25/track-electrics.md.

| On the page | Source |
|---|---|
| GFCI required for the full-size layout; only the number of devices open | D-331, D-451, D-522 L7 |
| No GFCI confirmed on site | D-319 (b); LONG C.2.4. Whether today's outlets are GFCI is unknown, so the page says "none is confirmed" and not "none is fitted" |
| No 120 V cable along the track | FS 3.1 (Phase 1), TE section 2 item 2. Plan, not a decision |
| Track 15 V; two 15 V 5 A supplies ordered with the two track controllers | D-687, finances F-1. Expected 2027-01-04 to 2027-01-12 |
| District limits about 2 to 3 A | FS 3.3 (3.0, 2.0, 2.0 A), OVAL lines 300 to 301. LONG says 2.25 A or less per output on a board with two in use. All plan values |
| After a short circuit power stays off until a person switches it on | D-441, D-589. Not built. In the newest design one short puts ALL districts off (FS 3.7), so the matrix shows Rails off |
| One 24 V supply and one fused pair per machine | D-333, D-724 (explore in the report), TE section 3, page power24 |
| 12 V: one supply for two huts, 2 A fuse per hut | D-633 (decided for the test oval), FS 3.1 (proposed at full size); hut wires picture (2 A fuse, outside). Hut makes its own 5 V: same picture, FS 3.1 |
| Main computer on its own 5 V supply | LONG C.2.2 |
| Stops at every machine, master stop, none through the computer | D-509. Stop inside the wellness room: D-518 |
| Master stop = several buttons in one circuit, before the supplies | FS section 4 (4 buttons, proposal) |
| Track stop on the 120 V side of the two 15 V supplies | OVAL line 30 and 283 to 288, FS 3.1 (newest). LONG C.3.1 had it on the low-voltage side: older, not used |
| Huts, main computer and fridge cooling stay on after master stop | FS section 4; power24 picture. Huts are open: LONG C.3.6 |
| Machine stop also cutting the rails there: proposal | FS section 4 ("need the owner's yes") |
| Fridge cooling on its own circuit and GFCI, cut by no stop | FS 3.1; LONG C.3.5 option (b) is advice, not decided |
| Open: number of GFCI | LONG C.3.5 (Q-129, "Not yet"). Option (d), no GFCI on the fridge, left out: it conflicts with D-451 |
| Open: place of the 12 V supplies | LONG C.3.3 (D-582), FS 3.6; hut wires picture says "Place not chosen" |
| Open: master stop and huts | LONG C.3.6 (D-577) |
| Open: how track power stays off | LONG C.3.1 (Q-181, open), OVAL, D-441. Option C fails D-441 |
| 120 V work by a licensed electrician | D-720 (24 V by a Red Seal electrician is a wish), TE section 3 "Who installs" |

## Left open or left out
- No number of districts is given. The only full-size district plans (LONG A.5.4, FS 3.3) were made for the old phase order. A new plan is needed for the Windermere, Nelson and BC Rail Port lines, and for the triangle and wye (polarity).
- The number of supplies (18 in FS) is not given: old phase order.
- The part for the track stop is not confirmed (OVAL U-9), nor the part that watches the master stop (FS section 4). "Stays off if hit" is a requirement, not a proven property.
- What the wellness room stop switches off beyond the two hatches is a proposal (FS ES5).
- The total load on the wall circuit (FS 3.2, about 9.5 A) rests on guesses and the old order; left out. The breaker size has not been read.
- 24 V motor currents are not known.
- The size of the leakage sum on one GFCI is not measured; it decides option C.


## Changes by the checker, 2026-12-24
- "Track controller" is now "command station", the word of the other chapters.
- Huts after a master stop are marked "not decided" (D-577); the table showed it as settled.
- Short circuit: the text said only one section goes off, the table said all rails. Now both say all rails (FS 3.7, a draft; D-589 PQ-117 speaks of the one output).
- GFCI protects only what is plugged into it (track-electrics.md section 2). Stops are marked planned. The track stop "must stay off": the part is not confirmed (OVAL U-9).
- Open: fig/turnout-hut-wires.png says 12 V supplies "under the shelf", cable up to 3 m. This page advises one cupboard with long cables. One must change.


## Draft 3

Language and headings follow STYLE.md. Changes in substance:
- GFCI trip level 4 to 6 mA added (replaces "a fraction of a second"): track-electrics.md section 2, G1 (secondary source). A GFCI does not protect a person across live and neutral: same table.
- District limits lie within the 5 A rating of a track supply: test-oval-system.md 4.2 (3.40 A and 4.15 A of 5 A).
- Fuses: "a fault stays in one place" became "to protect the branch". The 2 A fuses do not separate two huts on one 12 V supply: test-oval-system.md 4.2 (F12).
- Leakage of about 4 mA for eleven 12 V supplies: full-size-connections-fable-2026-12-25.md row 13 (the review writes "GST40A12"). Split onto two devices above 2 mA: full-size-phase1-system.md 3.5. The recommendation (option B) is unchanged.
- "Not constructed" stands on the second page; the measures on the first page are headed "Planned".

Open: chapter 41 and row 13 of the connection review ask for two or three GFCI groups; this page recommends option B with a measurement first.

### Picture page power24 (signal-parts/power24_part.html, build_power24.py)
- "Class 2", 100 W, 432 W = 6 x 3 A x 24 V, initial fuse 4 A, 50 mm assumed: track-electrics.md section 3.
- 3 A is the board fuse, not a measured load; 5 % and 8 % are project limits (D-578): same section.
- The lift could restart when the stop is released: track-electrics.md section 3 (D-510, PA-5). No brake selected: full-size-connections-fable-2026-12-25.md row 6.
- A hand in a lift with no operator present must be proven during commissioning: the host's correction of 2026-12-25 (attendance only for testing and commissioning).
- The explanation of AWG numbers was removed (technical audience).

## Draft 3, checker, 2026-12-25
- The mention of an electrician is removed here and on the 24 V page (STYLE.md rule 11).
- District limit is again marked as planned, as in draft 2. "Earth" became "ground". Command station, fuse and firmware explained.
- 24 V page: added that a trapped hand may not be freed by the stop (D-482) and that hand protection is proven before unattended operation (D-750). AWG explained again.
