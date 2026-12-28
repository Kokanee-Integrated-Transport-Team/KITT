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
s = S(960, 384)
s.t(2, 15, 'Steps 0 to 11 of one beer at B: what moves, what is checked, the time limit and the action on failure', 13.5, INK, 600); tag(s, 954, 15, 'proposed', 'end')
BW, BH, GX, GY = 152, 158, 9.6, 12
def tick(x, y): s.p(f'M{x} {y-4}l3 4l6 -8', GN, 2)
def cross(x, y): s.p(f'M{x} {y-8}l7 7M{x+7} {y-8}l-7 7', RD, 1.8)
for i, (ti, dv, mv, ck, lim, fl) in enumerate(ST):
    r, c = divmod(i, 6); x = c * (BW + GX); y = 28 + r * (BH + GY)
    col = {'A': BL, 'B': GN, 'A, B': INK, 'Pi, A': GR, 'A, Pi': GR}[dv]
    s.r(x, y, BW, BH, '#fff', col, 1.5); s.r(x, y, BW, 20, {BL: BLF, GN: GNF, INK: '#ececef', GR: '#ececef'}[col], col, 1.5)
    s.t(x + 6, y + 14.5, ti, 12.5, INK, 600, 'start', 0); s.t(x + BW - 6, y + 14.5, dv, 12, col, 600, 'end', 0)
    yy = y + 36
    for l in mv: s.t(x + 6, yy, l, 12, INK, 400, 'start', 0); yy += 14
    yy += 3
    for j, l in enumerate(ck):
        if j == 0: tick(x + 6, yy - 1)
        s.t(x + 20, yy, l, 12, INK, 400, 'start', 0); yy += 14
    yy = y + BH - 46
    s.t(x + 6, yy, 'limit ' + lim, 12, GR, 400, 'start', 0)
    yy += 16; cross(x + 6, yy); s.t(x + 20, yy, fl[0], 12, RD, 400, 'start', 0); s.t(x + 20, yy + 14, fl[1], 12, RD, 400, 'start', 0)
    if c < 5: s.ar(x + BW + 1, y + 10, x + BW + GX - 1, y + 10, GR, 1.2)
y = 28 + 2 * (BH + GY) + 6
x = 2
for lab, col, f in (('A: unloader board', BL, BLF), ('B: wall lift board', GN, GNF), ('A, B: both boards', INK, '#ececef'), ('Pi: main computer', GR, '#ececef')):
    s.r(x, y - 10, 14, 12, f, col, 1.4); s.t(x + 20, y, lab, 12, INK); x += 34 + len(lab) * 6.3
tick(x + 6, y - 1); s.t(x + 20, y, 'proof', 12, INK); x += 64; cross(x, y + 1); s.t(x + 14, y, 'action on failure', 12, RD)
s.t(954, y, '-: not used in that step', 12, GR, 400, 'end')

D = '-'
states = [('HOME switches', 'made', 'made', 'made', 'made', 'open by 4.5', 'open', 'open', 'made', 'made', 'made', 'made', 'made'),
          ('Beam 1, can on car', D, D, 'can, 0.5 s', 'can', 'not read', 'clears', D, 'not read', 'clear', D, D, D),
          ('Top limit switch', 'made', D, D, 'made', D, D, D, D, D, 'open by 15', D, 'within 2 mm'),
          ('TOP beam, can in cart', 'clear 1 s', D, D, 'clear', D, D, 'blocked', D, D, D, D, 'clear 1 s'),
          ('TRAY beam', 'not defined', D, D, D, D, D, D, D, D, 'blocked', 'clears', D),
          ('Lifter motor (A)', 'off', 'off', 'off', 'off', 'runs', 'holds', 'holds', 'runs, off', 'off', 'off', 'off', 'off'),
          ('Wall lift motor (B)', 'off', 'off', 'off', 'off', 'off', 'off', 'hold', 'hold', 'hold', 'runs', 'not stated', 'runs, off')]
tbl = table(['Element, by step'] + [str(i) for i in range(12)], states, (136,) + (68,) * 11 + (None,))
left = ul(['<b>Rules in every step:</b> no motor without a time limit; a limit stops the motor first and reports second; the train is released only with the plates HOME; one retry at most; alarms hold until reset.',
           '<b>Power-up after a loss:</b> plates never close; they open slowly to HOME (limit 6000 ms); the lift homes upward at 10 mm/s; a can aboard at power-up: not defined.'])
right = ul(['<b>Not defined by any source:</b> messages and link between the boards and the Pi; action on a missed heartbeat; STOP with a can aboard the lift; which board reads which input.',
            '<b>Host rules since:</b> the train leaves when the unloader is proven clear and the rails are live (step 8); the wall lift is held at the top while the tray is full (step 10).'])
body = s.html() + f'<div style="margin-top:2px">{tbl}</div><div class="row bb" style="margin-top:6px;gap:26px"><div style="flex:1">{left}</div><div style="flex:1">{right}</div></div>'
foot = ("Sequence is the lift designer's proposal for the station firmware, which is not written; parts were taken over from an earlier pusher design and not all are reviewed. "
        "Sources: lift designer's delivery sequence (draft, 26 December); host decisions of 25 December.")
finish(__file__, land('Unloader and Wall Lift: Sequence', body, foot=foot))
