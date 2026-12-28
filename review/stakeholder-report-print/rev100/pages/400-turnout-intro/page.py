import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Chapter opening page: scope, hazards and mitigations, control loop, terms, limits. Facts: sources.md.
scope = ul(['<b>Turnout:</b> Peco code 100 Electrofrog, SL-E88 (right) and SL-E89 (left). ' + st('bought'),
            '<b>Test oval:</b> four turnouts T1 to T4, laid; four servos fitted on top of the board, wires not connected. No hut exists.',
            '<b>Full size:</b> 6, 12 and 16 turnouts laid in Phases 1, 2 and 3; 2, 8 and 16 in use (estimates).',
            '<b>Points:</b> held at each end by the Peco over-centre spring; the servo is powered only during a move.',
            '<b>One hut per turnout:</b> a controller beside its turnout checks, moves, proves and reports. Commands start only in EX-RAIL on the command station.'])
hz = table(['Hazard', 'Cause', 'Mitigation in the design', 'Status'], [
    ('Points stop part way; next train derails', 'link unhooked, debris, servo stalled', 'two microswitches prove each end; lined only when proven and fresh', st('designed')),
    ('Points move under a train', 'late or wrong command', 'three IR beams, occupancy detector, hold in the hut, move lock in EX-RAIL', st('designed')),
    ('Frog on the wrong rail; the track output trips', 'frog left on the old rail', 'K-RT follows the contacts in hardware; K-FE keeps the frog dead in a move', st('designed')),
    ('Controller hangs', 'program fault, low voltage', 'keep-alive relay drops servo, lamps and frog in about 100 ms; dark signal = Stop', st('designed')),
    ('Train enters from the leg not set', 'route not lined', 'train moves only after a positive lined confirmation', st('designed'))],
    (178, 150, 290, None))
s = S(720, 92)
X = [(0, 104, ['EX-RAIL', 'command station']), (116, 80, ['DCC on', 'the rails']), (208, 96, ['turnout hut', 'checks, moves'], BL), (316, 102, ['microswitches', 'prove the end']), (430, 84, ['CAN', 'state frame']), (526, 84, ['R.O.N.A.L.D.', 'lined latch']), (622, 98, ['EX-RAIL', 'releases train'])]
s.t(0, 12, 'Control loop of one move', 12.5, INK, 600); chain(s, 22, 40, X)
s.p('M671 62V84H52V66', GR, 1.2, dash='4 3', ex='marker-end="url(#m6c6d6f)"'); s.t(360, 80, 'next command only from EX-RAIL; no hut and no R.O.N.A.L.D. service throws a turnout', 12, GR, 400, 'middle')
terms = table(None, [
    ('DCC', 'track power and commands on the same two rails, 15 V'), ('EX-RAIL', 'automation script running in the command station (CSB1)'),
    ('CAN', 'one shared data cable from hut to hut and to the main computer; reports only'), ('Relay', 'switch with contacts moved by a coil'),
    ('Keep-alive', 'timer relay that opens unless the program pulses it'), ('Lined latch', 'flag in EX-RAIL that R.O.N.A.L.D. sets when the route is proven'), ('R.O.N.A.L.D.', 'the central control system (main computer, hut 0, network); it plans routes and reads the hut reports'),
    ('Frog', 'rail crossing of the turnout; on an Electrofrog it is live and fed with the polarity of the route')], (92, None))
lim = ul(['<b>Blind spot:</b> the three beams are about 55 mm plus the turnout length plus 55 mm apart (estimate; beam positions set on the bench, turnout length not read); a short vehicle drawing no current there is seen by nothing.',
          '<b>Hut:</b> 48 mm wide to fit beside a single track; not constructed, fit not verified.',
          '<b>Triangle and wye:</b> each changes the direction of travel of a train, so that track needs a section that swaps polarity; not designed.',
          '<b>Spring and switches:</b> whether the Peco spring holds the blade against each microswitch at both ends is not tested; spring force and switch operating force not known.'])
body = (f'<h2>Scope</h2>{scope}<h2>Hazards and Mitigation</h2>{hz}<div style="margin-top:8px">{s.html()}</div>'
        f'<h2>Terms Used in This Chapter</h2>{terms}<h2>Known Limits</h2>{lim}')
finish(__file__, port('Turnout Assembly', body,
    foot='Status: turnouts and servos on the test oval; servos not connected; every other part on paper. Hut details come from the test-oval system draft, marked do not build.<br>Sources: host decisions of 20 to 25 December; test-oval system draft of 24 December; purchase record.'))
