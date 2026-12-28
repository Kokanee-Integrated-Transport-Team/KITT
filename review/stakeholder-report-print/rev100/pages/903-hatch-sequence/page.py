import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# ---------- timeline of a close, both hatches ----------
s = S(960, 168); T0, PX = 150, 55          # 0 s at x 150, 55 px per second
X = lambda t: T0 + t*PX
rows = ['Close request', 'Track', 'Fixed wait t_w', 'Panel, hatch 1', 'Close timer, hatch 1', 'Panel, hatch 2', 'Close timer, hatch 2']
for i, r in enumerate(rows): s.t(0, 16 + i*21, r, 12.5, INK, 600 if i in (3, 5) else 400)
y = lambda i: 6 + i*21
s.l(X(0), y(0) + 2, X(0), y(6) + 14, INK, 1.2, '3 3'); s.t(X(0) + 5, y(0) + 11, 'close request: K4a, K4b drop (requirement W2)', 12, INK)
s.r(X(0), y(1), 0.2*PX, 12, AM, AMD, .8); s.r(X(0.2), y(1), X(14.5) - X(0.2), 12, RDF, RD, .8)
s.t(X(0.2) + 6, y(1) + 10.5, 'dead: rails 0.03 s after a hatch stop or the panel leaving OPEN (estimate); all track under 0.2 s; from a close request: not known *', 12, RD, 600, halo=0)
s.r(X(0.2), y(2), 1.5*PX, 12, GYF, GR, .8); s.t(X(1.7) + 6, y(2) + 10.5, '1.5 s from track proven dead (rest contacts of K4a, K4b, SR-T)', 12, GR)
for i, tr, tc in ((3, 4.4, 6.6), (5, 6.9, 10.4)):
    s.r(X(1.7), y(i), 1.5*PX, 12, BLF, BL, .8); s.r(X(3.2), y(i), (tr - 1.5)*PX, 12, BL, BL, .8)
    s.t(X(1.7 + tr) + 6, y(i) + 10.5, f'CLOSED at {1.7 + tr:.1f} s: {"220" if i == 3 else "345"} mm at 50 mm/s max, {tr} s', 12, BL, 600)
    s.r(X(1.7), y(i + 1) + 2, tc*PX, 8, '#fff', INK, .9, 0, '4 3'); s.t(X(1.7 + tc) + 6, y(i + 1) + 10.5, f'{tc} s: feed cut, latched', 12, INK)
s.l(X(3.2), y(3) - 3, X(3.2), y(6) + 14, BL, 1.2, '2 2')
s.t(X(3.2) - 4, y(6) + 28, 'edge enters the opening at 3.2 s: 75 mm overlap travelled, 3.0 s after track dead (at least 3 s required)', 12, BL, 400, 'start')
s.l(X(12), y(0) + 6, X(13), y(0) + 6, INK, 1.6); s.l(X(12), y(0) + 2, X(12), y(0) + 10, INK, 1.2); s.l(X(13), y(0) + 2, X(13), y(0) + 10, INK, 1.2); s.t(X(12.5), y(0) + 2, '1 s', 12, INK, 400, 'middle')

def steps(head, items, col=BL):
    h = f'<h2 style="margin:0 0 3px">{head}</h2>'
    for n, what, chk, by in items:
        h += (f'<div style="border:1px solid #d9dade;border-left:3px solid {col};padding:2px 6px 2px 6px;margin:0 0 3px;font-size:12px;line-height:14px">'
              f'<b>{n}</b>&ensp;{what}' + (f'<br><span class="gn">&#10003;</span> {chk}' if chk else '') + f'<br><span style="color:#6c6d6f">{by}</span></div>')
    return h
close = steps('Closing', [
    ('0', 'Trains held; none in an opening; each at least 0.15 m from a panel (0.41 m with 3 s keep-alive).', 'beams clear, tested with their light off', 'R.O.N.A.L.D., hatch node'),
    ('1', 'Address 117 or 118 says &ldquo;may close&rdquo;: lamp on, magnet fed. Close request drops K4a, K4b and SR-T.', 'all track dead', 'node D8, D6; K4, SR-T (W2)'),
    ('2', 'Fixed wait 1.5 s. A train rolls on about 1 s with no stored power (estimate).', 'rest contacts of K4a, K4b, SR-T', 'hardware delay (W3)'),
    ('3', 'Panel moves, 50 mm/s max; the 75 mm overlap first.', 'track dead at least 3 s before the edge enters', 'motor, Rev H'),
    ('4', 'Panel to the hard stop; CLOSED makes; driver off; magnet holds.', 'close timer: 6.6 s (hatch 1), 10.4 s (hatch 2)', 'close timer, Rev H, magnet')])
opening = steps('Opening and reset', [
    ('1', 'Magnet released: OPEN button, hatch stop ES3 or ES4, a master stop (K-S), loss of power. A push of 20 N or less opens it.', '', 'OPEN button, ES3 or ES4, K-S'),
    ('2', 'Panel opens: spring with damper, 100 mm/s max; hatch 1 at least 2.2 s, hatch 2 about 3.5 s (revision 9). Belt-driven in the lift designer&rsquo;s proposal.', '', 'spring and damper, or motor'),
    ('3', 'Operator looks, sets throttles to 0, presses RESET 1 or 2. Track stays off.', 'both OPEN switches closed; K4a, K4b at rest', 'operator, SR'),
    ('4', 'RESET T: station starts STOPPED, outputs off; speed 0 to every locomotive, then power on. B needs a new RELEASE.', 'refused while a hatch is not proven open', 'operator, SR-T, R.O.N.A.L.D.')], GN)
obst = ('<div style="border:1px solid #d9dade;border-left:3px solid #c8102e;padding:2px 6px;font-size:12px;line-height:14px;margin-top:2px">'
        '<b class="rd">Hand or car in the way:</b> a curtain, the contact edge or the close timer cuts the motor feed and latches it until a reset; the spring takes the panel back to OPEN (revision 9).</div>')
power = ('<h2 style="margin:0 0 3px">Power loss</h2>'
         '<div style="border:1px solid #d9dade;border-left:3px solid #0000dd;padding:2px 6px;font-size:12px;line-height:14px;margin-bottom:3px"><b>Hatch design, spring:</b> ' + st('designed') + ' kept in revision 10<br>'
         'magnet and motor lose power; the spring opens the panel; track stays dead; nothing moves when power returns.</div>'
         '<div style="border:1px solid #d9dade;border-left:3px solid #c8102e;padding:2px 6px;font-size:12px;line-height:14px;margin-bottom:3px"><b class="rd">Lift designer, 27 December: belt both ways, no spring:</b> ' + st('proposed') + '<br>'
         'Door B stays where it was, free to push (unpowered stepper back-drives). Trains stay safe: track dead while not proven open. &ldquo;No power means open&rdquo; no longer holds.<br>'
         'Door A tends to fall shut: weight about 1.5 N against a detent of about 2 N (assumed, not verified); curtains and edge cannot stop a fall. Needs a counterweight, self-locking stage or brake.</div>'
         + ul(['<b>Owner decision in force:</b> a passive safe state for every machine, proven with power removed. The spring meets it. Belt drive: door A does not (tends to fall shut); door B: owners decide whether &ldquo;stays put, free to push&rdquo; is accepted as its passive safe state.',
               '<b>24 V lost, master stop:</b> machines rest, hatches open (spring design), track dead; privacy ends (owners to accept).']))
# two drives, power off (type B panel, plan along the wall)
d = S(300, 78)
for k, (x0, head, sub, col) in enumerate(((0, 'Hatch design', 'spring opens', BL), (154, 'Lift designer', 'B stays put', RD))):
    d.t(x0, 12, head + ', no power:', 12, INK, 600); d.t(x0, 26, sub, 12, col, 600)
    y = 50; d.c(x0 + 8, y, 7, '#fff', INK, 1.2); d.t(x0 + 8, y + 4, 'M', 12, INK, 600, 'middle', 0)
    d.l(x0 + 8, y - 7, x0 + 128, y - 7, INK, 1); d.l(x0 + 8, y + 7, x0 + 128, y + 7, INK, 1); d.c(x0 + 128, y, 7, '#fff', INK, 1.2)
    d.r(x0 + 50, y - 12, 46, 24, BLF, BL, 1.2); d.t(x0 + 73, y + 4, 'panel', 12, BL, 600, 'middle', 0)
    if k == 0:
        d.p(f'M{x0 + 96} {y}' + ''.join(f'L{x0 + 100 + i*3} {y - 5 if i % 2 else y + 5}' for i in range(6)) + f'L{x0 + 120} {y}', INK, 1.2)
        d.ar(x0 + 92, 22, x0 + 124, 22, BL, 1.6); d.t(x0, 74, 'clutch 20 N, spring 10 N', 12, GR)
    else:
        d.t(x0, 74, 'belt slips at 20 N both ways', 12, GR)
power += '<div style="margin-top:2px">' + d.html() + '</div>'
switch = ('<h2 style="margin:6px 0 2px">Switching on</h2>' + ul(['Electronics on: nodes report the track dead.', 'Stops released, throttles 0, RESET M: machines at rest.', 'RESET 1, 2: hatches proven open; RESET T: station STOPPED.']))
body = (f'<div style="margin:0 0 2px">Status: sequence {st("designed")} in the hatch design (closing) and {st("proposed")} in the coordinator&rsquo;s designs (opening, reset). Times are assumptions; nothing measured.</div>'
        + s.html() + f'<div class="row" style="gap:14px;margin-top:4px"><div style="flex:1.05">{close}{switch}</div><div style="flex:1">{opening}{obst}</div><div style="flex:1">{power}</div></div>')
foot = ('Timeline drawn with the slower cut of 0.2 s. * 0.03 s: safety relay 20 ms + K4 10 ms (stop design); circuit W2 not designed (coordinator). Close timer start not stated; drawn from the start of motion. '
        'Keep-alive locomotives barred from the wellness loop until their run-on is measured. Sources: hatch design revision 10 of 27 December; lift and hatch design, stop design of 25 December.')
finish(__file__, land('Wall Hatch: Open, Close and Power Loss', body, foot=foot))
