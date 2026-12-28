import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd">{t}</span>'
heads = ['Failure', 'What the design does', 'Design']
rows = [(R('BD20 lead cut, merged hut 0 wiring'), 'reads a steady clear, the same as an empty block', 'merged'),
        (R('BD20 lead cut, oval node'), 'self-test fails: detector unproven, block counts occupied', 'proposed'),
        (R('Rails dead under a train'), 'detector reads clear; the block counts as unknown', 'merged rule'),
        (R('Clear under a train reported stopped'), 'HALT, latched until an administrator acknowledges it', 'merged'),
        (R('BD20 false occupied'), 'seen 9 and 10 Dec. on B1, no locomotive; long blocks: rail capacitance', 'observed'),
        (R('Car without current draw'), 'seen by no detector; the oval runs the locomotive alone', 'proposed'),
        (R('Reader lost or hung'), 'identity unknown for that pass; turnout, frog and lamps unaffected', 'proposed'),
        (R('Pair reads a train the other way'), 'HALT everything', 'merged'),
        (R('Oval stop beam stuck at "seen"'), 'caught by the per-beam test in the siding node; timeout stops the train', 'designed'),
        (R('Lift beam wire cut, node in reset'), 'reads blocked: no "car at spot"; stuck receiver found in the dark slot', 'proposed'),
        (R('Pulled: inner beam dies, car overruns'), 'up to 30 mm overrun not seen; needs two faults; found at departure', 'proposed'),
        (R('Pushed: stop beam blocked by a hand'), 'stops up to 30 mm short and looks right; found by the proving move', 'proposed'),
        (R('Zone node frozen or 12 V lost'), 'rails dead and machine permission off within 250 ms', 'proposed'),
        (R('Unexpected tag on a live route'), 'full stop: any tag but the session train\'s, or its tag at a reader off its path', 'proposed'),
        (R('Car detached from its train'), 'a car counts only when its first and last axles draw current; last car not read: track behind stays reserved', 'proposed')]
body = '<h2 style="margin-top:0">Failure cases</h2>' + table(heads, rows, (232, None, 78))
heads = ['Topic', 'Sources disagree (older; newer)', 'Holds', 'What it decides']
rows = [('BD20 in hand', '3 (20 Dec.); 4 (25 Dec.), 3 more decided 24 Dec.', '4 is newest', 'first lap needs B1, B2, B3, B5 commissioned'),
        ('B1 detector', 'not wired (11 Dec.); wired in the 15 Dec. fault', 'both', 'DCC test before reuse'),
        ('Feeder turns', 'one turn, 8 mA; two turns, 4 mA', 'not decided', 'one axle or two to trip a block'),
        ('BD20 lead', '4-core 24 AWG, 1.1 m; 3 wires, to 2 m', 'not settled', 'cable and plug to buy'),
        ('Readers, full size', '24 (phase 1 draft); 16, one per block', 'not decided', 'readers to buy beyond the 15'),
        ('Tags per vehicle', 'one; two, about 40 more', 'not settled', 'tags to buy'),
        ('Tag number', 'Pi takes 10 hex digits; UIDs of 4 or 7 bytes', 'Pi must change', 'no read accepted until changed'),
        ('Beams per lift spot', 'two; four deck beams plus two arm beams', 'not decided', 'parts and pins at A and B'),
        ('Overrun cut', '20 to 40 ms (estimate); up to 70 ms', '70 ms', 'dead rail length'),
        ('Stop authority', 'oval: command station input; lifts: zone node', 'not reconciled', 'which controller stops the beer train'),
        ('Pushed cars at B', 'none pushed through B (arms design); backing both ways (host, 25 Dec.)', 'host decision', 'arms design line to change; guard beams at B (proposed) needed before a car leads through B'),
        ('Readers as detectors', 'asked by the host; interim only, failing to occupied', 'not decided', 'detection before more BD20 arrive')]
body += '<h2 style="margin-top:8px">Conflicts between sources</h2>' + table(heads, rows, (118, 262, 92, None))
nk = [('Outlet and breaker, each supply', 'coordinator', 'mains overcurrent protection of each supply; no source names it'),
      ('BD20 hole fit, release time, V+ current', 'coordinator', 'self-test turns fit the hole; once-a-second test window under 100 ms'),
      ('Presence wire: circuit and pin', 'coordinator', 'until built, no BD20 clear is trusted and no detector is commissioned'),
      ('PN532 board 5 V safe; sticker UID length', 'coordinator', 'whether the reader takes 5 V serial; tag number format for the Pi'),
      ('Read range under track, metal behind', 'coordinator', 'whether readers can sit under cork, tie and rail (21.5 mm)'),
      ('Reader wire size, read time, speed', 'coordinator', 'speed over readers: 30 scale mph until the read time is measured'),
      ('Read zone at a lift, 30 mm along track', 'coordinator', 'whether the spot reader identifies the car at the lift spot'),
      ('Beams see coupler heads at 10 mm', 'lift designer', 'four-beam stop scheme stands on it; else posts follow the sensed length'),
      ('Lift stop error; car-in-position sensor at B', 'lift designer', 'stop accuracy the beams must reach (±8 mm at B, from an older unloader)'),
      ('Run-on of each locomotive', 'coordinator', 'dead rail length'),
      ('Car lengths in service, 225 or 200 mm', 'host', 'beam post positions; a wrong length stops 10 mm past or 15 mm short'),
      ('Command station inputs, oval beams', 'coordinator', 'whether the oval stop beams can be wired to the command station'),
      ('Rail cut on the main beside A', 'lift designer', 'dead section on the main beside A; needed before the track is laid')]
body += '<h2 style="margin-top:6px">Not known, and who finds out</h2>' + table(['Not known (bench or reading)', 'Who', 'What it decides'], nk, (250, 84, None))
body = '<style>.pp .c607 table{font-size:11.9px;line-height:1.17;margin:1px 0 4px}.pp .c607 td{padding:1px 6px 1px 0}.pp .c607 h2{margin-bottom:2px}</style><div class="c607">' + body + '</div>'
foot = ('Merged: on main, not run on hardware. Designed: decided, not built. Proposed: drafts. '
        'Sources: detection fact sheet with its corrections; occupancy engine and commissioning notes on main; test oval draft; backing, lift and barrier arms designs; host decisions of 20 to 27 December.')
finish(__file__, port('Detection and Stopping: Failures, Conflicts, Not Known', body, foot=foot))
