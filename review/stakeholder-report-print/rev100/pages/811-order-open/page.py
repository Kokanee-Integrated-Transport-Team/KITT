import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='middle'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w / 2 if a == 'middle' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w

# ---- message sequence for one order ------------------------------------------------------------
s = S(720, 258)
LX = dict(card=44, st=220, pi=450, rw=650)
N = dict(card='card or fob', st='order station', pi='main computer', rw='railway')
for kk, x in LX.items():
    s.l(x, 34, x, 254, LG, 1.4); s.t(x, 12, N[kk], 12.5, INK, 600, 'middle')
tag(s, LX['st'], 28, 'built'); tag(s, LX['pi'], 28, 'unknown')
y = 56
def m(a, b, txt, sub='', dash='', col=BL, at=None):
    global y
    x1, x2 = LX[a], LX[b]; d = 1 if x2 > x1 else -1
    s.l(x1, y, x2 - d * 6, y, col, 1.5, dash); s.ar(x2 - d * 7, y, x2 - d * 1, y, col, 1.5); s.c(x1, y, 2.2, col, col)
    X = at if at is not None else min(x1, x2) + 10
    s.t(X, y - 5, txt, 12, INK if not dash else GR);
    if sub: s.t(max(x1, x2) + 8, y + 4, sub, 12, GR)
    y += 26
m('card', 'st', 'UID read, 13.56 MHz', 'ring: blue spin', col=GR)
m('st', 'pi', 'TAP 12 04A1B2C3D4E5F6', 'answer due within 4 s')
m('pi', 'st', 'OK 12  or  QUEUED 12  or  NO 12', at=LX['st'] + 10)
s.t(LX['card'] - 30, y - 14, 'green fill and chase; amber spin; two red flashes', 12, GR)
y += 8
m('pi', 'rw', 'start the next leg: not written', dash='5 4')
m('rw', 'pi', 'can at B, unloader clear: not defined', dash='5 4', at=LX['pi'] + 10)
m('pi', 'st', 'DONE 12', at=LX['st'] + 10); s.t(LX['card'] - 30, y - 14, 'blue breathing; green chase ends by itself after 2 min', 12, GR)
y += 4
s.l(LX['st'] + 6, y, LX['pi'] - 6, y, BL, 1.5); s.ar(LX['pi'] - 7, y, LX['pi'] - 1, y, BL, 1.5); s.ar(LX['st'] + 7, y, LX['st'] + 1, y, BL, 1.5)
s.t(LX['st'] + 10, y - 5, 'HB once a second, both ways', 12, INK); s.t(LX['card'] - 30, y + 18, 'no line from the Pi for 3.5 s: OFFLINE, taps ignored', 12, GR)
s.t(LX['pi'] + 8, y + 18, 'TAKEN typed at the Pi closes the order', 12, GR)

states = [('OFFLINE', 'slow dim red pulse', 'no line from the Pi for 3.5 s', 'a line arrives'),
          ('FAULT', 'steady dim red', 'reader not answering', 'reader restarts'),
          ('IDLE', 'blue breathing', 'online, reader OK', 'a card is read'),
          ('READING', 'blue spin', 'new card, TAP sent', 'reply, or 4 s'),
          ('ACCEPTED', 'green fill, then chase', 'OK', 'DONE, or 120 s'),
          ('QUEUED', 'amber spin', 'QUEUED', 'OK, or 300 s'),
          ('REJECTED', 'two red flashes', 'NO, CANCEL or no reply', 'after 1.2 s: IDLE')]
t1 = table(['State', 'Ring', 'Entered when', 'Left when'], states, (96, 170, 230, None))
R = lambda t: f'<span class="rd">{t}</span>'
fails = [(R('Pi silent 3.5 s'), 'OFFLINE; a pending tap is dropped; taps ignored'),
         (R('No answer to a TAP in 4 s'), 'REJECTED, two red flashes; the tap is forgotten'),
         (R('DONE never arrives'), 'green chase stops after 120 s'),
         (R('Station restarts'), 'HELLO sent; order numbers start again at 1: repeats are not handled'),
         (R('Junk on the serial line'), 'over 200 bytes with no newline cleared; unreadable line skipped'),
         (R('Tag cloned or held by another'), 'no guard; the card list and limits are placeholders on the Pi')]
t2 = table(['Case', 'Action in the firmware'], fails, (196, None))
nk1 = [('Pi program: tap intake, card list, limits', 'coordinator'), ('USB-to-serial adapter model', 'lift designer'),
       ('5 V supply model, rating; fusing', 'lift designer'), ('Tag type for users; read range', 'lift designer'), ('Board v1 sockets mirrored (finding)', 'lift designer')]
nk2 = [('Place at B; cable route, 5 m limit', 'host'), ('Station bus instead of USB', 'coordinator'),
       ('Station e-stop ES6 wiring', 'coordinator'), ('Wi-Fi radio off at commissioning', 'coordinator'), ('Board v1 power behind the isolator', 'lift designer')]
nk = f'<div class="row" style="gap:20px"><div style="flex:1">{table(["Not known", "Who finds out"], nk1, (226, None))}</div><div style="flex:1">{table(["Not known", "Who finds out"], nk2, (226, None))}</div></div>'
body = (s.html() + ul(['<b>Today:</b> reader and ring work on the perfboard (bench), not yet tested with the Pi. No program on the main computer reads a tap, so no card order reaches the railway.',
                        '<b>Ordering:</b> KITT LINK in person or the order station only, for now; an order for a place not built is accepted and held.'])
        + '<h2>Ring States</h2>' + t1 + '<h2>Failure Cases</h2>' + t2 + '<h2>Not Known</h2>' + nk)
foot = ("Order number 12 and the tag ID are the protocol&rsquo;s own example. HB: heartbeat, a short line that proves the link is alive. "
        "Sources: order station firmware, protocol and hardware files (designer, read 27 December); order queue and places files on main; host decisions of 22 to 25 December.")
finish(__file__, port('Order Station: Card Tap to Train, Not Known', body, foot=foot))
