import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
R = lambda x: f'<span class="rd">{x}</span>'
fail = [
    (R('Clutch seized'), 'edge force up to motor stall, about 40 N (A); the clutch alone does not cover it', 'contact edge, curtains; BT11'),
    (R('Belt tension raised in service'), 'slip limit rises towards stall, about 40 N; a stretched belt may not close (safe)', 'BT2, edge, curtains'),
    (R('Spring under 6.7 N / over 14.5 N'), 'push to open over 20 N, may not open unpowered / panel does not close (safe)', 'BT1, BT4 / BT2, BT8'),
    (R('Clutch, magnet or friction set wrong'), 'edge force over 20 N (clutch over 26 N); push to open over 20 N (magnet over 25 N, friction over 5 N)', 'BT1, BT2, BT4; edge'),
    (R('Program or board fault'), 'force still set by the clutch; close timer and edge cut the feed', 'BT10'),
    (R('K-MAG welded'), 'panel stays shut, loop dead; stop button or a push opens it', 'CLOSED does not end'),
    (R('Hatch 24 V cable crushed'), 'fuse blows, or one stop pole is lost', 'each press with 24 V on'),
    (R('Hand in the opening, train passing'), 'curtains stop the panel, not the train; 25 mm finger gap, 110 mm height proposed; curtain trip may drop K4 (W9)', 'owners to decide'),
    (R('Operator at the pocket mouth'), 'panel opens without warning near the face', 'pocket guard; BT8'),
    (R('Train across a reversing gap'), 'it can feed the room until all track is off, under 0.2 s (estimate)', 'not covered')]
conf = [
    ('Opening on power loss', 'spring opens (hatch design, coordinator, owner decision)', 'lift designer: belt drive both ways, 20 N belt slip, no spring', 'owners decide'),
    ('Magnet hold', '22 N start value', 'under 20 N; about 13 N if a 20 N push must open it fed', 'revision 10 newest'),
    ('Hatch 1 wall', '&ldquo;north wall (W1)&rdquo;', 'north-south wall line on the map', 'site plan needed'),
    ('Hatch 1 rough opening', '150 x 153 mm, sill 38 below rail', '200 x 200 mm, 50 below to 150 above', 'not resolved'),
    ('Hatch 2, two tracks', '350 mm rough', '370 needed, 450 nominal (coordinator)', 'design frozen'),
    ('Smallest curve at a hatch', '0.46 m (18 in)', '559 mm layout minimum; 900 mm asked', 'not resolved'),
    ('24 V fuse with a motor', 'W30: 1 A fuse, 18 AWG', 'supply 3 A with a motor', 'not resolved')]
nk = [
    ('Door type A or B at each location; how the panel passes the rails; deck piece on the sill', 'lift designer, on site'),
    ('Spring or no spring; safe state of door B; hold of door A', 'owners, via the coordinator'),
    ('Motor, belt, tensioner, magnet, damper, contact edge: no model', 'lift designer'),
    ('Headroom at both hatches; studs and services at each opening', 'track supports designer, site'),
    ('Curtain small enough with safety outputs; its fit at hatch 1', 'coordinator, hatch designer'),
    ('Safety relay type; motor card, close timer, motor feed wire and fuse', 'coordinator'),
    ('Car outline, tallest locomotive; run-on; trip current 2.0 or 3.0 A; backing in the walls', 'owners'),
    ('Track arrangement at hatch 2; the &ldquo;new proposed triangle&rdquo; option', 'host')]
body = (f'<h2 style="margin-top:0">Failure cases <span>(revision 9 drive unless stated; forces assumed)</span></h2>{table(["Case", "What happens", "Covered by"], fail, (190, 360, None))}'
        f'<h2>Conflicts between sources</h2>{table(["Topic", "One source", "Other source", "State"], conf, (150, 200, 236, None))}'
        f'<h2>Not known <span>(and who finds out)</span></h2>{table(["Item", "Who"], nk, (460, None))}'
        '<h2>Open points named in the hatch design</h2><div class="row" style="gap:20px"><div style="flex:1">' + ul(['<b>Contact edge:</b> size and the gap g at CLOSED.', '<b>Magnet:</b> hold against the gap; residual hold.']) + '</div><div style="flex:1">' + ul(['<b>Curtain:</b> a small enough self-checking curtain, not verified.', '<b>Trains:</b> run-on and the 0.2 s cut; car outline, locomotive heights, pull.']) + '</div></div>')
foot = ('BT1 to BT11: bench tests named in the hatch design. Cases K4 welded, OPEN switch stuck and RESET with a stored speed: see Wall Hatch: Track Interlock. '
        'Sources: hatch design revision 10 of 27 December (sections 5, 8, open points); lift and hatch design of 25 December (proposed); hatch review of 25 December; coordinator check of the hatch design; hatch 2 width study.')
finish(__file__, port('Wall Hatch: Failures, Conflicts, Not Known', body, foot=foot))
