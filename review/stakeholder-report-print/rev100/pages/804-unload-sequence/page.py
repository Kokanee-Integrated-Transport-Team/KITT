import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='start'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w if a == 'end' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w

# step: (title, device, moves lines, check lines, limit, fail lines)
ST = [
 ('0 Ready', 'A, B', ['nothing moves'], ['both HOME made', 'cart at the top switch', 'TOP beam clear 1 s'], 'checked all the time', ['not ready to the Pi;', 'alarm after 90 s']),
 ('1 Train stopped', 'Pi, A', ['Pi stops the train with', 'the car at the plates'], ['block detection and', 'car-in-position sensor', '(not designed): both'], '5 s', ['NOT IN POSITION; one', 'move, then alarm']),
 ('2 Can on car', 'A', ['nothing moves'], ['beam 1 sees a can,', 'steady 0.5 s'], '1 s', ['NO CAN: train released,', 'not a fault']),
 ('3 Interlocks', 'A, B', ['nothing moves'], ['both HOME, cart at top,', 'TOP beam clear, car', 'still in position'], 'waits 90 s for the cart', ['train held; alarm', 'after 90 s']),
 ('4 Close and lift', 'A', ['to 8.5 mm, low current;', 'to 29.5 mm, lift current'], ['HOME switches open by', '4.5 mm, within 1.0 mm', 'of each other'], '600 ms + 1300 ms', ['plates reopen at 10 mm/s,', 'driver off, train held']),
 ('5 Can left car', 'A', ['plates held closed'], ['beam 1 clears (read at', 'HOME or closed only)'], 'hold 1000 to 1500 ms', ['plates HOME; CAN STUCK;', 'train held']),
 ('6 Can in cart', 'B', ['can rolls down the', 'wall plate into the cart'], ['TOP beam blocked', '400 ms'], '3 s', ['CAN LOST, no retry;', 'train held']),
 ('7 Plates open', 'A', ['back 3.0 mm at 10 mm/s,', 'HOME at 40 mm/s, off'], ['both HOME made'], '800 ms + 2500 ms', ['PLATES NOT HOME;', 'train held']),
 ('8 Train released', 'A, Pi', ['board tells the Pi;', 'message not defined'], ['both HOME, beam 1', 'clear; then the car', 'leaves its position'], '20 s', ['reported only; the', 'lift may go on']),
 ('9 Cart lowers', 'B', ['1350 mm at 30 mm/s;', 'pegs roll the can out'], ['top switch open by 15', 'mm; CART-EMPTY clear,', 'TRAY blocked at bottom'], '62 s', ['motor stops; LIFT', 'alarm, no retry']),
 ('10 Can taken', 'B', ['can waits in the tray;', 'light bar green'], ['TRAY beam clear (script:', 'blocked 400 ms, then', 'clear 5 s)'], 'none; 120 s reported', ['lift held at the top', 'until the tray is empty']),
 ('11 Cart returns', 'B', ['up at 30 mm/s, last 20', 'mm at 8 mm/s, back 3'], ['top switch within 2 mm', 'of the count; TOP beam', 'clear 1 s'], '64 s', ['LIFT alarm; 2 mm note,', '40 mm fault']),
]
s = S(960, 324)
s.t(2, 15, 'Steps 0 to 11 of one beer at B', 13.5, INK, 600); tag(s, 954, 15, 'proposed', 'end')
BW, BH, GX, GY = 152, 144, 9.6, 8
def tick(x, y): s.p(f'M{x} {y-4}l3 4l6 -8', GN, 2)
def cross(x, y): s.p(f'M{x} {y-8}l7 7M{x+7} {y-8}l-7 7', RD, 1.8)
for i, (ti, dv, mv, ck, lim, fl) in enumerate(ST):
    r, c = divmod(i, 6); x = c * (BW + GX); y = 28 + r * (BH + GY)
    col = {'A': BL, 'B': GN, 'A, B': INK, 'Pi, A': GR, 'A, Pi': GR}[dv]
    s.r(x, y, BW, BH, '#fff', col, 1.5); s.r(x, y, BW, 20, {BL: BLF, GN: GNF, INK: '#ececef', GR: '#ececef'}[col], col, 1.5)
    s.t(x + 6, y + 14.5, ti, 12.5, INK, 600, 'start', 0); s.t(x + BW - 6, y + 14.5, dv, 12, col, 600, 'end', 0)
    yy = y + 34
    for l in mv: s.t(x + 6, yy, l, 12, INK, 400, 'start', 0); yy += 13
    yy += 2
    for j, l in enumerate(ck):
        if j == 0: tick(x + 6, yy - 1)
        s.t(x + 20, yy, l, 12, INK, 400, 'start', 0); yy += 13
    yy = y + BH - 40
    s.t(x + 6, yy, 'limit ' + lim, 12, GR, 400, 'start', 0)
    yy += 14; cross(x + 6, yy); s.t(x + 20, yy, fl[0], 12, RD, 400, 'start', 0); s.t(x + 20, yy + 13, fl[1], 12, RD, 400, 'start', 0)
    if c < 5: s.ar(x + BW + 1, y + 10, x + BW + GX - 1, y + 10, GR, 1.2)
y = 15
x = 250
for lab, col, f in (('A: unloader board', BL, BLF), ('B: wall lift board', GN, GNF), ('A, B: both', INK, '#ececef'), ('Pi', GR, '#ececef')):
    s.r(x, y - 10, 14, 12, f, col, 1.4); s.t(x + 20, y, lab, 12, INK); x += 34 + len(lab) * 6.3
tick(x + 6, y - 1); s.t(x + 20, y, 'proof', 12, INK); x += 64; cross(x, y + 1); s.t(x + 14, y, 'action on failure', 12, RD)

D = '-'
I = lambda t: f'<i>{t}</i>'                      # inferred: not in the sequence
states = [('HOME switches', 'made', 'made', 'made', 'made', 'open by 4.5', 'open', 'open', 'made', 'made', 'made', 'made', 'made'),
          ('Beam 1, can on car', D, D, 'can, 0.5 s', I('can'), I('not read'), 'clears', D, I('not read'), 'clear', D, D, D),
          ('Top limit switch', 'made', D, D, 'made', D, D, D, D, D, 'open by 15', D, 'within 2 mm'),
          ('TOP beam, can in cart', 'clear 1 s', D, D, 'clear', D, D, 'blocked', D, D, D, D, 'clear 1 s'),
          ('TRAY beam', 'not defined', D, D, D, D, D, D, D, D, 'blocked', 'clears', D),
          ('Lifter motor (A)', 'off', 'off', 'off', 'off', 'runs', 'holds', I('holds'), 'runs, off', 'off', 'off', 'off', 'off'),
          ('Wall lift motor (B)', I('off'), I('off'), I('off'), I('off'), I('off'), I('off'), I('hold'), I('hold'), I('hold'), 'runs', 'not stated', 'runs, ' + I('off'))]
tbl = table(['Element (-: not used)'] + [str(i) for i in range(12)], states, (136,) + (68,) * 11 + (None,))
# ---- option asked by the host: a delivery siding at B -----------------------------------------
d = S(440, 90)
def plan(x0, sid, ttl, sub, col):
    d.t(x0, 15, ttl, 12.5, INK, 600); d.t(x0, 28, sub, 12, col)
    yw, yt = 36, 80; X = lambda u: x0 + u
    d.l(X(0), yw, X(210), yw, GR, 3); d.t(X(206), yw + 13, 'wall, wall lift', 12, GR, 400, 'end')
    d.p(f'M{X(0)} {yt}H{X(210)}', GR, 2.4)
    yb = yt
    if sid:
        yb = yt - 18; d.p(f'M{X(30)} {yt}L{X(52)} {yb}H{X(150)}L{X(172)} {yt}', GN, 2.4)
        for u in (30, 172): d.c(X(u), yt, 3, '#fff', INK, 1.2)
    for i in range(3): d.r(X(70 + i * 22), yb - 5, 19, 10, BLF, BL, 1.2)
    d.t(X(103), yb - 9, 'unloader at B', 12, BL, 600, 'middle')
    if sid:
        for i in range(3): d.r(X(4 + i * 46), yt - 5, 42, 10, GYF, GR, 1.2)
        d.ar(X(144), yt, X(206), yt, GN, 1.6)
    else:
        for i in range(2): d.r(X(4 + i * 30), yt - 5, 27, 10, GYF, GR, 1.2)
        d.p(f'M{X(36)} {yt-14}l8 8M{X(44)} {yt-14}l-8 8', RD, 1.8)
plan(2, 0, 'As drawn: B on the line', 'long train waits, steps 1 to 8', RD)
plan(228, 1, 'Option: siding at B', 'long trains pass B', GN)
chg = ul(['<b>Gain:</b> long trains pass B during steps 1 to 8; beer delivery times not simulated.',
          '<b>Track:</b> a turnout and turnout hut at each end; a stub siding needs one, and the beer train then changes its direction of travel to leave.',
          '<b>At B:</b> unloader, dead rail section, guard beams, detector and tag reader move to the siding; the through track passes clear of the room tower (unloader 285 mm deep from the wall). Spacing, siding length and signals not set.'])
side = (f'<h2 style="margin-top:5px">Option: Delivery Siding at B <span>{st("proposed")} host, 27 December: &ldquo;explore adding the delivery siding&rdquo;; not designed or priced</span></h2>'
        f'<div class="row" style="gap:18px">{d.html()}<div style="flex:1">{chg}</div></div>')
body = s.html() + f'<div style="margin-top:2px">{tbl}</div>' + side
foot = ("Rules in every step: no motor without a time limit; a limit stops the motor first and reports second; the train leaves only with the plates HOME; one retry at most; alarms hold until reset. "
        "Sequence: the lift designer's proposal; station firmware not written. <i>Italic</i> cells: inferred from the wall lift hold rule and the unloader files; not in the sequence (the lift kit script turns the driver off on STOP). Siding drawing schematic. "
        "Sources: lift designer's sequence and unloader files (draft, 26 December); host decisions of 25 and 27 December.")
finish(__file__, land('Unloader and Wall Lift: Sequence', body, foot=foot))
