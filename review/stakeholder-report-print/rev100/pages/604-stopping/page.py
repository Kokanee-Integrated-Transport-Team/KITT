import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(960, 334); K = .5; X = lambda mm: 510 + mm * K; Y = 74
# ---- strip to scale, car 225 mm, arrival from side 1 with the locomotive leading
s.l(X(-1000), Y, X(700), Y, GN, 3); s.l(X(-1000), Y - 16, X(-1000), Y + 12, INK, 1.6)
s.t(X(-1000) + 5, Y + 18, 'rail cut at A, 1.00 m before the mark', 12, GR)
def loco(x, dash=''):
    f = 'none' if dash else '#8f9099'
    s.p(f'M{X(x):.1f} {Y-8}V{Y-28}h{180*K:.1f}v-5h{25*K:.1f}l3 7h{33*K:.1f}V{Y-8}z', GR if dash else INK, 1.2, f, dash)
    if not dash: [s.c(X(x + d), Y - 5, 3.5, INK, INK) for d in (35, 60, 180, 205)]
def car(x, dash=''):
    s.r(X(x) + 1, Y - 11, 223 * K, 5, 'none' if dash else LG, GR if dash else INK, 1.1, 0, dash)
    if not dash: [s.c(X(x + d), Y - 4.5, 3.2, INK, INK) for d in (25, 45, 180, 200)]
loco(-450 - 241, '4 3'); car(-450 - 241 - 225, '4 3')
car(-112.5); s.r(X(-33), Y - 44, 66 * K, 33, AM, AMD, 1.2); s.t(X(-33) - 5, Y - 24, 'can', 12.5, INK, 600, 'end', 0); loco(112.5)
s.t(X(112.5) + 70, Y - 36, 'locomotive, 241 mm (estimate)', 12, GR, 400, 'start')
for m in (-450, 450): s.l(X(m), Y - 34, X(m), Y + 12, BL, 1.6); s.t(X(m), Y + 26, 'arm beam', 12.5, BL, 600, 'middle')
for n, m, dx in (('b1', -120.5, -9), ('b2', -104.5, 8), ('b3', 104.5, -8), ('b4', 120.5, 9)): s.l(X(m), Y - 34, X(m), Y + 12, BL, 1.6); s.t(X(m) + dx, Y + 26, n, 12.5, BL, 600, 'middle')
s.l(X(0), Y - 64, X(0), Y + 30, INK, 1.1, '7 3 2 3'); s.t(X(0), Y - 68, 'mark', 12.5, INK, 600, 'middle')
s.t(X(-1000), Y + 46, 'Drawn at the near arm beam (dashed) and at rest. Car 225 mm (estimate); beams 10 mm above the rail; b1 to b4 at half the car length minus and plus 8 mm; lengths to scale.', 12, GR)
# ---- step chain, full size
y = 156; H = 54
s.t(0, y - 8, 'Full size, at A and B, pulled from side 1: the zone node runs the stop (proposed)', 13.5, INK, 600)
P = [('Entry', 'Slow, 103 mm/s', 'arms up, signal proceed'), ('Near arm beam', '804 mm to go', 'slow to 50 mm/s'), ('b1, then b3', '474, then 249 mm', 'node times one car: v'),
     ('Creep point', '16 + 0.33 v + v²/60', '74 mm at 50: 15 mm/s'), ('b1 clears', '8 mm to go', 'wait 0.1 s, speed 0'), ('At rest', '0111 for 0.5 s', 'then HOLD: rails dead')]
w, g = 142, 21.6
for i, (a, b, c) in enumerate(P):
    x = i * (w + g); s.r(x, y, w, H, BLF if i in (2, 4) else '#fff', BL if i in (2, 4) else GR, 1.5)
    s.t(x + 8, y + 17, a, 12.5, INK, 600, 'start', 0); s.t(x + 8, y + 32, b, 12, INK, 400, 'start', 0); s.t(x + 8, y + 46, c, 12, GR, 400, 'start', 0)
    if i: s.ar(x - g + 2, y + H / 2, x - 2, y + H / 2, BL, 1.5)
s.t(0, y + H + 18, 'Pushed, car leading: 30 mm/s from b3 (217 mm to go); creep when the near arm beam clears (97 mm to go at A, 127 at B), at the latest 4 s after b3;', 12, GR)
s.t(0, y + H + 32, 'stop when b2 blocks; then back until b2 clears and forward until it blocks again, about 4 s, so that the stop beam is proven to switch.', 12, GR)
# ---- test oval
y = 280; H = 44
s.t(2, y - 8, 'Test oval, north bypass B4: the command station runs the stop (designed on main)', 13.5, INK, 600)
P = [('FWD(RUN_SPEED)', 'run speed'), ('AT(near IR)', 'beam at the siding end'), ('FWD(CREEP_SPEED)', 'creep, bench value'), ('ATTIMEOUT(far IR)', 'nose breaks far beam'), ('STOP', 'both branches'), ('Arrival check', 'Pi, five conditions')]
for i, (a, b) in enumerate(P):
    x = i * (w + g); s.r(x, y, w, H, '#fff', GR, 1.5)
    s.t(x + 8, y + 17, a, 12.5, INK, 600, 'start', 0); s.t(x + 8, y + 33, b, 12, GR, 400, 'start', 0)
    if i: s.ar(x - g + 2, y + H / 2, x - 2, y + H / 2, BL, 1.5)

heads = ['b1 b2 b3 b4', 'With the ordered car\'s own tag']
rows = [('0 1 1 1', 'at the mark, locomotive on side 2 (cases 1 and 2)'), ('1 1 1 0', 'at the mark, locomotive on side 1 (cases 3 and 4)'),
        ('0 1 1 0', 'car alone: coupler open, no permission'), ('0 0 1 1, or 1 1 1 1', 'not at the mark'),
        ('same picture, wrong tag', 'a locomotive without its car, or a train standing the other way round: caught by the tag, the can beam and the order of events')]
left = '<h2>Beam pictures <span>(1 = blocked, 0 = light; not verified, bench T2)</span></h2>' + table(heads, rows, (128, None)) + '<h2 style="margin-top:8px">Oval arrival check <span>(Pi, after the leg; any one missing: HOLD and alert)</span></h2>' + ul(['far beam blocked; near beam blocked or the train long enough to be past it', 'B4 detector occupied, fresh, commissioned; B4 reader read the beer train tag', 'command station reports speed 0; no block outside the siding occupied'])
right = '<h2>Limits and status</h2>' + ul([
    '<b>Overrun, more than 8 mm:</b> any further beam change at the mark; the zone node cuts the rails itself, up to 70 ms (figure accepted for the report, not measured).',
    '<b>Simulated, 40,000 stops each:</b> creep 15 mm/s, 99 % between 6 mm short and 4 mm past, none past 8 mm; at 30 mm/s only 64 % within 8 mm.',
    '<b>Tag:</b> never decides the stop, always speed 0; it decides only the permission for the machine.',
    '<b>Needed accuracy:</b> plus or minus 8 mm at B, from an older unloader; none written for A: not known, lift designer.',
    '<b>Oval:</b> beam through a siding node with its per-beam test; cut wire, dead node or failed test reads "train at the stop". IR model and command station input not chosen.'])
body = s.html() + f'<div class="row" style="margin-top:6px;gap:24px"><div style="flex:1.05">{left}</div><div style="flex:1">{right}</div></div>'
foot = ('Full size: backing design, third version of 25 December, proposed; four arrival cases (from either side, locomotive or car leading) are mirror images and none needs more proof than another. '
        'Oval: delivery run design on main, beam path chosen 22 December; T_creep = 2 x siding length / creep speed + 2 s (estimate). Sources: backing design; delivery run design; host decisions of 22 December and 26 December.')
finish(__file__, land('Stopping the Beer Car at Its Mark', body, foot=foot))
