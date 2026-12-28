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
    (R('Train across a reversing gap'), 'it can feed the room until all track is off, under 0.2 s (estimate)', 'not covered')]
conf = [
    ('Opening on power loss', 'spring opens; meets the owner decision', 'lift designer: belt both ways, slips at 20 N, no spring', 'drive parts; the safe state. Owners decide'),
    ('Hatch 1 wall; rough opening', '&ldquo;north wall (W1)&rdquo;; 150 x 153 mm, sill 38 below rail', 'north-south wall line on the map; 200 x 200 mm, 50 below to 150 above', 'where and how big the opening is framed; site plan needed'),
    ('Smallest curve at a hatch', '0.46 m (18 in), basis of the widths', 'layout: 560 mm only where space limits it, 610 mm (24 in) elsewhere (host); 900 mm asked', 'clear width (130 mm near a curve); hatch design not updated'),
    ('24 V with a motor', 'W30 hatch branch: 1 A fuse, 18 AWG', '3 A with a motor; supply now the 24 V main (host)', 'motor feed wiring; not resolved')]
nk = [
    ('Door type A or B at each location; how the panel passes the rails; deck piece on the sill', 'framing of both openings', 'lift designer, on site'),
    ('Spring or no spring; safe state of door B; hold of door A', 'drive parts; force values (they assume a spring)', 'owners, via the coordinator'),
    ('Motor, belt, tensioner, damper; magnet hold (22 N start value, or 13 N or less to yield to a 20 N push); contact edge size and gap', 'bench tests BT1 to BT11', 'lift designer'),
    ('Headroom at both hatches; studs and services at each opening', 'door type at hatch 1', 'track supports designer, site'),
    ('Self-checking curtain small enough for the opening; its fit at hatch 1', 'closing with a hand in the path', 'coordinator, hatch designer'),
    ('Safety relay type; motor card, close timer, motor feed wire and fuse; 24 V main and buck converter ratings and models; floating hatch branch', 'hatch wiring; 24 V and 12 V feeds', 'coordinator'),
    ('Trip current 2.0 or 3.0 A', 'track voltage at A and B: 8 relay contacts in series, 0.010 ohm each allowed at 3.0 A, 0.031 at 2.0 A', 'owners'),
    ('Car outline, tallest locomotive; run-on and the 0.2 s cut; backing in the walls', 'opening sizes; close wait; frame fixing', 'owners'),
    ('Track arrangement at hatch 2; the &ldquo;new proposed triangle&rdquo; option', 'hatch 2 opening: 350 mm rough drawn, 370 needed, 450 nominal (coordinator check)', 'host')]
body = (f'<h2 style="margin-top:0">Failure cases <span>(spring drive of the hatch design unless stated; forces assumed)</span></h2>{table(["Case", "What happens", "Covered by"], fail, (190, 360, None))}'
        f'<h2 style="margin-top:5px">Conflicts between sources</h2>{table(["Topic", "One source", "Other source", "Holds up; state"], conf, (118, 170, 226, None))}'
        f'<h2 style="margin-top:5px">Not known <span>(what it holds up, who finds out)</span></h2>{table(["Item", "Holds up", "Who"], nk, (296, 236, None))}')
foot = ('BT1 to BT11: bench tests of the hatch design. Relay and stop faults: see Wall Hatch: Track Interlock. Sources: hatch design revision 10 of 27 December; lift and hatch design of 25 December (proposed); hatch review; coordinator check; hatch 2 width study; host decisions of 27 December.')
finish(__file__, port('Wall Hatch: Failures, Conflicts, Not Known', body, foot=foot))
