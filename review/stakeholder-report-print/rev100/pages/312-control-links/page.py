import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', c=BL): s.p(pts(p), c, 1.3, dash=dash, ex=f'marker-end="url(#m{c[1:]})"')
def pg(s, x, y, w, h, head, lines=(), col=GR, dash=''):
    s.r(x, y, w, h, '#fff', col, 1.4, 0, dash); s.t(x+7, y+16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x+7, y+30+14*i, l, 12, GR, 400, 'start', 0)

s = S(960, 262)
s.r(0, 0, 716, 262, BG, 'none')
s.t(8, 214, 'Inside the Pi: programs (boxes),', 12.5, INK, 600); s.t(8, 230, 'Unix sockets and files (grey', 12.5, INK, 600); s.t(8, 246, 'dashed)', 12.5, INK, 600)
pg(s, 10, 30, 178, 46, 'Supervised lap, drive', ['live senders; refused live today'])
pg(s, 10, 130, 178, 46, 'Drive guardian', ['stop sequence if the drive dies'])
pg(s, 262, 130, 150, 46, 'mega_feed', ['sole owner of hut 0 port'])
pg(s, 506, 30, 200, 46, 'KITT LINK window', ['today view only; opens no port'])
pg(s, 262, 206, 150, 46, 'Kernel USB monitor', ['copy of CH340 traffic'])
pg(s, 506, 136, 200, 114, 'Files in services/data', ['read by KITT LINK:', 'estop_status.json, stop_status', '.json: nothing writes them yet', 'last_known.json: never used', 'for a decision'], GR, '4 3')
lg(s, [(188, 46), (504, 46)], '4 3', GR); s.t(346, 40, 'kitt-link.sock: copy of each sent line', 12, GR, 400, 'middle')
lg(s, [(504, 66), (188, 66)], '4 3', GR); s.t(346, 82, 'kitt-lap-control.sock: MUTE', 12, GR, 400, 'middle')
lg(s, [(150, 76), (150, 128)], '4 3', GR); s.t(144, 112, 'port fd, control socket', 12, GR, 400, 'end')
lg(s, [(172, 76), (172, 100), (300, 100), (300, 128)], '4 3', GR); s.t(178, 96, 'lamp socket: 0600, one client', 12, GR)
s.p('M412 229L470 229L470 146', GR, 1.3, dash='4 3'); s.c(470, 146, 2.4, GR, GR, 0)
lg(s, [(412, 146), (470, 146), (470, 112), (540, 112), (540, 78)], '4 3', GR); s.t(418, 224, 'read only', 12, GR)
s.t(418, 194, 'every hut 0 line', 12, GR)
pg(s, 744, 0, 216, 62, 'EX-CSB1 command station', ['/dev/ttyUSB0 today; one owner', 'at a time: flock, TIOCEXCL'], AMD)
pg(s, 744, 70, 216, 62, 'Hut 0 Mega', ['opened by its serial/by-id', 'name only'], GN)
pg(s, 744, 200, 216, 62, 'MQTT', ['topic names only; no client', 'in the services code'], GR, '4 3')
lg(s, [(120, 30), (120, 8), (742, 8)]); s.t(346, 22, 'USB serial, 115200, through isolator 1', 12, BL, 400, 'middle')
lg(s, [(400, 130), (400, 92), (742, 92)]); s.t(640, 106, 'USB serial, 115200, isolator 3', 12, BL, 400, 'middle')
h = s.html()
rows = [('Pi to command station', 'DCC-EX text, 115200 baud', 'drive: link error runs the stop sequence; dispatcher halts. USB pulled during a drive: the loco keeps its last speed until track power is cut (accepted for the test track only)', 'used before the fault; isolator not fitted ' + st('bought')),
        ('"Pi alive" latch on the command station', 'one command every 100 ms on the same link', 'guard loop checks every 500 ms; on expiry all off, every stored speed overwritten: stop in 0.5 to 1.0 s (test-oval draft, at most 0.32 m at 60 scale mph) or about 1.1 s (turnout confirmation design); not settled', 'required before any Pi-commanded run except the supervised drive on the test track; not built ' + st('proposed')),
        ('Pi to hut 0', 'Pi to Mega: one character each; Mega to Pi: lines READY, OCC, TAG and replies', 'lamp to red flashing in 3 s; mega_feed holds letters after 2 s silence, resets the Mega by DTR after 3 s, at most 3 in 60 s', 'ran 11 to 15 December; isolator not fitted ' + st('built')),
        ('Pi to CAN', 'SocketCAN, listen only, 125 kbit/s', 'interface disappears on USB loss; listen-only not restored after a replug; no Pi code reads it yet', st('designed')),
        ('Block occupancy', 'BD20 on turnout Megas, on CAN; Pi sets an expiring "block clear" latch per block', 'Pi offline: every block counts occupied, nothing runs', 'decided; not built ' + st('designed')),
        ('Pi to Rev H, J5', 'heartbeat from the Pi; stop latches until RESET', 'required: the lift stops by itself on a missed heartbeat; unloader safe state: plates open, can lowered', st('designed')),
        ('Pi to BOS-1', '9600 8N1; HB once a second', 'no line for 3.5 s: station shows offline, ignores taps', st('designed')),
        ('Station bus', 'RS-485, 19,200 baud; each station asked every 0.5 s', '3 s silent: that station unknown. Not a safety path', st('proposed'))]
tbl = table(['Link', 'What passes', 'On loss or silence', 'Status'], rows, (146, 238, 386, None))
body = h + f'<div style="margin-top:6px">{tbl}</div>'
foot = ('Unix socket: a local channel between two programs on the Pi, with no network port. DTR: a USB serial control line that resets the Mega. No stop passes through any of these links. '
        'Train and turnout control from KITT LINK: not barred (host, 27 December); a design for throttle panels in KITT LINK is open, not approved; the Throttle window is built as a dry run and sends nothing. '
        'Sources: link monitor, kitt_mega, dispatch and supervised drive documents on main; host decisions on CAN, occupancy and USB; test-oval and communications drafts (proposed); fact sheet H with corrections.')
finish(__file__, land('Links: Serial, CAN, USB and Sockets', body, foot=foot))
