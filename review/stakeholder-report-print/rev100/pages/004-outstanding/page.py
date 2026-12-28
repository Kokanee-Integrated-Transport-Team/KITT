import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# path from today to Phase 1: the two tables below are the two gates
s = S(720, 68)
G = [(0, 150, ['Today', 'test table built, no power'], GR), (196, 190, ['Test table automation', 'testing'], BL), (432, 150, ['Phase 1 design', 'finalized'], BL), (628, 92, ['Phase 1', 'construction'], GR)]
chain(s, 4, 46, G)
s.t(178, 66, 'table 1', 12, RD, 600, 'middle'); s.t(409, 66, 'table 2', 12, RD, 600, 'middle')
heads = ['Item', 'Outstanding', 'Dependent activity']
t1 = [
 ('Power ban conditions', 'isolators fitted; checks of parts present at the fault of 15 December; software audit passed and recorded', 'any power to the test table'),
 ('Emergency stops', 'designed on paper; reset method not decided; safety relay and buttons not selected', 'first train movement'),
 ('Track power detection', 'an occupancy detector reads clear on dead track: dead track must count as occupied (self-test designed)', 'automatic train operation'),
 ('Turnout huts', 'controller type; hut program not written; LINED latch that expires on its own', 'automatic turnout operation'),
 ('Track trip current', '2.0 or 3.0 A; needs measured locomotive currents', 'first train run'),
 ('Booster on loss of RailSync', 'handler required by an earlier decision, left out of the oval draft', 'first live run'),
 ('Software', 'card taps into R.O.N.A.L.D.; planner link to the dispatcher (own design and approval)', 'automated runs'),
 ('Second test table', 'L-shaped test layout proposed; needs bench work; does not fit in the boardroom', 'tests beyond the oval (scope not set)'),
]
t2 = [
 ('Layout and phasing', 'preliminary options proposed; single track with handovers or double track; triangles; finalizing them finalizes the controllers and the full communications, logic and power system', 'all of Phase 1'),
 ('Control enclosure, screen', 'proposed on top of the fridge; ventilation; screen position', 'all cable lengths'),
 ('Wall openings and hatches', 'designed on paper; safety relay and magnet not selected', 'Windermere Line loop'),
 ('Link to the lift boards', 'adapters at both ends or a station bus; message specification', 'lifts working with trains'),
 ('Brakes and catches', 'brake required, not chosen (waiver asked); catches not designed', 'lift operation with a can'),
 ('Track cut-out at the lifts', 'relays and switches designed on paper; safety relay not selected; barrier arms proposed', 'loading and unloading'),
 ('Hand and can detection', 'designed on paper; sensors not selected; a can lost between A and B is noticed only at B', 'unattended operation'),
 ('Unloader controller', '5 inputs per board; two switches per input, otherwise a second board', 'unloading at B'),
 ('Can restraint on the flat car', 'preliminary design done', 'any train with a can on board'),
 ('Reversing sections', 'polarity swap by a board output or a reverser, not chosen', 'trains changing direction of travel'),
 ('Derailment protection', 'tray or raised edge that holds a derailed train', 'track above desks'),
 ('Fridge', 'cooling unit not chosen; capacity, can size and temperature open', 'loading at A'),
]
body = ('<style>.pp table{font-size:12px;line-height:1.2}</style>' + s.html()
        + '<h2 style="margin-top:6px">Table 1: Required Before Test Table Automation Testing</h2>' + table(heads, t1, (170, 360, None))
        + '<h2>Table 2: Required Before Finalizing the Phase 1 Design</h2>' + table(heads, t2, (170, 360, None))
        + '<p style="margin-top:6px"><b>Later:</b> ordering, web or mobile based, to be explored; additional boosters if two boards are insufficient (Phases 2 and 3).</p>')
lead = 'Items without a final selection or design, each with the activity that waits for it. Designed on paper means not constructed or tested.'
foot = ('Dimensions subject to field verification. Sources: fact sheets A to H and their corrections; host marks of 27 December (split of this list, can restraint, second test table, control enclosure on the fridge).')
finish(__file__, port('Outstanding Design Items', body, lead=lead, foot=foot))
