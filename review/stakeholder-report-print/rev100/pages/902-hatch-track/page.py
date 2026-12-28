import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
s = Lad(960, 246); P = 100; Y = [28, 76, 124, 172, 0, 220]
s.row(Y[0], 'Safety relay SR1', '24 V, two channels', [('OPEN-A', 'contact 1, ch 1', 1), ('OPEN-B', 'contact 1, ch 2', 1)], ('SR1 in', 64, 'coil'), pitch=P, x0=122)
s.row(Y[1], 'Coils K4a, K4b', '24 V of hatch 1', [('SR1', 'contacts 1, 2', 1), ('SR2', 'contacts 1, 2', 1), ('close request', 'W2 *', 1)], ('K4a, K4b', 76, 'coil'), pitch=P, x0=122)
s.row(Y[2], 'Wellness loop', '15 V DCC, both rails', [('K4a', 'contacts 1, 2', 1), ('K4b', 'contacts 1, 2', 1)], ('rails live', 86, 'box'), pitch=P, x0=122)
s.row(Y[3], 'Track stop SR-T', 'two channels', [('K4a, K4b', 'contact 3 each', 1), ('K-V1, K-V2', '15 V present', 1), ('stop buttons', 'EST, master', 1)], ('SR-T in', 64, 'coil'), pitch=P, x0=122)
# all track (K-T1, K-T2 from SR-T): in the proof table
s.row(Y[5], 'Motor feed enable', 'requirement W3 *', [('K4a, K4b', 'rest contacts', 0), ('SR-T', 'rest contact', 0), ('t_w 1.5 s', 'fixed delay', 0), ('curtains, edge', 'clear', 1), ('close timer', 'not run out', 1)], ('motor may step', 112, 'box'), pitch=P, x0=122)
s.note(690, 8, ['One pair for both hatches', 'K4a, K4b are fed through SR1 and SR2', 'in series: either hatch not proven', 'open drops both; loop and all track dead.'])
s.note(690, 72, ['Start of SR1 (SR2 the same)', 'RESET 1, press and release, with OPEN-A,', 'OPEN-B closed and K4a, K4b at rest.'])
s.note(690, 120, ['Contacts of each K4 (G7SA-3A3B)', '2 working: rails. 1 working: SR-T.', '3 rest: SR1 start, SR2 start, spare.'])
s.note(690, 168, ['Why one pair and all track', 'A dead section each side: 1.99 m,', '2.25 m with keep-alive. No room.'])
heads = ['', 'Open, trains run', 'Close request', '1.5 s after track dead', 'Shut, CLOSED made', 'OPEN, stop or no power', 'RESET 1, then RESET T']
rows = [('OPEN-A, OPEN-B', 'closed', 'closed', 'open: panel leaves', 'open', 'closed when fully back', 'closed'),
        ('SR1; K4a, K4b', 'in; in', 'in; out', 'out; out', 'out; out', 'out; out', 'in; in'),
        ('Loop rails', 'live', 'dead; time not known *', 'dead', 'dead', 'dead', 'dead until power on, after RESET T'),
        ('SR-T; all track', 'in; on', 'out; off, under 0.2 s', 'out; off', 'out; off', 'out; off', 'in; starts STOPPED, outputs off'),
        ('Motor feed', 'no supply', 'waits t_w', 'steps, 50 mm/s max', 'driver off', 'no supply', 'no supply')]
proof = [
    ('Panel fully back, hatch n', 'OPEN-A contact 1, OPEN-B contact 1: separate switches and actuators', 'W31, 4 x 22 AWG, 24 V', 'SR n ch 1, ch 2', 'one stuck: the other drops SR n; found at the next closing'),
    ('Both hatches proven open', 'SR1 contacts 1, 2 in series with SR2 contacts 1, 2', 'W33, 20 AWG', 'K4a, K4b coils', 'a K4 welded: the other cuts the loop; resets refused'),
    ('Hatches open, to SR-T', 'ch 1: SR-M 3, K4a.3, K-V1.1, K-V2.1, EST.1 in series; ch 2: <span style="white-space:nowrap">SR-M 4</span>, K4b.3, K-V1.2, K-V2.2, EST.2', 'W89a, W89b, 22 AWG', 'SR-T ch 1, ch 2', 'SR-T drops: K-T1, K-T2 cut station and booster 15 V'),
    ('SR n may start', 'RESET n (1 NO) in series with K4a, K4b rest contacts', 'W36, 2 x 22 AWG, 24 V', 'SR n start', 'panel not back or a K4 welded: start refused'),
    ('Track proven dead', 'rest contacts of K4a, K4b and SR-T', 'not designed (W3) *', 'motor feed enable', 'no enable after 1.5 s: the panel does not move'),
    ('Panel shut', 'CLOSED (1 contact), made only on the hard stop', 'W35, 24 AWG, 5 V', 'node D28 (copy only)', 'close timer: how it reads CLOSED not known *'),
    ('Stop pressed, both poles', 'optos 1, 2 on the poles; opto 3: supply present', 'W32, 24 AWG', 'node D23, D24, D22', 'counted only if 3 stays lit while 1, 2 go dark'),
    ('Track off, station and booster', 'K-T1, K-T2 in series in the 15 V, coils from SR-T', 'W82, W83, 16 AWG', 'station, booster', 'all track dead in under 0.2 s')]
body = (f'<div style="margin:0 0 2px">Status: {st("proposed")} coordinator&rsquo;s design; owners to agree. Drawn with both hatches open, trains running; green has voltage.</div>'
        + s.html() + f'<div>{table(heads, rows, (104, 100, 150, 130, 124, 140, None))}</div>'
        + f'<h2 style="margin-top:1px">What proves each state, in which wire <span>(wiring decides; the node reads copies on D30, D31, D4 and cannot feed motor or track)</span></h2>'
        + table(['State', 'Proven by', 'Wire', 'Read by', 'If not proven, or on a fault'], proof, (158, 300, 134, 128, None)))
foot = ('* W2 close request, W3 motor feed enable: requirements of the hatch design, circuits not designed. Loop rails dead 0.03 s after a hatch stop or the panel leaving OPEN (safety relay 20 ms, K4 10 ms; estimate); from a close request not known (coordinator). Close timer 6.6 s, 10.4 s: circuit not designed (coordinator). Trip current 2.0 or 3.0 A not settled. Times are design allowances. '
        'Sources: lift and hatch design and stop design of 25 December (proposed); hatch design revision 10 of 27 December; hatch review of 25 December.')
finish(__file__, land('Wall Hatch: Track Interlock', body, foot=foot))
