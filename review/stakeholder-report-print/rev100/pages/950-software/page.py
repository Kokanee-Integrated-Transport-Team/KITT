import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', c=BL): s.p(pts(p), c, 1.3, dash=dash, ex=f'marker-end="url(#m{c[1:]})"')
TAG = {'m': (GN, 'MERGED'), 'd': (BL, 'DESIGN'), 'w': (GR, 'TO WRITE')}
def pg(s, x, y, w, h, head, lines, tag, word=None):
    c, t = TAG[tag]; s.r(x, y, w, h, '#fff', c, 1.5, 0, '4 3' if tag == 'w' else '')
    s.t(x+7, y+16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x+7, y+30+14*i, l, 12, GR, 400, 'start', 0)
    s.t(x+7, y+30+14*len(lines), word or t, 12, c, 600, 'start', 0)

s = S(960, 512)
s.r(0, 0, 596, 512, BG, 'none'); s.t(10, 18, 'On the Pi: R.O.N.A.L.D., Python standard library only', 13.5, INK, 600)
# operator
pg(s, 10, 30, 186, 76, 'KITT LINK', ['operator screen, GTK;', 'view only, sends nothing'], 'm')
pg(s, 10, 116, 186, 76, 'Throttle window', ['STOP, EMERGENCY STOP', 'always work'], 'm', 'MERGED; DRY RUN')
pg(s, 10, 202, 186, 62, 'Occupancy engine', ['unknown counts occupied'], 'm')
pg(s, 10, 274, 186, 62, 'Orders service', ['SQLite file orders.db'], 'm')
# live senders
pg(s, 206, 30, 186, 76, 'Supervised lap', ['test track; a person', 'types ON and GO'], 'm', 'MERGED; LIVE REFUSED')
pg(s, 206, 116, 186, 76, 'Supervised drive, guardian', ['guardian runs the stop', 'sequence if the drive dies'], 'm', 'MERGED; LIVE REFUSED')
pg(s, 206, 202, 186, 62, 'prog_reader', ['a person types YES per read'], 'm')
pg(s, 206, 274, 186, 62, 'mega_feed', ['sole owner of the hut 0 port'], 'm')
# planning chain
pg(s, 402, 30, 184, 62, '1 traffic_planner', ['plans all trains; prints'], 'm', 'MERGED; DRY RUN')
pg(s, 402, 116, 184, 62, '2 right_of_way', ['may this train enter'], 'm')
pg(s, 402, 202, 184, 76, '3 dispatcher', ['checks and releases one', 'command at a time'], 'm', 'MERGED; DRY RUN')
lg(s, [(494, 92), (494, 114)]); s.p('M494 178L494 200', RD, 1.6, dash='4 3'); s.t(500, 194, 'not connected', 12, RD, 600)
s.t(500, 108, 'asks per block', 12, BL)
# to write and scaffolds
pg(s, 10, 352, 382, 62, 'Scaffolds: train orchestrator, sensor gateway,', ['load cell monitor, dashboard: MQTT topic names only'], 'm', 'MERGED; NO MQTT CLIENT')
pg(s, 10, 426, 382, 76, 'Central control programs of the test-oval draft', ['broker with "Pi alive" sender, CAN reader,', 'station bus service'], 'w')
pg(s, 402, 352, 184, 150, 'Live gate conditions', ['dispatcher live needs an', 'armed serial transport, a', 'store and a yes typed at', 'its console for each serve', '', 'only START, Q and S', 'commands; others refused'], 'm', '')
# right platforms
pg(s, 616, 0, 344, 104, 'On the command station (EX-CSB1)', ['CommandStation-EX; EX-RAIL: routes 1, 2, 3, 101', 'and sequence 201; Wi-Fi and Ethernet off', 'not built: "Pi alive" expiry, latch that', 'expires on its own, trip latch'], 'm', 'MERGED; NOT FLASHED')
pg(s, 616, 132, 344, 76, 'On hut 0 (Mega)', ['kitt_mega 2: lamp, temperature bar, old', 'detector and tag inputs'], 'm', 'MERGED; NOT FLASHED')
pg(s, 616, 218, 344, 62, 'On hut 0, open change', ['AVR watchdog, 2 s; bench test first'], 'd', 'DESIGN; NOT MERGED')
pg(s, 616, 290, 344, 76, 'On each Rev H board', ['heartbeat from the Pi; STOP latches until', 'RESET; no motion at power-up until RESET'], 'd', 'DESIGN; PI SERVICE NOT WRITTEN')
pg(s, 616, 376, 344, 62, 'BOS-1 order station', ['text lines, 9600 8N1; HB every 1 s'], 'd', 'PROTOCOL DESIGNED')
lg(s, [(586, 236), (614, 60)])
s.t(616, 452, 'Legend', 12.5, INK, 600)
for i, k in enumerate('mdw'):
    c, t = TAG[k]; s.r(616 + i*112, 462, 18, 12, '#fff', c, 1.5, 0, '4 3' if k == 'w' else ''); s.t(640 + i*112, 473, t.lower(), 12)
s.t(616, 494, 'Merged: on main, with unit tests or simulation;', 12, GR); s.t(616, 508, 'not run on hardware since the fault.', 12, GR)
h = s.html()
g = table(['Gate on every live run, built today', 'What it does'], [
    ('Power-on', 'only a person typing ON in that run powers the main track; nothing at login or by a timer'),
    ('CHECKED, ON, GO', 'typed by a person before every lap and drive; nothing pre-typed'),
    ('Clear step before ON', 'with power off, each loco is set to speed 0 forward, then an emergency stop is sent; each last report must read forward emergency stop, else the run ends before ON')], (220, None))
h += '<div style="margin-top:6px">' + g + '</div>'
foot = ('Network (decided): Wi-Fi client, outbound only; no SSH; no screen sharing; reading to confirm: no service accepts a connection from off the Pi. Dry run: the program decides and logs, and sends nothing. '
        'Sources: services, firmware and docs on main (traffic planner, dispatch design, link monitor, throttle, kitt_mega, myAutomation); host decisions; test-oval draft (proposed); fact sheet H.')
finish(__file__, land('Software: What Runs Where', h, foot=foot))
