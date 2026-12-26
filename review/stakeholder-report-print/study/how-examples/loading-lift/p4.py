"""Page 4: how the switches watch the cart. Heights in mm from the top of the rail, 1.42 px per mm."""
from kit import *
from p12 import can
def page4():
    k = 1.27; s = S(604, 404); U = lambda h: 104 - k*h; a, b = 116, 244; bot = U(-246)*1.0; kx = k*.86
    bot = 396; s.r(a, 6, b - a, bot - 6, BG); s.p(f'M{b:.1f} 6V{bot}M{a:.1f} {U(6):.1f}V{bot}', INK, 2.8)
    # rail and train
    s.l(0, U(0), 604, U(0), RD, .8, '4 4'); t = 70; s.r(28, U(-4), 84, 7, LG, GR, 1)
    for q in (-10, 10): s.r(t + q - 2, U(0), 4, 5, RD); s.c(t + q, U(5), 5.5, GR, GR)
    s.r(t - 22, U(63), 44, 71, LG, GR, 1.3, 4); s.t(t, U(36), 'train', 12.5, INK, 600, 'middle', 0); s.t(0, U(0) + 18, 'top of', 12, RD); s.t(0, U(0) + 32, 'rail, 0', 12, RD)
    cx = (a + b)/2; fl = U(-150); s.r(cx - 48, U(24), 96, 5, '#fff', GR, 1, 0, '4 3'); s.t(cx, U(24) - 6, 'hand-over, +24', 12, GR, 400, 'middle')
    s.r(cx - 54, fl, 108, 6, INK); s.r(cx + 51, fl - 12, 3, 12, INK); s.c(cx, U(-117), 33*k, AM, AMD, 1.5); s.t(cx, U(-117) + 5, 'can waits', 13, INK, 600, 'middle', 0)
    s.dim(a - 9, U(0), a - 9, U(-84), '84', tx=a - 14, ty=U(-50), a='end'); s.t(a - 14, U(-50) + 14, '(3.3 in)', 12, INK, 400, 'end'); s.l(a - 14, U(-84), cx, U(-84), GR, .8, '3 3')
    s.t(0, fl + 1, 'cart floor', 12.5, INK, 600); s.t(0, fl + 16, 'at -150', 12.5, INK, 600); s.l(62, fl, a, fl, GR, .8, '3 3')
    # three cam lanes
    lanes = [(286, 'waiting', 'switch', -160, -140, -150, 1), (336, 'lower stop', 'switch', -235, -85, -45, 0), (394, 'upper stop', 'switch', -235, -95, -45, 0)]
    s.t(332, 14, 'cams on the cart,', 12.5, INK, 600, 'middle'); s.t(332, 29, 'switches on the wall', 12.5, INK, 600, 'middle')
    s.l(b, fl + 3, 400, fl + 3, INK, 2.2); s.t(b + 5, fl + 38, 'arm of', 12, GR); s.t(b + 5, fl + 52, 'the cart', 12, GR); s.l(b + 18, fl + 27, b + 18, fl + 6, GR, .8)
    for x, n1, n2, c1, c2, sh, on in lanes:
        s.r(x - 5, U(c2), 10, (c2 - c1)*k, BL, BL, 1, 2)
        xs = x + 6; s.r(xs + 7, U(sh) - 9, 15, 18, '#dfe2ff', BL, 1.3, 2); s.c(xs + 3.5, U(sh), 3.5, '#fff' if not on else BL, BL, 1.4)
        s.t(x + 4, 50 if 1 else 0, n1, 12, BL, 600, 'middle'); s.t(x + 4, 63, n2, 12, BL, 600, 'middle')
    for x, c2, d in ((336, -85, '40'), (394, -95, '50')): s.ar(x, U(c2) - 1, x, U(-45) + 1, INK, 1.2); s.t(x - 5, U((c2 - 45)/2) + 4, d, 12.5, INK, 600, 'end')
    s.t(296, U(-150) - 20, 'pressed', 12, BL, 400, 'middle'); s.t(284, U(-150) + 28, '20 mm', 12, BL); s.t(346, U(-215), '150', 12, BL); s.t(404, U(-215), '140 mm', 12, BL)
    # contact chart against the height of the cart floor
    s.t(530, 14, 'contact closed while the', 12.5, INK, 600, 'middle'); s.t(530, 29, 'cart floor stands at', 12.5, INK, 600, 'middle')
    cols = [(472, 'waiting', [(-140, -160)], BL), (511, 'lower', [(-110, -230)], BL), (544, 'upper', [(-100, -230)], BL), (584, 'rails on', [(-140, -160)], GN)]
    for x, n, rr, c in cols:
        s.r(x - 10, U(30), 20, bot - U(30), '#fff', LG, 1); s.t(x, 50 if n != 'rails on' else 50, n if n != 'rails on' else 'rails', 12, c, 600, 'middle')
        if n == 'rails on': s.t(x, 62, 'on', 12, c, 600, 'middle')
        for h1, h2 in rr: s.r(x - 10, U(h1), 20, U(h2) - U(h1), c, c, .5)
    for h, l in ((24, '+24'), (-100, '-100'), (-110, '-110'), (-140, '-140'), (-160, '-160')): s.t(454, U(h) + (4 if h != -110 else 8) - (3 if h == -100 else 0), l, 12.5, INK, 400, 'end'); s.l(456, U(h), 594, U(h), GR, .7, '2 3')
    tol = table(['Highest point of can and cart, mm', 'waiting', 'runaway'], [
        ('Top of the can, nominal', '-84', '-34'), ('Window of the switch', '10', ''), ('Switch bracket out of place (fault at 4)', '4', '4'), ('Rail height against the shaft*', '5', '5'), ('Part of the cart above the can*', '4', '4'), ('Can hops when the cart stops*', '2', '2'),
        ('Run-on after the cut, 150 mm/s x 0.1 s', '', '15'), ('<b>Worst case, all added</b>', '<b>-59</b>', '<b>-4</b>')], (None, 62, 62), (1, 2))
    sw = table(['Switch', 'Cam', 'Contact', 'Length of the cam, mm', 'Its contacts lead to', 'Compared with the height'], [
        ('Bottom', 'not recorded', 'closed when pressed', 'the rails can be on here too', '3 on one plunger: clear line 1; fridge; control board', 'start of the count'),
        ('Waiting', '20 mm', 'closed when pressed', '10 each way; the cart stops in the middle', '2 on one plunger: clear line 1; control board', 'every trip up'),
        ('Lower stop', '150 mm', 'open when pressed', '110 + 24 = 134 of travel, 10 of reserve, rounded up', '2 on one plunger: clear line 2; lift permission (opto)', 'every trip up'),
        ('Upper stop', '140 mm', 'open when pressed', '100 + 24 = 124 of travel, 10 of reserve, rounded up', '1: lift permission (opto)', 'every trip up'),
        ('Top', 'not recorded', 'open when pressed', '', '1: control board, ends the way up', 'every trip up')], (72, 76, 116, 276, None, 142))
    body = f'''<div class="row" style="gap:24px"><div>{s.html()}</div><div style="flex:1;min-width:0"><h2>How close can the can come to the rail?</h2>{tol}
<div style="margin-top:8px">{ul(['<b>Runaway:</b> the program drives up without permission, the lower switch fails, only the upper one cuts. Cut by the lower one the can ends at -14.',
 '<b>If the motor runs too fast:</b> at 300 mm/s the can ends 11 mm above the rail, at 450 mm/s 26 mm. It is still in the shaft: the floor tips only at +24.',
 '<b>Two kinds of proof:</b> the waiting switch must be pressed, the stop switches must not. A lost cam cannot fake both.', '<b>If the cart leaves the waiting place,</b> up or down, the contact opens after 10 mm and the rails are dead within about 20 ms*, without a program.'])}</div></div></div>
<div style="margin-top:4px"><h2>The five switches of the shaft</h2>{sw}</div>
<p style="margin:7px 0 0"><b>10 min at most at the waiting place.</b> Then rails off first, cart down. A can of 4 °C is then at 6 to 7 °C (calculated); it is served only within 30 min of leaving the fridge.</p>'''
    return page('How Do the Switches Know Where the Cart Is?', 'Cams on the cart press switches on the shaft wall. While the can waits, one is pressed. 40 and 50 mm higher, two others cut the motor unless the car is in place.', body,
        '<b class="bl">Designed on paper.</b> Heights to scale, mm from the top of the rail. Cams reach from 85 mm below the cart floor to 65 mm above it; both stop switches are drawn at one height, to be confirmed. “Opto”: the board sees the contact by a light coupler. * Allowance.')
