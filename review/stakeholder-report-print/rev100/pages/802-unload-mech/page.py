import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='start'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w if a == 'end' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w

s = S(960, 452)
def lab(x, y, x2, y2, t1, t2='', a='start', c=INK):
    s.lead(x2 if False else x + (-3 if a == 'start' else 3), y - 4, x2, y2, GR if c == INK else c)
    s.t(x, y, t1, 12.5, c, 600, a)
    if t2: s.t(x, y + 15, t2, 12, GR, 400, a)

# =================== left: unloader end view, plates meeting the can (11.0 mm) ================
s.t(0, 14, 'Unloader, end view: edges meet the can', 13.5, INK, 600); tag(s, 262, 14, 'designed')
k = 1.5; R0 = 252; XC = 264
Y = lambda h: R0 - h * k; X = lambda mm: XC + mm * k
s.l(X(-90), R0, X(110), R0, GR, 1)
for dx in (-8.25, 8.25): s.r(X(dx) - 2, R0 - 3, 4, 3, INK, INK, 0)
s.r(X(-17), Y(14.2), 34 * k, 5.2 * k, LG, GR, 1)                                   # car deck
for x in (-17, 15.4): s.r(X(x), Y(17), 1.6 * k, 2.8 * k, '#fff', INK, 1)            # car side rails
s.c(XC, Y(47.2), 33 * k, AM, AMD, 1.3); s.t(XC, Y(47.2) + 4, 'can', 12.5, INK, 600, 'middle', 0)
s.l(X(-18), Y(87.8), X(18), Y(87.8), RD, 1.1, '3 2')                                 # top when lifted
# plates: wall edge 21.57, room edge 24.57, wall land end -64.2
s.p(f'M{X(-20.8)} {Y(21.57)}L{X(-64.2)} {Y(12)}L{X(-64.2)} {Y(6)}L{X(-23)} {Y(15)}Z', BL, 1.4, BLF)
s.p(f'M{X(24)} {Y(24.57)}L{X(60)} {Y(24.57)}L{X(60)} {Y(13)}L{X(26)} {Y(18)}Z', BL, 1.4, BLF)
for x in (-17, 17): s.r(X(x) - 1.6, Y(28), 3.2, 10.5 * k, INK, INK, 0)               # fingers
# carriages on the rods at 96, pins to the plate lugs, racks to the pinion in the room tower
s.l(X(-82), Y(96), X(104), Y(96), INK, 2.6)
s.r(X(-54), Y(113), 22 * k, 27 * k, '#fff', INK, 1.3); s.r(X(36), Y(118), 22 * k, 32 * k, '#fff', INK, 1.3)
s.l(X(-43), Y(86), X(-43), Y(10), GR, 2.2); s.l(X(47), Y(86), X(47), Y(19), GR, 2.2)
s.l(X(-43), Y(102), X(84), Y(102), BL, 2.2); s.l(X(47), Y(106), X(80), Y(106), BL, 2.2)
s.r(X(74), Y(118), 30 * k, 118 * k, '#fff', GR, 1.3); s.l(X(74), Y(82), X(104), Y(82), GR, 1.2)
s.c(X(86), Y(104), 6, '#fff', INK, 1.3); s.r(X(80), Y(82) + 2, 12 * k, 30, LG, INK, 1.2)
s.r(X(-90), Y(113), 8 * k, 113 * k, '#fff', GR, 1.3)                                # wall post
s.r(X(-3), Y(96) - 6, 6 * k, 12, LG, INK, 1)                                        # collar
s.t(X(-90), R0 + 16, 'wall', 12, GR); s.t(X(104), R0 + 16, 'room', 12, GR, 400, 'end')
# labels: top band, left margin (end-anchored), right margin
s.t(X(-80), 36, 'two 8 mm rods, 96 above the rail, four LM8LUU bushings', 12, GR)
lab(X(10), 54, X(0), Y(96) - 6, 'steel collar on each rod: hard stop at 31.0')
lab(120, 104, X(-30), Y(102), 'wall rack, long,', 'to the pinion', 'end')
lab(120, 150, X(-43), Y(60), '8 x 90 pins,', 'two per plate', 'end')
lab(120, 206, X(-30), Y(19), 'wall plate', 'edge 21.57', 'end')
lab(426, 76, X(86), Y(104), 'pinion 14 teeth,', 'module 1.5', 'start')
lab(426, 120, X(80) + 6, Y(70), 'NEMA 17 under', 'the deck, at 82', 'start')
lab(426, 164, X(14), Y(87.8), 'can top 87.8', 'lifted; racks 93', 'start')
lab(426, 206, X(50), Y(22), 'room plate', 'edge 24.57', 'start')
lab(426, 240, X(17) + 2, Y(22), 'finger: M3', 'set screw', 'start')

# =================== right: catch tray, option E, cart on its bottom stop ======================
X0 = 532
s.t(X0, 14, 'Catch tray, option E: can leaves the cart', 13.5, INK, 600); tag(s, X0 + 284, 14, 'proposed')
s.r(X0, 30, 12, 260, 'url(#ha)', GR, 1)
cb = X0 + 12
s.r(cb, 40, 18, 210, '#fff', INK, 1.4)                                    # C-beam
s.r(cb + 18, 108, 8, 92, '#fff', INK, 1.3)                                # cart plate, hanger
s.p(f'M{cb+26} 128V196H{cb+132}V186', INK, 1.8)                          # gondola tub
s.p(f'M{cb+112} 196l20 -6', INK, 1.4)                                     # lip
s.c(cb + 88, 178, 17, '#fff', AMD, 1.2, '3 2')
for x in (cb + 64, cb + 76):
    s.l(x, 254, x, 190, INK, 2.6); s.c(x, 187, 4, '#fff', INK, 1.2)
s.r(cb + 52, 242, 36, 12, LG, INK, 1.2); s.r(cb + 60, 236, 20, 6, '#fff', INK, 1)
s.p(f'M{cb+120} 226L{cb+216} 232l12 4l12 -14V196', INK, 2)                # cradle, dip, 45 deg stop, flange
s.r(cb + 241, 198, 6, 24, BL, BL, 1)
s.c(cb + 214, 215, 17, AM, AMD, 1.2)
s.p(f'M{cb+18} 262L{cb+52} 248', INK, 1.6); s.l(cb + 88, 248, cb + 120, 226, INK, 1.6)
for x, y, i in ((cb + 136, 194, 1), (cb + 92, 220, 2), (cb + 40, 222, 3)):
    s.c(x, y, 8, RD, RD, 0); s.t(x, y + 4.3, str(i), 12, '#fff', 600, 'middle', 0)
lab(818, 56, cb + 120, 192, 'can tips over the lip', 'at 13.18 mm; dome nuts at'); s.t(818, 86, '15.0: 1.8 mm of travel left', 12, GR)
s.t(X0 + 36, 92, 'gondola: two 14 mm holes, new lip;', 12.5, INK, 600); s.t(X0 + 36, 107, 'ledge falls 2 deg to the room', 12, GR)
s.lead(X0 + 40, 113, cb + 60, 130)
lab(818, 150, cb + 244, 200, 'light bar', '144 x 16, 9 pixels')
lab(818, 196, cb + 205, 232, 'cradle 2.0 thick,', '2 deg ramp, 45 deg stop')
lab(818, 244, cb + 232, 214, 'tray beam 33.5', 'above the tray floor')
lab(X0 + 116, 280, cb + 70, 254, 'two M5 x 60 pegs, 66 centres; captive', 'nut and jam nut in the strap of the tray')
s.t(X0 + 116, 314, 'clamp: 4 x M5 to the C-beam side; no wall holes', 12, GR)
s.t(X0, 334, 'Pinch points: 1 entry edge, up to 108 N at stall; 2 screws; 3 under the cart', 12.5, RD, 600)

# =================== bottom: plate travel from HOME ===========================================
yb = 386; x0, x1 = 36, 940; q = (x1 - x0) / 33.0
XT = lambda mm: x0 + (mm + 2) * q
s.t(0, 352, 'Plate travel from HOME, mm (model values, none measured)', 13.5, INK, 600)
s.l(XT(-2), yb, XT(31), yb, GR, 1)                         # axis first, so the filled bars cover it under the labels
s.r(XT(0), yb - 8, 8.5 * q, 16, '#eeeefc', BL, 1); s.r(XT(8.5), yb - 8, 21 * q, 16, BLF, BL, 1.4)
s.t(XT(4.25), yb + 4.5, 'approach 20 mm/s, 12 N stall', 12, BL, 600, 'middle', 0)
s.t(XT(19), yb + 4.5, 'lift 20 mm/s, 48 N stall (56.2 N at full current)', 12, BL, 600, 'middle', 0)
marks = [(-2.0, '-2.0 end block', 'b1', 'start'), (0, '0 HOME', 'a', 'middle'), (1.0, '1.0 HOME switch opens', 'b2', 'start'),
         (8.5, '8.5 IN switches make', 'a', 'middle'), (11.0, '11.0 edges meet the can', 'b1', 'middle'),
         (27.2, '27.2 roll-over', 'a', 'middle'), (29.5, '29.5 CLOSED', 'b1', 'end'), (30.5, '30.5 script limit', 'b2', 'end'), (31.0, '31.0 collar', 'a', 'end')]
for mm, txt, lv, an in marks:
    x = XT(mm); s.l(x, yb - 11, x, yb + 11, INK, 1.4)
    y = {'a': yb - 15, 'b1': yb + 26, 'b2': yb + 42}[lv]
    if lv == 'b2': s.l(x, yb + 11, x, y - 11, GR, .8)
    s.t(x + (2 if an == 'start' else 2 if an == 'end' and mm == 31.0 else 0), y, txt, 12, INK, 400, an)
s.t(XT(-2), yb + 60, 'Open: back 3.0 at 10 mm/s, then to HOME at 40 mm/s, driver off. Close 1.48 s, open 0.74 s (estimate).', 12, GR)

left = ul(['<b>One pinion, two racks:</b> both plates travel the same; a 625ZZ bearing behind each rack keeps it in mesh. The two HOME switches must open within 1.0 mm of each other.',
           '<b>Fingers:</b> if one edge meets the can first, the car tips only until its side rail meets a set screw (0.5 mm feeler).',
           '<b>Light beam 1</b> is crossed by the carriage pins between 13 and 24 mm: read only at HOME and held closed.',
           '<b>No spring:</b> driver off, 3.7 N at one plate opens it and 3.3 N stays on a trapped hand (estimate). The spring the host requires is not designed.'])
right = ul(['<b>Pegs:</b> over the last 15 mm of descent the dome nuts rise through the floor and roll the can over the lip. The present gondola cannot be used.',
            '<b>Full tray:</b> firmware must refuse any descent while the tray beam sees a can; driven onto a waiting can, the cart sees 120 % of its moment rating.',
            '<b>Checks:</b> 65 rows: 47 pass, 7 fail, 8 not run, 3 information. No guard in this pass.',
            '<b>Light bar and beams:</b> types not chosen; light bar 0.54 A at full white (estimate); its supply is not designed.'])
body = s.html() + f'<div class="row bb" style="margin-top:0;gap:26px"><div style="flex:1">{left}</div><div style="flex:1">{right}</div></div>'
foot = ("Unloader: heights and forces from the lift designer's model; end view heights to scale, can diameter and car schematic; nothing printed. Tray: draft of 26 December, option E chosen on the designer&rsquo;s side; not sliced or printed; drawing schematic. "
        "Sources: lift designer's unloader P3, bench kit and catch tray files (draft, 26 December).")
finish(__file__, land('Unloader: Plates, Fingers and Catch Tray', body, foot=foot))
