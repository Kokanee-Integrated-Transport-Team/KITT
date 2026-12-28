import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def c(t, d): return f'<b>{t}</b> {d}'
heads = ['Criterion', 'Basis', 'Changing it: could improve, could worsen, limits, what a change requires']
rows = [
 (c('Safety decides last.', 'A stop by wire overrides every program; never into an occupied block, never past a red signal.'),
  'a program fault must not move a train or a machine',
  'not to be relaxed; any change needs a hazard review and a host decision'),
 (c('One can per trip,', 'fridge to recipient.'),
  'one can is simple to prove present: one sensor per position',
  'improves: several cans per train cut the time for many orders at once (24 orders, 3 trains: middle 32.6 min with 1 car; with 4 cars 28.4 min, or 22.3 min if unloading takes all cans at once, simulated); requires multi-can loading, unloading and a sensor per can'),
 (c('Expansion by phase.', 'Each phase extends the preceding one; turnouts of the next phase roughed in.'),
  'each phase is a complete delivery system',
  'building all at once removes rough-in work; requires the full layout designed and priced first'),
 (c('Speed', 'at most 48 km/h (30 mph) full size, about 0.15 m/s (6 in/s) at 1:87.'),
  'appearance and safety: the trains take curves far tighter than a full-size locomotive (610 mm at 1:87 is 53 m full size)',
  'faster: shorter beer delivery time; worse: 416 mm travelled in 2.7 s at this speed, more derailment risk in curves; limit until the tag reader read time is measured; requires measured stopping distances'),
 (c('Rail height', 'approximately 2.3 m (7 ft 6 in) above the floor.'),
  'trains pass overhead; lift heights follow it; subject to field verification',
  'lower: shorter lifts and wall lift travel; worse: track closer to heads and in reach; requires a recheck of lifts, supports and hatch openings'),
 (c('Pickup height', '1061 mm (3 ft 6 in) or 961 mm (3 ft 2 in) above the floor, by wall lift option; not chosen.'),
  'tray within reach of a standing recipient',
  'lower: longer wall lift travel; limit: largest travel 1365 mm and lowest pickup 946 mm with the drawn mounts; requires a site measurement before the C-beam is cut'),
 (c('HO scale 1:87; minimum radius 610 mm (24 in);', '560 mm (22 in) only where space limits it.'),
  'long cars stay on the track; 0.91 m advised for 85 ft cars',
  'tighter: more track in the space; worse: derailment and coupler risk for long cars; requires a curve test of the longest cars (pending)'),
 (c('Both directions.', 'No normal direction; a locomotive leads in reverse only after its own recorded test.'),
  'trains run, load and deliver either way round',
  'one direction is excluded by the host; limit: dead rails cannot stop cars pushed ahead of a locomotive; requires guard beams at B'),
 (c('Command station alone moves trains.', ''),
  'one point at which every train can be stopped',
  'a second controller would add a second path to be stopped; requires a change to the stop design'),
 (c('Unconfirmed means stopped.', 'A block counts as occupied until proven clear.'),
  'a failed sensor must not lead to a collision',
  'not to be relaxed; the cost is a stop on every sensor fault'),
 (c('Elapsed time is not a confirmation.', 'A sensor or an operator confirms each step.'),
  'a train or a lift can be late or stuck',
  'timers alone would save sensors; a late train would then count as arrived'),
 (c('Emergency stops by wire', 'within reach of each machine, and a master stop; both operate without software.'),
  'they remain effective if the computer fails',
  'requires the safety relays, force-guided relays and buttons to be chosen'),
 (c('Passive safe state', 'of every de-energized machine.'),
  'a power failure must not drop a can or trap a hand',
  'the lift designer asks to waive brakes (brake motor about $47 USD each, no brake output on the Rev H board); a waiver requires a host decision and a drop test'),
 (c('Ground-fault (GFCI) protection', 'for the entire layout.'),
  'trips on a small leakage current to ground',
  'more groups: fewer parts of the layout lost per trip; requires a leakage current calculation'),
 (c('Catch below the track', 'above desks and at can transfer points.'),
  'a derailed car or a can must not fall on people',
  'omitting it where no one sits saves material; requires a survey below each shelf'),
 (c('Layout controllers wired, radios disabled.', ''),
  'reliability',
  'radios would save cable; loss of link must then be designed for in every controller'),
]
body = ('<style>.pp table{font-size:11.6px;line-height:1.19}.pp td{padding-top:3px;padding-bottom:3px}.pp td.k{font-weight:400}</style>'
        + table(heads, rows, (208, 178, None)))
lead = 'Criteria that apply to all phases. Most are design requirements, not yet implemented.'
foot = ('Sources: decisions on safety, stops, directions and attendance; rail height planning value and wall lift limits (lift designer, 27 December); curve advice of the hatch 2 study; '
        'stopping distance of the lined-turnout design; simulation of 24 orders at once (27 December); host marks of 27 December (radius, wired controllers, safety, curves).')
finish(__file__, port('Basis of Design', body, lead=lead, foot=foot))
