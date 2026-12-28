import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', c=BL): s.p(pts(p), c, 1.3, dash=dash, ex=f'marker-end="url(#m{c[1:]})"')
TAG = {'m': (GN, 'MERGED'), 'd': (BL, 'DESIGN'), 'w': (GR, 'TO WRITE')}
def pg(s, x, y, w, head, lines, tag, word=None):
    c, t = TAG[tag]; h = 36 + 14*len(lines); s.r(x, y, w, h, '#fff', c, 1.5, 0, '4 3' if tag == 'w' else '')
    s.t(x+7, y+15, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x+7, y+29+14*i, l, 12, GR, 400, 'start', 0)
    s.t(x+7, y+29+14*len(lines), word or t, 12, c, 600, 'start', 0)
    return y + h

s = S(960, 388)
s.r(0, 0, 596, 387, BG, 'none'); s.t(10, 17, 'On the main computer (Raspberry Pi 5), part of R.O.N.A.L.D.: Python standard library only', 13.5, INK, 600)
# operator side
pg(s, 10, 26, 186, 'KITT LINK', ['operator screen; view only'], 'm')
pg(s, 10, 82, 186, 'Throttle window', ['STOP, EMERGENCY STOP: never', 'locked; in dry run they send', 'nothing: cut track power by hand'], 'm', 'MERGED; DRY RUN')
pg(s, 10, 166, 186, 'Occupancy engine', ['unknown counts occupied'], 'm')
pg(s, 10, 222, 186, 'Orders service', ['queue; SQLite orders.db'], 'm')
# live senders
pg(s, 206, 26, 186, 'Supervised lap', ['test track; a person types'], 'm', 'MERGED; LIVE REFUSED')
pg(s, 206, 88, 186, 'Supervised drive, guardian', ['guardian stops a dead drive'], 'm', 'MERGED; LIVE REFUSED')
pg(s, 206, 150, 186, 'prog_reader', ['a person types YES per read'], 'm')
pg(s, 206, 212, 186, 'mega_feed', ['sole owner of the hut 0 port'], 'm')
# planning chain
pg(s, 402, 26, 184, '1 traffic_planner', ['plans all trains ahead'], 'm', 'MERGED; DRY RUN')
pg(s, 402, 104, 184, '2 right_of_way', ['may this train enter'], 'm')
pg(s, 402, 182, 184, '3 dispatcher', ['releases one command'], 'm', 'MERGED; DRY RUN')
lg(s, [(494, 76), (494, 102)]); s.t(500, 94, 'asks per block', 12, BL)
s.p('M494 154L494 180', RD, 1.6, dash='4 3'); s.t(500, 172, 'not connected', 12, RD, 600)
# lower row
pg(s, 10, 276, 382, 'Scaffolds: train orchestrator, sensor gateway, load cell, dashboard', ['MQTT topic names only; the real links are sockets and serial'], 'm', 'MERGED; NO MQTT CLIENT')
pg(s, 10, 334, 382, 'Central control programs: broker with "Pi alive" sender,', ['CAN reader, station bus service (test-oval draft)'], 'w')
pg(s, 402, 244, 184, 'Gates on every live run', ['dispatcher: armed serial', 'transport, store and a yes', 'typed for each serve; only', 'START, Q and S commands', 'lap, drive: a person types', 'CHECKED, ON, GO; only ON', 'powers the main track'], 'm', '')
# right column
y = pg(s, 616, 0, 344, 'On the command station (EX-CSB1), replacement ordered', ['CommandStation-EX; EX-RAIL routes 1, 2, 3, 101,', 'sequence 201; Wi-Fi and Ethernet off; not built:', '"Pi alive" expiry, latch that expires on its own'], 'm', 'MERGED; NOT FLASHED')
y = pg(s, 616, y+8, 344, 'On hut 0 (Mega in the control enclosure), part of R.O.N.A.L.D.', ['kitt_mega 2: lamp, temperature bar; AVR watchdog', '2 s in an open change, bench test first'], 'm', 'MERGED; NOT FLASHED; WATCHDOG NOT MERGED')
y = pg(s, 616, y+8, 344, 'On each turnout hut (Mega)', ['moves and confirms its turnouts; no hut exists'], 'w')
y = pg(s, 616, y+8, 344, 'On each lift and fridge board (Rev H)', ['Pi heartbeat, latched STOP, no motion at power-up', 'until RESET: required; final firmware not started'], 'd', 'DESIGN; PI SERVICE NOT WRITTEN')
y = pg(s, 616, y+8, 344, 'BOS-1 order station', ['text lines, 9600 8N1; heartbeat every 1 s'], 'd', 'PROTOCOL DESIGNED')
lg(s, [(586, 210), (614, 50)])
for i, k in enumerate('mdw'):
    c, t = TAG[k]; s.r(616 + i*100, 346, 18, 12, '#fff', c, 1.5, 0, '4 3' if k == 'w' else ''); s.t(640 + i*100, 357, t.lower(), 12)
s.t(616, 374, 'Merged: on main, with unit tests or simulation;', 12, GR); s.t(616, 388, 'not run on hardware since the fault.', 12, GR)
h = s.html()
g = table(['Not written yet', 'Waits for', 'Why it matters', 'Finds out'], [
    ('Turnout hut program', 'hut hardware drawn and bench-built; bench check of the DCC library loop (two track inputs, three serial ports, 5 ms); latch ids; firmware of the replacement command station', 'no turnout is moved or confirmed, and the planner lets no train over an unconfirmed turnout', 'hut designer; latch ids: coordinator, then host; firmware: host, on arrival'),
    ('Lift and fridge board firmware', 'final firmware not started; its stop approved and merged before any Rev H motor runs; emergency stop finished; cooling not chosen', 'no can moves; the Orders tab keeps every order "queued: delivery not built yet"', 'lift designer'),
    ('Central control programs on the Pi', 'station bus medium and adapter (CAN or RS-485, open); a test-oval definition that passes its review', 'without them R.O.N.A.L.D. sees no hut, detector or machine of the full layout', 'coordinator'),
    ('Planner to dispatcher link', 'its own design and the host\'s approval; a stop point at the end of every block; measured lengths and speed tables', 'until then the planner prints plans and moves nothing', 'coordinator, host'),
    ('"Pi alive" expiry; latch that expires on its own', 'written into the command station, then proven on the bench', 'expiry: required before any Pi-commanded or Pi-held run other than the supervised drive; latch: required before any automated run', 'not known yet: coordinator'),
    ('Stop state writer (stop_status.json)', '"a later program"; stop circuit parts not chosen', 'KITT LINK shows stops from stop buttons, hatches, lifts and the operator call only from this file; nothing writes it today', 'who writes it: not known; coordinator')], (176, 318, 330, None)).replace('<table>', '<table style="font-size:11.2px;line-height:1.12">', 1)
h += '<div style="margin-top:2px">' + g + '</div>'
lead = 'R.O.N.A.L.D. (Railway Operations Network for Automated Lager Delivery): the main computer, hut 0 and the control network they run.'
foot = ('The replacement main computer and command station are ordered (host statement). Network (decided): Wi-Fi client, outbound only; no SSH; no screen sharing; no listener off the Pi (reading to confirm). Dry run: the program decides and logs, and sends nothing. '
        'Sources: main branch; host decisions; fact sheets B, E, H; test-oval draft (proposed).')
finish(__file__, land('Software: What Runs Where', h, lead=lead, foot=foot))
