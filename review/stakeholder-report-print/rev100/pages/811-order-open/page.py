import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='middle'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w / 2 if a == 'middle' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w

# ---- message sequence for one order ------------------------------------------------------------
s = S(720, 236)
LX = dict(card=44, st=220, pi=450, rw=650)
N = dict(card='card or fob', st='order station', pi='R.O.N.A.L.D. on the Pi', rw='railway')
for kk, x in LX.items():
    s.l(x, 34, x, 236, LG, 1.4); s.t(x, 12, N[kk], 12.5, INK, 600, 'middle')
tag(s, LX['st'], 28, 'built'); tag(s, LX['pi'], 28, 'unknown')
y = 56
def m(a, b, txt, sub='', dash='', col=BL, at=None):
    global y
    x1, x2 = LX[a], LX[b]; d = 1 if x2 > x1 else -1
    s.l(x1, y, x2 - d * 6, y, col, 1.5, dash); s.ar(x2 - d * 7, y, x2 - d * 1, y, col, 1.5); s.c(x1, y, 2.2, col, col)
    X = at if at is not None else min(x1, x2) + 10
    s.t(X, y - 5, txt, 12, INK if not dash else GR);
    if sub: s.t(max(x1, x2) + 8, y + 4, sub, 12, GR)
    y += 22
def note(x, yy, txt):                             # note on a white ground, so the lifelines do not run through it
    s.r(x - 3, yy - 11, len(txt) * 5.3 + 6, 15, '#fff'); s.t(x, yy, txt, 12, GR)
m('card', 'st', 'UID read, 13.56 MHz', 'ring: blue spin', col=GR)
m('st', 'pi', 'TAP 12 04A1B2C3D4E5F6', 'answer due within 4 s')
m('pi', 'st', 'OK 12  or  QUEUED 12  or  NO 12', at=LX['st'] + 10)
note(LX['card'] - 30, y - 3, 'green fill and chase; amber spin (green asked); two red flashes')
y += 12
m('pi', 'rw', 'start the next leg: not written', dash='5 4')
m('rw', 'pi', 'can at B, unloader clear: not defined', dash='5 4', at=LX['pi'] + 10)
m('pi', 'st', 'DONE 12', at=LX['st'] + 10); note(LX['card'] - 30, y - 3, 'ring: blue breathing')
y += 6
s.l(LX['st'] + 6, y, LX['pi'] - 6, y, BL, 1.5); s.ar(LX['pi'] - 7, y, LX['pi'] - 1, y, BL, 1.5); s.ar(LX['st'] + 7, y, LX['st'] + 1, y, BL, 1.5)
s.t(LX['st'] + 10, y - 5, 'HB once a second, both ways', 12, INK); note(LX['card'] - 30, y + 18, 'no line from the Pi for 3.5 s: OFFLINE, taps ignored')
note(LX['pi'] + 8, y + 18, 'TAKEN typed at the Pi closes the order')

# ---- ring states as drawn by the firmware: 24 LEDs, data on GP6 -----------------------------
import math
DIM = '#f2b8c1'; OFF = '#e6e6ea'
def ring(g, cx, cy, mode, col):
    for i in range(24):
        a = -math.pi / 2 + i * 2 * math.pi / 24; x, y = cx + 27 * math.cos(a), cy + 27 * math.sin(a)
        if mode == 'spin':                       # lit trail behind a head at the top
            k = (24 - i) % 24; f = col if k == 0 else (col if k < 7 else OFF); op = 1 if k == 0 else (max(.2, 1 - k * .13) if k < 7 else 1)
            g.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{f}" fill-opacity="{op:.2f}"/>')
        else:
            g.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{col}" fill-opacity="{1 if mode == "full" else .45}"/>')
g = S(720, 206)
CELL = [('IDLE', 'blue breathing', ['online, reader OK', 'left when a card is read'], 'half', BL),
        ('READING', 'blue spin', ['card read, TAP sent', 'left on a reply or 4 s'], 'spin', BL),
        ('ACCEPTED', 'green fill, then chase', ['on OK', 'left on DONE or 120 s'], 'full', GN),
        ('REJECTED', 'two red flashes', ['NO, CANCEL, no reply', 'IDLE after 1.2 s'], 'full', RD),
        ('OFFLINE', 'slow dim red pulse', ['Pi silent 3.5 s', 'left on a line'], 'half', RD),
        ('FAULT', 'steady dim red', ['reader silent', 'left on restart'], 'half', RD)]
def cell(x, y, nm, rg, ln, mode, col):
    ring(g, x + 32, y + 34, mode, col)
    g.t(x + 70, y + 18, nm, 12.5, INK, 600); g.t(x + 70, y + 33, rg, 12, col if col != RD else RD, 600)
    for i, l in enumerate(ln): g.t(x + 70, y + 48 + i * 14, l, 12, GR)
for i, c in enumerate(CELL[:4]): cell(i * 180, 0, *c)
cell(0, 80, *CELL[4]); cell(180, 80, *CELL[5])
# queued: as built, and the change the host asked for
g.r(356, 76, 364, 128, '#fff', BL, 1.4, 4, '5 3')
cell(362, 80, 'QUEUED, now', 'amber spin', ['on QUEUED', 'left on OK or 300 s'], 'spin', AM)
cell(540, 80, 'QUEUED, asked', 'circling green', ['same entry and', 'exit as now'], 'spin', GN)
g.t(366, 166, 'Requested by the host, 27 December; not yet changed by', 12, BL, 600)
g.t(366, 181, 'the lift designer. Accepted and queued orders would then both', 12, BL)
g.t(366, 196, 'show green; how the two differ on the ring is for the designer.', 12, BL)
g.t(0, 166, 'Colours and patterns are the firmware&rsquo;s own. Spin: a lit', 12, GR); g.t(0, 181, 'head with a fading trail. Breathing and pulse: all 24 LEDs', 12, GR); g.t(0, 196, 'fade up and down.', 12, GR)

R = lambda t: f'<span class="rd">{t}</span>'
fails = [(R('Pi silent 3.5 s'), 'OFFLINE; a pending tap is dropped; taps ignored'),
         (R('No answer to a TAP in 4 s'), 'REJECTED, two red flashes; the tap is forgotten'),
         (R('DONE never arrives'), 'green chase stops after 120 s'),
         (R('Station restarts'), 'HELLO sent; order numbers start again at 1: repeats are not handled'),
         (R('Tag cloned or held by another'), 'no guard; the card list and limits are placeholders on the Pi'),
         (R('Order cancelled'), 'still delivered, no return to the fridge (host); use of the CANCEL line under this rule not designed')]
t2 = table(['Case', 'Action in the firmware'], fails, (196, None))
nk1 = [('Pi program: tap intake, card list, limits', 'coordinator'), ('USB-to-serial adapter model', 'lift designer'),
       ('5 V supply model, rating; fusing', 'lift designer'), ('Tag type for users; read range', 'lift designer'), ('Board v1 sockets mirrored (finding)', 'lift designer')]
nk2 = [('Place at B; cable route, 5 m limit', 'host'), ('Station bus instead of USB', 'coordinator'),
       ('Station e-stop ES6 wiring', 'coordinator'), ('Wi-Fi radio off at commissioning', 'coordinator'), ('Board v1 power behind the isolator', 'lift designer')]
nk = f'<div class="row" style="gap:20px"><div style="flex:1">{table(["Not known", "Who finds out"], nk1, (226, None))}</div><div style="flex:1">{table(["Not known", "Who finds out"], nk2, (226, None))}</div></div>'
body = (s.html() + ul(['<b>Today:</b> reader and ring work on the bench; no program on the Pi reads a tap yet, so no card order reaches the railway.',
                        '<b>Ordering:</b> KITT LINK in person or the order station; web or mobile ordering to be explored later. An order for a place not built (B today) is accepted and held.'])
        + '<h2>Ring States</h2>' + g.html() + '<h2>Failure Cases</h2>' + t2 + '<h2>Not Known</h2>' + nk)
foot = ("Order 12 and the tag ID: the protocol&rsquo;s example. HB: heartbeat, a line that proves the link is alive. "
        "Sources: order station firmware, protocol and hardware files (designer, read 27 December); order queue and places files on main; host decisions of 22 to 25 December.")
finish(__file__, port('Order Station: Card Tap to Train', body, foot=foot))
