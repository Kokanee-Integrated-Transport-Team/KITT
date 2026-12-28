import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
R = lambda x: f'<span class="rd">{x}</span>'
fail = [
    (R('Clutch seized'), 'edge force up to motor stall, about 40 N (A); the clutch alone does not cover it', 'contact edge, curtains; BT11'),
    (R('Belt tightened (belt drive)'), 'slip limit rises towards stall, about 40 N; a stretched belt may not close (safe)', 'BT2, edge, curtains'),
    (R('A force set wrong'), 'push to open over 20 N: spring under 6.7 N, magnet over 25 N, friction over 5 N. Edge over 20 N: clutch over 26 N. Spring over 14.5 N: does not close (safe)', 'BT1, BT2, BT4, BT8; edge'),
    (R('Program or board fault'), 'force still set by the clutch; close timer and edge cut the feed', 'BT10'),
    (R('Hand in the opening, train passing'), 'curtains stop the panel, not the train; 25 mm finger gap, 110 mm height proposed; curtain trip may drop K4 (W9)', 'owners to decide'),
    (R('Operator at the pocket mouth'), 'panel opens without warning near the face', 'pocket guard; BT8'),
    (R('Train across a reversing gap'), 'it can feed the room until all track is off, under 0.2 s (estimate)', 'all track off (SR-T, K-T1, K-T2) under 0.2 s; estimate, not tested')]
conf = [
    ('Hatch 1 wall: <span style="font-weight:400">&ldquo;north wall (W1)&rdquo; in the hatch design; the map draws a north-south wall line</span>', 'framing location; site plan needed'),
    ('Smallest curve at a hatch: <span style="font-weight:400">0.46 m (18 in) basis of the widths; layout 560 mm only where space limits, 610 mm (24 in) elsewhere (host); 900 mm asked</span>', 'clear width (130 mm near a curve); hatch design not updated'),
    ('24 V with a motor: <span style="font-weight:400">W30 branch 1 A fuse, 18 AWG; 3 A with a motor; now the 24 V main (host)</span>', 'motor feed wiring; not resolved')]
# ---------- hatch 1 opening, wall elevation from the room side; mm about the rail top (2300 above the floor) ----------
d = S(340, 182); K, CX, CY = 0.74, 88, 128
X = lambda x: CX + x*K; Z = lambda z: CY - z*K
def rr(x0, x1, z0, z1, f, st, sw, dash=''): d.r(X(x0), Z(z1), (x1 - x0)*K, (z1 - z0)*K, f, st, sw, 0, dash)
rr(-112, 112, -70, 170, BG, 'none', 0)                                    # wall face, 117.5 thick, not built
rr(-100, 100, -50, 150, '#fff', AMD, 1.4, '6 3')                           # rough, coordinator check
rr(-75, 75, -38, 115, '#fff', BL, 1.4, '9 3 2 3')                          # rough, hatch design
rr(-62.5, 62.5, -33, 110, '#fff', INK, 1.4)                                # clear opening
rr(-62.5, 62.5, -33, -15, '#e8d9b5', '#8a7a55', .8)                        # deck piece on the sill
for xr in (-8.25, 8.25): rr(xr - 1.5, xr + 1.5, -15, 0, '#55585f', '#2f3034', .4)
rr(-33, 33, 0, 80, '#fbf1dc', AMD, 1, '3 2')                               # car outline
LX = 190
def lab(y, lines, c, px, pz):
    for i, t in enumerate(lines): d.t(LX, y + i*13, t, 12, c, 600 if i == 0 else 400)
    d.lead(LX - 3, y - 4, X(px), Z(pz), c)
lab(12, ['Rough 200 x 200 (check)', '50 below, 150 above rail'], AMD, 100, 150)
lab(49, ['Rough 150 x 153 (design)', 'sill 38 below, head 115 up'], BL, 75, 115)
lab(86, ['Clear 125 x 143', '110 above rail; 29.5 gaps'], INK, 62.5, 100)
lab(123, ['Car 66 x 80 (estimate)', 'above the rail'], AMD, 33, 60)
lab(160, ['Rail top 2300 above floor', 'deck 2267 to 2285'], GR, 8.25, -4)
nk = [
    ('Door type A or B at each location; how the panel passes the rails; deck piece on the sill', 'framing of both openings', 'lift designer, on site'),
    ('Spring, or belt drive with no spring (lift designer); safe state of door B; hold of door A', 'drive parts; force values (they assume a spring)', 'owners, via the coordinator'),
    ('Motor, belt, tensioner, damper; magnet hold (22 N start value, or 13 N or less to yield to a 20 N push); contact edge size and gap', 'bench tests BT1 to BT15, BT-S1', 'lift designer'),
    ('Headroom at both hatches; studs and services at each opening', 'door type at hatch 1', 'track supports designer, site'),
    ('Self-checking curtain small enough; its fit at hatch 1', 'closing with a hand in the path', 'coordinator, lift designer'),
    ('Safety relay type; motor card, close timer, motor feed wire and fuse; 24 V main and buck converter ratings and models; floating hatch branch', 'hatch wiring; 24 V and 12 V feeds', 'coordinator'),
    ('Trip current 2.0 or 3.0 A', 'track voltage at A and B: 8 relay contacts in series, 0.010 ohm each at 3.0 A, 0.031 at 2.0 A', 'owners'),
    ('Car outline, tallest locomotive; backing in the walls', 'opening sizes; frame fixing', 'owners'),
    ('Run-on of trains and the 0.2 s cut', 'close wait', 'coordinator (tests)'),
    ('Track arrangement at hatch 2; the &ldquo;new proposed triangle&rdquo; option', 'hatch 2 opening: 350 mm rough drawn, 370 needed, 450 nominal (coordinator check)', 'host')]
body = (f'<h2 style="margin-top:0">Failure cases <span>(spring drive of the hatch design unless stated; forces assumed)</span></h2>{table(["Case", "What happens", "Covered by"], fail, (180, 350, None))}'
        f'<h2 style="margin-top:5px">Conflicts between sources <span>(drawing: hatch 1 rough opening, holds up the framing size, not resolved; mm, nothing measured)</span></h2>'
        f'<div class="row" style="gap:10px;align-items:flex-start">{d.html()}<div style="flex:1">{table(["Topic; the two sources", "Holds up; state"], conf, (250, None))}</div></div>'
        f'<h2 style="margin-top:5px">Not known <span>(what it holds up, who finds out)</span></h2>{table(["Item", "Holds up", "Who"], nk, (320, 236, None))}')
foot = ('BT1 to BT15, BT-S1: bench tests of the hatch design. Relay and stop faults: see Wall Hatch: Track Interlock. Sources: hatch design revision 10 of 27 December; lift and hatch design of 25 December (proposed); hatch review; coordinator check; hatch 2 width study; host decisions of 27 December.')
finish(__file__, port('Wall Hatch: Failures, Conflicts, Not Known', body, foot=foot))
