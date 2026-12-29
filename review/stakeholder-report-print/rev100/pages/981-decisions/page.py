import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def d(t, before): return f'{t}, <span style="font-weight:400;color:#6c6d6f">{before}</span>'
heads = ['', 'Decision, needed before', 'Options and what each changes']
rows = [
 'Layout and walls',
 ('1', d('Single or double track', 'Phase 1 design'), 'single track with handovers (host&rsquo;s sketch: through hatch 2, along the kitchen east and south sides) against added double track; to be evaluated'),
 ('2', d('South triangle', 'Phase 1 design'), 'at the south end of the kitchen west side, aligned with the Fort Langley wye: place confirmed by the host; geometry still to design (coordinator&rsquo;s proposed drawing, not measured)'),
 ('3', d('Rough-in of later junctions', 'Phase 1 track'), 'Phase 2 junctions roughed in during Phase 1, the wye and south junction during Phase 2 (host); how they are roughed in is not designed'),
 ('4', d('Track arrangement at hatch 2', 'south wall framed'), '1: turnout inside, 450 mm (18 in), panel and drive do not fit; 2a to 2c: outside, 200 mm (8 in), lounge track moves 0.28 to 0.55 m; 3 to 6: 200 to 300 mm; hatch 2 triangle: place confirmed by the host, geometry proposed, not measured'),
 ('5', d('Hatch state on loss of power', 'Phase 1 design'), 'spring opens: hand freed, track clear, privacy ends at every power cut or master stop; belt drive both ways without spring (lift designer): stays shut, passive safe state not defined'),
 ('6', d('Hatch 1 opening; curve near a hatch', 'framing'), '150 x 153 mm rough (hatch design) or 200 x 200 mm (coordinator studies); smallest curve 0.46 m (hatch design), 560 mm only where space limits it, or 900 mm or more (asked before framing)'),
 ('7', d('Backing in the walls', 'hatch frames'), 'outside the fit-out scope today; the hatch frames need it from 2100 to 2500 mm above the floor'),
 ('8', d('Reversing sections', 'Phase 1 track'), 'wellness room part and Port Line, 11.4 and 30.2 m, swapped by a board output (not verified) or a reverser; short legs of 1.45 and 1.7 m (freight train 1.84 m)'),
 ('9', d('Support check', 'any drilling'), 'who calculates and who checks the supports; no anchor found yet for 4 kN pull and 2 kN sideways at 60 mm depth'),
 ('10', d('Track above desks and offices', 'Phase 3 design'), 'not permitted; or permitted with a raised edge that holds a derailed train'),
 ('11', d('Delivery points beyond B', 'Phase 2 design'), 'siding at C only if used as a second delivery point; unloading at Creston (kitchen east wall, staff lockers) and Nelson as proposed options; loading only at A; a delivery siding at B to be explored'),
 'Safety and stops',
 ('12', d('Where the stops cut track power', 'first train run'), 'mains side of the 15 V supplies (oval draft; candidate switch shows no Canadian mark); mains contactors (older draft); relays at the 15 V and 24 V supply outputs (stop design, newest)'),
 ('13', d('Reset of the track stop', 'first train run'), 'latching stop and a project program, no restart after a short (rec.); stock program, power returns by itself after a short; feed cut only, trains resume at their last speed'),
 ('14', d('Booster handler on loss of RailSync', 'first live run'), 'required by an earlier decision; the oval draft leaves it out because a handler replaces the firmware&rsquo;s own switch-off 100 ms after the loss'),
 ('15', d('Track trip current', 'first train run'), '3.0 A: two trains in a reversing section; 2.0 A: keeps the 1 V loss with eight hatch and lift contacts in the line. Needs measured locomotive currents'),
 ('16', d('Track dead at the unloader', 'lift B built'), 'yes, by switches, stop and controller (rec.); the same with a 2.7 m (9 ft) bypass at B; no, software holds the train'),
 ('17', d('Track switched off by the stops', 'stop wiring'), 'a hatch stop kills all track, a stop at A or B the track there (rec.); or only the machine stops'),
 ('18', d('Turnout huts in the master stop', 'stop wiring'), 'no: huts keep reporting, a faulty hut could move a turnout (rec.); yes: servos stop, positions lost'),
 ('19', d('Locomotives that roll on unpowered', 'trains at a lift or hatch'), 'not permitted until their run-on is tested (rec.); permitted'),
 ('20', d('Stopping a train at the lifts', 'lifts A and B built'), 'four beams per lift, 1.0 m (39 in) switched track each side of A, guard beams at B for pushed cars (rec. if it fits); two beams, one direction only; dead rail at A 1.65, 2.00 or 1.0 m each side'),
 ('21', d('Barrier arms', 'lifts A and B built'), 'arms at B down at rest (earlier decision) or up, lowered for unloading; time limit 60 s by hardware (earlier decision) or 47 s counted on live rails only'),
 ('22', d('Holding a load without power', 'brake selection'), 'rule kept: brakes on loading lift and wall lift, springs on the unloader plates (brake motor about $47 USD each, no brake output on Rev H); waived as the lift designer asks; wall lift: fixed tray, drop test, lift-off platform'),
 ('23', d('Hand guard, top of the loading lift', 'unattended operation at A'), 'fixed hood (rec.); light beam with its own circuit'),
 ('24', d('Tests before unattended operation', 'unattended operation'), 'all eight proposed tests, signed by the owners (rec.); or a shorter list'),
 ('25', d('Hatch light curtain while open', 'hatch wiring'), 'a reach into the open hatch also stops passing trains; or it acts only while closing'),
 ('26', d('One turnout loses its position proof', 'automated runs'), 'only that train stops, power stays on; or full stop, all track off'),
]
body = '<style>.pp table{font-size:11.6px;line-height:1.18}.pp td{padding-top:2px;padding-bottom:2px}</style>' + table(heads, rows, (24, 232, None))
foot = ('rec.: recommended in the coordinator&rsquo;s design notes; the owners decide. '
        'Sources: decisions list of 25 December; conflicts sections of fact sheets A to H and their corrections; host decisions and marks to 28 December.')
finish(__file__, port('Decisions Required', body, foot=foot))
