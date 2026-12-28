import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
s = Lad(960, 318); P = 100; Y = [30, 82, 134, 186, 238, 290]
s.row(Y[0], 'Safety relay SR1', '24 V, two channels', [('OPEN-A', 'contact 1, ch 1', 1), ('OPEN-B', 'contact 1, ch 2', 1)], ('SR1 in', 64, 'coil'), pitch=P, x0=122)
s.row(Y[1], 'Coils K4a, K4b', '24 V of hatch 1', [('SR1', 'contacts 1, 2', 1), ('SR2', 'contacts 1, 2', 1), ('close request', 'W2 *', 1)], ('K4a, K4b', 76, 'coil'), pitch=P, x0=122)
s.row(Y[2], 'Wellness loop', '15 V DCC, both rails', [('K4a', 'contacts 1, 2', 1), ('K4b', 'contacts 1, 2', 1)], ('rails live', 86, 'box'), pitch=P, x0=122)
s.row(Y[3], 'Track stop SR-T', 'two channels', [('K4a, K4b', 'contact 3 each', 1), ('K-V1, K-V2', '15 V present', 1), ('stop buttons', 'EST, master', 1)], ('SR-T in', 64, 'coil'), pitch=P, x0=122)
s.row(Y[4], 'All track', 'station, booster', [('K-T1', 'coil from SR-T', 1), ('K-T2', 'coil from SR-T', 1)], ('all track on', 98, 'box'), pitch=P, x0=122)
s.row(Y[5], 'Motor feed enable', 'requirement W3 *', [('K4a, K4b', 'rest contacts', 0), ('SR-T', 'rest contact', 0), ('t_w 1.5 s', 'fixed delay', 0), ('curtains, edge', 'clear', 1), ('close timer', 'not run out', 1)], ('motor may step', 112, 'box'), pitch=P, x0=122)
s.note(690, 14, ['One pair for both hatches', 'K4a, K4b are fed through SR1 and SR2', 'in series: either hatch not proven', 'open drops both; loop and all track dead.'])
s.note(690, 90, ['Start of SR1 (SR2 the same)', 'RESET 1, press and release, with OPEN-A,', 'OPEN-B closed and K4a, K4b at rest.'])
s.note(690, 152, ['Contacts of each K4 (G7SA-3A3B)', '2 working: rails. 1 working: SR-T.', '3 rest: SR1 start, SR2 start, spare.'])
s.note(690, 214, ['Times', 'Rails dead 0.03 s after the K4 drop;', 'all track dead in under 0.2 s.'])
heads = ['', 'Open, trains run', 'Close request', '1.5 s after track dead', 'Shut, CLOSED made', 'OPEN, stop or no power', 'RESET 1, then RESET T']
rows = [('OPEN-A, OPEN-B', 'closed', 'closed', 'open: panel leaves', 'open', 'closed when fully back', 'closed'),
        ('SR1; K4a, K4b', 'in; in', 'in; out', 'out; out', 'out; out', 'out; out', 'in; in'),
        ('Loop rails', 'live', 'dead in 0.03 s', 'dead', 'dead', 'dead', 'dead until power on, after RESET T'),
        ('SR-T; all track', 'in; on', 'out; off, under 0.2 s', 'out; off', 'out; off', 'out; off', 'in; starts STOPPED, outputs off'),
        ('Motor feed', 'no supply', 'waits t_w', 'steps, 50 mm/s max', 'driver off', 'no supply', 'no supply')]
left = [('<span class="rd">K4a or K4b welded:</span>', 'the other cuts the loop and its SR-T channel; RESET 1, 2 and T refused.'),
        ('<span class="rd">One OPEN switch stuck or shorted:</span>', 'the other drops the SR; found at the next closing, or monthly by an operator.'),
        ('<span class="rd">Hatch 1&rsquo;s 24 V lost:</span>', 'K4a and K4b lose their feed: all track dead.'),
        ('<span class="rd">RESET with a speed still stored:</span>', 'command station off by wire until RESET T, then STOPPED. Not verified.')]
right = [('Why one pair and all track:', 'a dead section each side of a hatch would be 1.99 m, 2.25 m with 3 s keep-alive (FREIGHT-01): no room for it.'),
         ('Voltage drop:', '8 contacts to A and B (4 K4, 4 K-R); wires 0.252 ohm. Allowed per contact 0.010 ohm at 3.0 A, 0.031 ohm at 2.0 A; maker&rsquo;s limit 0.1 ohm. Coordinator advice: 2.0 A trip, measure each contact.'),
         ('Dead rails:', 'detectors read them empty (handled for the hatches). Keep-alive locomotives barred until their run-on is measured.')]
ub = lambda q: ul([f'<b>{a}</b> {b}' for a, b in q])
body = (f'<div style="margin:0 0 3px">Status: {st("proposed")} coordinator&rsquo;s design; owners to agree. Drawn with both hatches open, trains running; green has voltage.</div>'
        + s.html() + f'<div style="margin-top:2px">{table(heads, rows, (104, 104, 120, 132, 104, 140, None))}</div>'
        + f'<div class="row" style="margin-top:6px;gap:26px"><div style="flex:1">{ub(left)}</div><div style="flex:1">{ub(right)}</div></div>')
foot = ('* Close request (W2), motor feed enable (W3): requirements of the hatch design, circuits not designed. Trip current 2.0 or 3.0 A: not settled. Times are design allowances, not measured. '
        'Sources: lift and hatch design and stop design of 25 December (proposed); hatch design revision 10 of 27 December (W2, W3); hatch review of 25 December.')
finish(__file__, land('Wall Hatch: Track Interlock', body, foot=foot))
