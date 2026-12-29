import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', c=BL): s.p(pts(p), c, 1.3, dash=dash, ex=f'marker-end="url(#m{c[1:]})"')

# data flow and what the screen may do
s = S(720, 190)
src = [(20, 'Tap socket', 'every line the lap, drive and guardian send'), (56, 'Kernel USB monitor', 'command station traffic, whoever has the port'),
       (92, 'mega_feed', 'every line from hut 0'), (128, 'Files', 'stop states (nothing writes them yet), orders')]
for y, a, b2 in src:
    s.r(0, y, 262, 32, '#fff', GR, 1.3); s.t(8, y+14, a, 12.5, INK, 600, 'start', 0); s.t(8, y+27, b2, 12, GR, 400, 'start', 0)
    lg(s, [(262, y+16), (300, y+16), (318, 91)], '4 3', GR)
s.r(320, 56, 130, 70, BLF, BL, 1.6); s.t(385, 82, 'KITT LINK', 13.5, INK, 600, 'middle', 0); s.t(385, 100, 'view only today;', 12, GR, 400, 'middle', 0); s.t(385, 114, 'opens no serial port', 12, GR, 400, 'middle', 0)
for y, c, hd, ls, dash in [(0, GN, 'Today', ['orders; MUTE of a running lap;', 'Test &amp; routes starts the supervised', 'lap as its own program (developer mode);', 'KITT LINK itself sends nothing to a board'], ''),
        (83, BL, 'Not barred, not designed yet', ['moving a train on its own;', 'moving a turnout'], '4 3'),
        (138, RD, 'Never', ['replaces an emergency stop;', 'proves that track power is off'], '')]:
    hh = 24 + 14*len(ls); s.r(482, y, 238, hh, '#fff', c, 1.3, 0, dash); s.t(490, y+16, hd, 12.5, c, 600, 'start', 0)
    for i, l in enumerate(ls): s.t(490, y+31+14*i, l, 12, GR, 400, 'start', 0)
    lg(s, [(450, 91), (480, y+hh/2)])
b = [ul(['<b>Not a safety device:</b> it shows what was last seen on a link, which can be stale or missing.']), s.html()]

# orders panel, redrawn from the program
o = S(720, 150)
o.r(0, 0, 720, 150, '#fff', GR, 1.2); o.t(8, 16, 'ORDERS', 12.5, INK, 600, 'start', 0); o.t(66, 16, 'beer orders and the live queue, for everyone', 12, GR, 400, 'start', 0)
o.r(8, 24, 196, 52, '#fff', LG, 1); o.t(14, 38, 'WHERE TO', 12, INK, 600, 'start', 0)
o.r(16, 44, 132, 24, GYF, GR, 1, 3); o.t(82, 60, 'B · not built yet', 12, INK, 400, 'middle', 0)
o.r(212, 24, 500, 52, '#fff', LG, 1); o.t(218, 38, 'ORDER BEER', 12, INK, 600, 'start', 0); o.t(296, 38, 'a saved name, or add a new one; 1 to 24 beers per order', 12, GR, 400, 'start', 0)
o.t(220, 62, 'Name', 12, INK, 400, 'start', 0); o.r(256, 46, 190, 24, '#fff', GR, 1, 3); o.t(264, 62, 'name', 12, GR, 400, 'start', 0)
o.t(460, 62, 'Beers', 12, INK, 400, 'start', 0); o.r(496, 46, 70, 24, '#fff', GR, 1, 3); o.t(504, 62, '1     −  +', 12, INK, 400, 'start', 0)
o.r(578, 46, 60, 24, GYF, GR, 1, 3); o.t(608, 62, 'Order', 12, INK, 400, 'middle', 0)
o.r(8, 84, 704, 58, '#fff', LG, 1); o.t(14, 98, 'ORDER CLOCKS', 12, INK, 600, 'start', 0); o.t(108, 98, 'time on the layout since a beer train started on the order', 12, GR, 400, 'start', 0)
o.t(16, 117, '0:19', 13, BL, 600, 'start', 0); o.t(52, 117, 'name', 12, INK, 400, 'start', 0); o.t(92, 117, 'order 1', 12, GR, 400, 'start', 0); o.t(144, 117, 'to B', 12, GR, 400, 'start', 0)
o.t(16, 134, '--:--', 13, GR, 600, 'start', 0); o.t(52, 134, 'name', 12, INK, 400, 'start', 0); o.t(92, 134, 'order 2', 12, GR, 400, 'start', 0); o.t(144, 134, 'to B', 12, GR, 400, 'start', 0)
o.r(636, 104, 66, 18, GYF, GR, 1, 3); o.t(669, 117, 'Cancel…', 12, INK, 400, 'middle', 0)
o.t(212, 117, 'special guests first, then first come, first served', 12, GR, 400, 'start', 0)
b.append('<h2>Orders Panel <span>redrawn from the program on main; "name" stands for a saved name</span></h2>' + o.html())
b.append(ul(['<b>B reads "not built yet":</b> no unloading place is constructed; an order to B waits. Host mark: build it (unloader and wall lift at B).',
             '<b>Cancel:</b> a beer once ordered is still delivered; no can returns to the fridge (host); the program on main is to change to match.',
             '<b>Queue:</b> special guests go ahead of every open order, never ahead of a started one; one order at a time (one fridge, one lift). <b>Orders for a later time</b> (scope added by the host): 15 min steps; not designed.']))

b.append('<div style="margin-top:2px"></div>'); b.append(table(['Tab', 'Shows', 'Who'], [
    ('Monitor', 'track plan recoloured live: locos, blocks, turnouts; the two link panes', 'everyone'),
    ('Alarms', 'what stopped, why, since when; Acknowledge records it was seen, resets nothing', 'everyone'),
    ('Sensors, System, Schedule, Statistics', 'readings; the system drawing (a draft); timed jobs; beers and deliveries', 'everyone'),
    ('Orders, Run mode, Console', 'the panel above; commissioning only (normal mode locked); KITT commands only', 'everyone'),
    ('Users &amp; totals, Roster', 'users, totals, backups; the four locos and priorities', 'admin'),
    ('Test &amp; routes, cirKITT Designer', 'routes and the supervised lap; pin-level wiring and checks', 'developer')], (200, 446, None)))
b.append('<p style="font-size:12px;color:#6c6d6f;margin:-2px 0 4px">Why it matters: watching and ordering need no password; users, roster, routes and the lap need admin or developer mode.</p>')
m = S(720, 115)
bx(m, 0, 0, 150, 42, ['Normal', 'everyone at the Pi'])
bx(m, 270, 0, 190, 42, ['Admin', 'runs KITT; bypasses nothing'], BL)
bx(m, 560, 0, 160, 42, ['Developer', 'admin plus Test &amp; routes'], BL)
m.ar(150, 21, 268, 21, BL, 1.4); m.t(209, 15, '"admin" + Pi password', 12, BL, 400, 'middle')
m.ar(460, 21, 558, 21, BL, 1.4); m.t(509, 15, '"dev" + password', 12, BL, 400, 'middle')
m.t(2, 60, 'Admin re-locks after 15 min idle; developer 10 min idle, 60 min limit. Any remote session: view only.', 12, GR)
m.t(2, 77, 'Developer safeguard switches: designed, not built; each starts on and goes back on at exit.', 12, GR)
m.t(2, 94, 'Driving into an occupied block and throwing without the foul check: refused in every mode today.', 12, GR)
m.t(2, 111, 'Not settled: the permission document lets "dev" be typed in normal mode; the safety rules say developer mode only from admin.', 12, RD)
b.append('<h2>Permission Modes</h2>' + m.html())
b.append(ul(['<b>Never bypassed in any mode:</b> hardware stop, stop sequence, power-off on a fault, 2 s deadman, audit, nothing automatic on UNKNOWN, one owner of the command station port. The modes are not a security boundary; the Pi login is.',
             '<b>Cannot show:</b> traffic while no tapped program has the command station port open; hut 0 while mega_feed is not running; the real signal lamps; blocks without a detector, which show UNKNOWN.']))
foot = 'Status: merged on main with tests; not run on the replacement Pi. Sources: link monitor, permission modes and safety rules on main; host marks of 27 December.'
finish(__file__, port('KITT LINK Operator Screen', ''.join(b), foot=foot))
