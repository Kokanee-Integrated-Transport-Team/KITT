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
        (R('Zone node frozen or 12 V lost'), 'rails dead and machine permission off within 250 ms', 'proposed')]
body = '<h2 style="margin-top:0">Failure cases</h2>' + table(heads, rows, (232, None, 78))
heads = ['Topic', 'Older source', 'Newer source', 'Holds']
rows = [('BD20 in hand', '3 (20 Dec.)', '4 (25 Dec.); 3 more decided 24 Dec., not recorded', '4 is newest'),
        ('B1 detector', 'not wired (11 Dec.)', 'wired to the rails in the 15 Dec. fault', 'both; DCC test to do'),
        ('Feeder turns', 'one turn, 8 mA', 'two turns, 4 mA: one axle trips it', 'not decided'),
        ('BD20 lead', '4-core 24 AWG, 1.1 m', '3 wires, to 2 m (phase 1 draft)', 'not settled'),
        ('Readers, full size', '24 (phase 1 draft)', '16, one per block (proposal)', 'not decided'),
        ('Tags per vehicle', 'one', 'two, about 40 more', 'not settled'),
        ('Tag number', 'Pi takes 10 hex digits only', 'PN532 UIDs of 4 or 7 bytes', 'Pi must change'),
        ('Beams per lift spot', 'two: inner and outer', 'four deck beams, two arm beams', 'not decided'),
        ('Overrun cut', '20 to 40 ms (estimate)', 'up to 70 ms', '70 ms; not measured'),
        ('Stop authority', 'oval: command station input', 'lifts: zone node cuts the rails', 'not reconciled'),
        ('Pushed cars at B', 'none pushed through B', 'backing both ways; guard beams at B', 'not reconciled'),
        ('Tag readers as detectors', 'asked by the host', 'coordinator: interim only, failing to occupied', 'not decided')]
body += '<h2 style="margin-top:8px">Conflicts between sources</h2>' + table(heads, rows, (136, 166, 280, None))
nk = [('Outlet and breaker, each 12 V supply', 'coordinator'), ('BD20 hole: four turns and feeder fit', 'coordinator'),
      ('BD20 release time and V+ current', 'coordinator'), ('Presence wire: circuit and pin', 'coordinator'),
      ('PN532 boards: 5 V serial safe', 'coordinator'), ('Read range under track, metal behind', 'coordinator'),
      ('Read zone at a lift, 30 mm along track', 'lift designer'), ('UID length of the ordered stickers', 'coordinator'),
      ('Reader wire size and core colours', 'coordinator'), ('Reader read time; speed over it', 'coordinator'),
      ('Beams see coupler heads at 10 mm', 'lift designer'), ('Stop error allowed by lift and unloader', 'lift designer'),
      ('Run-on of each locomotive', 'coordinator'), ('Car lengths in service, 225 or 200 mm', 'host'),
      ('"Car in position" sensor at B', 'lift designer'), ('Model of the IR beam sensors bought', 'host'),
      ('Command station inputs, oval beams', 'coordinator'), ('Rail cut on the main beside A', 'lift designer')]
half = (len(nk) + 1) // 2
col = lambda q: table(['Not known (bench or reading)', 'Who'], q, (246, None))
body += f'<h2 style="margin-top:8px">Not known, and who finds out</h2><div class="row" style="gap:18px"><div style="flex:1">{col(nk[:half])}</div><div style="flex:1">{col(nk[half:])}</div></div>'
foot = ('Merged: on main, not run on hardware. Designed: decided, not built. Proposed: coordinator or lift designer drafts. '
        'Sources: detection fact sheet with its corrections; occupancy engine and commissioning notes on main; test oval draft; backing, lift and barrier arms designs; host decisions of 20 to 27 December.')
finish(__file__, port('Detection and Stopping: Failures, Conflicts, Not Known', body, foot=foot))
