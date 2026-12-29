import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = Lad(960, 388); P = 100
s.row(24, 'SR-M channel 1', '24 V loop, 0.05 A', [('MS1.1', 'at stop relays', 1), ('ES5.1', 'wellness room', 1), ('MS2.1', 'pressed', 0), ('ES6.1', 'order station', 1)], ('SR-M S11-S12', 104, 'box'), pitch=P)
s.row(80, 'SR-M channel 2', 'W80, 22 AWG, 35 m', [('MS1.2', '', 1), ('ES5.2', '', 1), ('MS2.2', 'pressed', 0), ('ES6.2', '', 1)], ('SR-M S21-S22', 104, 'box'), pitch=P)
s.row(138, 'SR-M start path', 'W86a', [('RESET M', 'press, release', 0), ('K-S1a', 'rest contact', 1), ('K-S1b', 'rest contact', 1), ('K-S2a', 'rest contact', 1), ('K-S2b', 'rest contact', 1)], ('SR-M start', 92, 'box'), pitch=P)
s.row(196, 'SR-T channel 1', '24 V loop, W89a', [('SR-M c3', 'dropped', 0), ('K4a.3', 'hatch relay', 0), ('K-V1.1', '15 V is there', 1), ('K-V2.1', '15 V is there', 1), ('EST.1', 'track stop', 1)], ('SR-T S11-S12', 104, 'box'), pitch=P)
s.row(254, 'SR-T start path', 'W86b', [('RESET T', 'press, release', 0), ('K-T1', 'rest contact', 1), ('K-T2', 'rest contact', 1)], ('SR-T start', 92, 'box'), pitch=P)
s.row(310, '15 V, command st.', 'W82, 3.40 A', [('K-T1', 'pole 1', 0), ('K-T2', 'pole 1', 0)], ('command station: no 15 V', 176, 'box'), pitch=P)
s.row(366, '24 V, group a', 'W84, 4 A fuse', [('K-S1a', 'working contact', 0), ('K-S2a', 'working contact', 0)], ('fridge, loading lift, hatch 1: off', 206, 'box'), pitch=P)
s.note(772, 14, ['Drawn: MS2 pressed', 'All other buttons released.', 'Green has voltage.'])
s.note(772, 76, ['Force-guided relays', 'A welded working contact holds', 'the rest contact on the same', 'bar open. That rest contact is in', 'the start path: no RESET.'])
s.note(772, 188, ['SR-T channel 2, S21-S22', 'SR-M c4, K4b.3, K-V1.2, K-V2.2,', 'EST.2, W89b.'])
s.note(660, 292, ['Booster: second pole of K-T1', 'and of K-T2, W83, 4.15 A.'])
s.note(690, 350, ['Group b: K-S1b, K-S2b feed', 'unloader, wall lift, hatch 2.', 'Hatch fuse: not known.'])
heads = ['', 'Running', 'MS2 pressed', 'MS2 released', 'RESET M', 'RESET 1 and 2', 'RESET T']
rows = [('Master channels', 'closed', 'open, latched', 'closed', 'closed', 'closed', 'closed'),
        ('SR-M; K-S', 'in', 'out', 'out', 'in', 'in', 'in'),
        ('Machines, 24 V', 'fed', 'off; brakes grip in 0.1 s', 'off', 'powered, still', 'powered, still', 'powered, still'),
        ('K4a, K4b', 'in', 'out: hatch 1 24 V cut', 'out', 'out', 'in: both hatches open', 'in'),
        ('SR-T; K-T', 'in', 'out', 'out', 'out', 'out', 'in'),
        ('Track, all outputs', 'live', 'dead in 0.15 to 0.25 s', 'dead', 'dead', 'dead', 'boards start STOPPED, outputs off')]
left = [('Welded contact in K-S or K-T:', 'the second relay in the same line cuts. RESET is refused.'),
        ('One button contact bridged, or its block off:', 'the other channel cuts. RESET is refused after a press.'),
        ('Wire broken, or the two channels shorted together:', 'stop.')]
right = [('RESET held or taped down:', 'refused. The safety relay wants press and release.'),
         ('Not covered: both blocks off, or the button jammed.', 'That button is dead. Only a test press finds it.'),
         ('15 V supply fails and returns:', 'K-V drops SR-T. The track stays dead until RESET T.')]
foot = ('Safety relay (SR): compares two channels, finds a short between them, accepts RESET only after press and release. Times: stop design estimates (bench test ST3). K-S contacts and 4 A fuse: drawn for one 24 V supply per machine; to be revised for the 24 V main (host intent, not designed; coordinator). '
        'Paper design only: relay Omron G7SA proposed; safety relay, buttons, loop supply, optos, K-V, damping parts and clamps not chosen; nothing built or tested. Place of the stop relays and MS1: not known (host decides). Sources: stop design draft of 25 December (proposed).')
h = ladder_page('Stop Chain: Contacts and Relays', s, heads, rows, (112, 64, 160, 96, 104, 140, None), left, right, foot, gap=6)
finish(__file__, h)
