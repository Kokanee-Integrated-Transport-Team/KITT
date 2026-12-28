import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

sig = table(['Signal', 'Where it stands', 'Form', 'Lights', 'Status'], [
    ('Entry', 'trunk side, before the points', 'high mast, two sets', '6', st('designed')),
    ('Main', 'straight leg, before the clearance point', 'high mast, one set, A plate', '3', st('designed')),
    ('Siding', 'diverging leg, before the clearance point', 'short mast, one set', '3', st('designed'))], (62, 240, 190, 50, None))

# aspect path, sensor to lamp
s = S(720, 116)
chain(s, 4, 70, [(0, 128, ['EX-RAIL', 'command station', 'picks the aspect']),
                 (150, 128, ['DCC packet', 'ASPECT(addr, code)', 'own track output']),
                 (300, 124, ['hut: 6N137', 'to Mega D3,', 'decoded']),
                 (446, 128, ['hut checks', 'may only lower', 'to 439']),
                 (596, 124, ['TBD62083APG', 'sinks the lamp', 'to 0 V'])])
s.t(0, 96, 'Lamp supply: accessory 5 V through K-KA pole 1, held in only while the hut program pulses the keep-alive timer.', 12.5, INK)
s.t(0, 112, 'Program stops: K-KA opens in about 0.1 s, every lamp dark, which reads as 439 Stop.', 12.5, INK)

status = table(['Item', 'State', 'Status'], [
    ('Masts, 16 printed parts per turnout', 'draft CAD, not printed; print bed on Printed Parts', st('designed')),
    ('LEDs, 5 mm, red, yellow, green', 'size decided; model not selected', st('unknown')),
    ('Resistors, one per light in the foot', '470 ohm start value, set on the bench', st('proposed')),
    ('Hut controller, drivers, keep-alive relay', 'on the test oval parts list; none in hand', st('designed')),
    ('Command station', 'ordered', st('bought')),
    ('Signal design document', 'still shows three sets on every mast; rewrite needed', st('designed')),
    ('Aspect reference program (main branch)', 'unit tests only; three sets assumed; change needed', st('designed')),
    ('Hut firmware, aspect loop in EX-RAIL', 'requirements written; code not written', st('designed')),
    ('DCC-EX version on the new command station', '5.2.35 or later needed; installed version not known', st('unknown'))], (250, 330, None))

body = (sig + '<p style="margin:4px 0 0">12 lights per turnout: each signal has only the lights it can show. Two turnouts joined directly have no signal between them. Triangles, wye and kitchen beer sidings: same rules, on their own page (proposed).</p>'
        + '<h2>Rules</h2>' + ul(['<b>CROR</b>, Canadian Rail Operating Rules, Transport Canada version of January 28, 2025.',
                                  '<b>Aspects used:</b> 405 Clear, 409 Clear to Slow, 411 Clear to Stop, 431 Slow to Clear, 435 Slow to Stop, 438 Take or Leave Siding, 439 Stop.',
                                  '<b>Wholly dark</b> signal reads as 439 (CROR 27(a)).'])
        + '<h2>What the Signals Govern</h2>' + ul(['<b>Automated trains and hand drivers</b> obey the signals (host decision).',
                                                    '<b>Not the control logic:</b> a stopped R.O.N.A.L.D. (the central control system) must stop every train whether the signals are lit or not.',
                                                    '<b>Hand driving while signals are lit:</b> only from the R.O.N.A.L.D. throttle, which refuses a speed above the block&rsquo;s cap.'])
        + '<h2>Aspect Path</h2>' + s.html()
        + ul(['<b>EX-RAIL</b> (the command station script) is the only source of a proceed aspect; R.O.N.A.L.D. and KITT LINK send none.',
              '<b>The hut shows 439</b> when no fresh aspect has arrived, its track output has no valid DCC packets, a turnout light beam reads fouled before the signal clears, the points are not proven, or the code is unknown.',
              '<b>Beam broken by the train</b> holding the route: it keeps its permission; points not proven still stop it (host, 24 December).',
              '<b>Speed family only:</b> the hut cannot tell 405 from 409 or 411; a wrong code of the same speed passes. Each signal and route is to be tested once with the real program.',
              '<b>Report:</b> shown aspect and reason to R.O.N.A.L.D. on CAN, one frame; a requirement, firmware not written.'])
        + '<h2>Status <span>(NOT KNOWN: settled before a signal is lit)</span></h2>' + status)
foot = ('Block lights are status lights for people, not signals: see Block Lights. Nothing in this chapter is printed, wired, flashed or powered. '
        'Sources: host decisions of 19 to 25 December; CROR signal design document (open, not approved); test oval system draft (proposed); pin-by-pin hut check; check of the signal paper.')
finish(__file__, port('Turnout Signals', body, foot=foot))
