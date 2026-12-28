import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', c=BL): s.p(pts(p), c, 1.3, dash=dash, ex=f'marker-end="url(#m{c[1:]})"')
s = S(720, 168)
src = [(0, 'Tap socket', 'copy of every line the lap, drive and guardian send'), (42, 'Kernel USB monitor', 'command station traffic, whoever has the port'),
       (84, 'mega_feed', 'every line from hut 0'), (126, 'Files', 'stop states (nothing writes them yet), orders')]
for y, a, b2 in src:
    s.r(0, y, 270, 36, '#fff', GR, 1.3); s.t(8, y+15, a, 12.5, INK, 600, 'start', 0); s.t(8, y+30, b2, 12, GR, 400, 'start', 0)
    lg(s, [(270, y+18), (318, y+18), (340, 84)], '4 3', GR)
s.r(342, 44, 170, 80, BLF, BL, 1.6); s.t(427, 72, 'KITT LINK', 13.5, INK, 600, 'middle', 0); s.t(427, 90, 'view only; opens no', 12, GR, 400, 'middle', 0); s.t(427, 104, 'serial port', 12, GR, 400, 'middle', 0)
s.r(560, 10, 160, 58, '#fff', GR, 1.3); s.t(568, 32, 'to a board: nothing', 12.5, RD, 600, 'start', 0); s.t(568, 48, 'no command changes', 12, GR, 400, 'start', 0); s.t(568, 60, 'power or motion', 12, GR, 400, 'start', 0)
s.r(560, 82, 160, 72, '#fff', GR, 1.3); s.t(568, 100, 'to other programs', 12.5, INK, 600, 'start', 0)
for i, l in enumerate(['MUTE: asks a running', 'lap to mute sound;', 'Test & routes starts the lap']): s.t(568, 116+13*i, l, 12, GR, 400, 'start', 0)
lg(s, [(512, 108), (558, 118)])
s.p('M512 60L558 40', RD, 1.4, dash='4 3')
b = [ul(['<b>Not a safety device:</b> it shows what was last seen on a link, which can be stale or missing. Never used to decide that track power is off.']), s.html()]
b.append('<h2>Tabs</h2>')
b.append(table(['Tab', 'Shows', 'Who'], [
    ('Monitor', 'track plan recoloured live, locos, blocks and turnouts, the two link panes', 'everyone'),
    ('Alarms', 'stop panel: why, where, first step, who was called; Acknowledge resets nothing', 'everyone'),
    ('Sensors, System', 'every sensor with readings; the system drawing of power and logic (a draft)', 'everyone'),
    ('Schedule, Statistics', 'timed and automatic jobs; beers, deliveries, leaderboards', 'everyone'),
    ('Orders', 'order beer (1 to 24), live beer queue, cancel', 'everyone'),
    ('Run mode', 'commissioning only, a person at every run; normal mode LOCKED; nothing can be pressed', 'everyone'),
    ('Console', 'a few KITT commands; not a shell; admin and developer mode are entered here', 'everyone'),
    ('Users & totals, Roster', 'users, totals, backups; the four locos and priorities', 'admin'),
    ('Test & routes, cirKITT Designer', 'routes and the supervised lap; pin-level wiring and checks', 'developer')], (166, 448, None)))
m = S(720, 112)
bx(m, 0, 0, 150, 50, ['Normal', 'everyone at the Pi'])
bx(m, 270, 0, 190, 50, ['Admin', 'runs KITT; bypasses nothing'], BL)
bx(m, 560, 0, 160, 50, ['Developer', 'admin plus switches'], BL)
m.ar(150, 25, 268, 25, BL, 1.4); m.t(209, 19, '"admin" + Pi password', 12, BL, 400, 'middle')
m.ar(460, 25, 558, 25, BL, 1.4); m.t(509, 19, '"dev" + password', 12, BL, 400, 'middle')
m.t(2, 70, 'Admin: re-locks after 15 min idle. Developer: 10 min idle, 60 min limit; every switch on at entry, each flip logged, all back on at exit.', 12, GR)
m.t(2, 86, 'Password checked by the Pi (sudo group); 3 wrong: locked 60 s. Any remote session (SSH, screen sharing): view only in every mode.', 12, GR)
m.t(2, 104, 'Not settled: the permission document lets "dev" be typed in normal mode too; the safety rules say developer mode only from admin.', 12, RD)
b.append('<h2>Permission Modes</h2>' + m.html())
b.append(ul(['<b>Never bypassed in any mode:</b> hardware stop, stop sequence, power-off on a fault, 2 s deadman, audit, raw-command lists, nothing automatic on UNKNOWN, one owner of the command station port.',
             '<b>Not a security boundary:</b> the Pi login is. Driving into an occupied block and throwing without the foul check are refused in every mode.',
             '<b>Occupancy:</b> every block shows UNKNOWN until a live report. With no proof yet that a track output is live, a block not reported occupied shows UNKNOWN.']))
foot = 'Status: merged on main with tests; not run on the replacement Pi. Sources: link monitor, permission modes and safety rules documents on main; host decisions on remote sessions and modes.'
b.append('<h2>Stop States and Blind Spots</h2>')
b.append(ul(['<b>Run mode reads stop circuits</b> A, B, H1, H2, T and M from a file: closed = ready; open = pressed or broken wire; anything else = not known. A reading counts for 5 s. Nothing writes the file yet.',
             '<b>Cannot show:</b> traffic while no tapped program has the command station port open (between laps a restart or a short is not seen); hut 0 while mega_feed is not running; the real signal lamps; occupancy of blocks without a detector.']))
finish(__file__, port('KITT LINK Operator Screen', ''.join(b), foot=foot))
