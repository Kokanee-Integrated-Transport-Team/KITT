import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='start'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w if a == 'end' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w

# ---- side view of the wall lift, wall on the left; s = mm up the rail from its bottom end -------
s = S(432, 612)
q = 1.5
def Y(v): return 34 + (1535 - v) * q if v >= 1420 else 266 + (120 - v) * q
s.t(2, 17, 'Wall lift v2, side view', 13.5, INK, 600); tag(s, 168, 17, 'designed')
s.r(6, 26, 12, 544, 'url(#ha)', GR, 1)
CB0, CB1 = 18, 78; SX = 48                             # C-beam (schematic depth), screw axis
s.r(CB0, Y(1500), CB1 - CB0, Y(1420) - Y(1500), '#fff', INK, 1.4); s.r(CB0, Y(120), CB1 - CB0, Y(0) - Y(120), '#fff', INK, 1.4)
for y0 in (Y(1420) + 4, Y(120) - 4): s.p(f'M{CB0-6} {y0}l10 -4l10 8l10 -4', GR, 1.2)
# screw
s.r(SX - 5, Y(1527), 10, Y(1420) - Y(1527), 'url(#ha)', INK, 1); s.r(SX - 5, Y(120), 10, Y(4) - Y(120), 'url(#ha)', INK, 1)
# top mount, bearing flange up, collar; nose with the loose steel screw; top pads
s.r(CB0, Y(1522), 104, Y(1500) - Y(1522), LG, INK, 1.3)
s.r(SX - 14, Y(1527), 28, 7, '#fff', INK, 1.2); s.r(SX - 11, Y(1537), 22, 15, '#fff', INK, 1.2)
s.r(94, Y(1500), 16, 12, LG, INK, 1.1); s.r(100, Y(1500) + 12, 4, 14, INK, INK, 0); s.r(97, Y(1500) + 26, 10, 4, INK, INK, 0)
s.r(80, Y(1500), 12, 4, INK, INK, 0)
# cart plate at the top position (top edge s 1492), nut block, hanger with magnet, gondola with a can
s.r(CB1, Y(1492), 9, Y(1420) - Y(1492), '#fff', INK, 1.4)
s.r(SX + 6, Y(1470), CB1 - SX - 6, 40, LG, INK, 1.1)
s.r(CB1 + 9, Y(1490), 28, 56, '#fff', INK, 1.2); s.r(98, Y(1490) - 5, 12, 5, RD, RD, 0)
s.p(f'M{CB1+37} {Y(1478)}V{Y(1440)}H{CB1+150}V{Y(1462)}', INK, 1.8); s.c(CB1 + 92, Y(1440) - 17, 16, AM, AMD, 1.2)
# top switch (on the +y side, shown schematic)
s.r(128, Y(1500) + 6, 16, 10, '#fff', INK, 1.1); s.l(128, Y(1500) + 16, 118, Y(1500) + 26, INK, 1.4)
# break: travel arrow
s.ar(CB1 + 60, Y(1420) + 6, CB1 + 60, Y(120) - 6, BL, 1.4, 1)
# bottom: bearing and coupler in the tower, motor and cover under the rail end
s.r(CB0 + 4, Y(40), CB1 - CB0 - 8, Y(0) - Y(40), LG, GR, 1)
s.r(SX - 14, Y(39), 28, 7, '#fff', INK, 1.2); s.r(SX - 9, Y(30), 18, 25 * q, '#fff', INK, 1.2)
s.r(SX - 30, Y(-10), 60, 48 * q, '#d9dade', INK, 1.4); s.r(SX - 33, Y(-10) - 4, 66, 54 * q + 6, 'none', GR, 1, 0, '4 3')
# cart at the pick-up (bottom edge s 64.85), gondola, bottom switch and pads, tray
s.r(CB1, Y(120), 9, Y(64.85) - Y(120), '#fff', INK, 1.4)
s.p(f'M{CB1+37} {Y(110)}V{Y(88)}H{CB1+150}V{Y(98)}', INK, 1.8, dash='5 3')
s.r(80, Y(58.85), 12, 4, INK, INK, 0)
s.r(128, Y(61.85) - 5, 16, 10, '#fff', INK, 1.1); s.l(128, Y(61.85) - 5, 118, Y(61.85) - 15, INK, 1.4)
s.p(f'M{CB1+40} {Y(56)}L{CB1+140} {Y(52)}l8 -10', GR, 1.6)
# labels (right of the drawing)
LX = 252
def lab(y, x2, y2, a, b):
    s.lead(LX - 4, y - 4, x2, y2); s.t(LX, y, a, 12.5, INK, 600); s.t(LX, y + 15, b, 12, GR)
lab(40, SX + 11, Y(1532), 'collar, F688ZZ flange up:', 'the screw hangs from the top')
lab(80, 104, Y(1500) + 28, 'magnet catch: 8 x 3 disc', 'on the hanger, loose M4 screw')
lab(120, 144, Y(1500) + 10, 'top switch: home, trips', '3 above the top position')
lab(160, 88, Y(1500) + 2, 'top pads: 2 mm rubber,', 'hard stop 6 above top')
lab(200, CB1 + 4, Y(1458), 'cart plate 77 mm, 4 V wheels', 'in the channel, nut block')
s.t(LX, 244, 'T8 screw, 8 mm lead, 1500 long;', 12, INK); s.t(LX, 259, 'travel 1350 mm; 8 wall brackets', 12, GR)
lab(300, CB1 + 120, Y(88), 'pick-up: gondola floor', '1061 above the floor (model)')
lab(344, 144, Y(61.85), 'bottom switch: over-travel,', '3 below the pick-up; pads')
lab(388, CB1 + 120, Y(54), 'catch tray, option E', 'fixed to the C-beam')
lab(432, SX + 9, Y(20), 'F688ZZ and coupler 5 to', '8 mm in the bottom tower')
lab(476, SX + 30, Y(-30), 'NEMA 17, 48 long, shaft up;', 'motor 915 to 963 above floor,'); s.t(LX, 506, 'printed cover down to 909', 12, GR)
s.t(0, 584, 'C-beam 973 to 2473 above the floor in the model', 12, GR); s.t(0, 600, '(rail top 2400). Not to scale.', 12, GR)

parts = [('C-beam 40 x 80 x 1500', st('designed'), 'to buy; purchase approved'), ('Cart plate with 4 mini V wheels', st('bought'), 'on hand'),
         ('T8 lead screw, 8 mm lead, 1500', st('designed'), 'to buy'), ('Anti-backlash nut block', st('unknown'), 'may be on the cart; lead to check'),
         ('NEMA 17, taken as 2.0 A, 0.59 N.m', st('bought'), 'on hand; label not read'), ('Limit switches, lever type', st('bought'), 'on hand; count not stated'),
         ('Magnet catch, pads, bearings, coupler', st('designed'), 'to buy; coupler possibly on hand')]
t1 = table(['Part', 'Status', ''], parts, (196, 82, None))
hold = [('Run, 0.5 A RMS', 'margin 5.6 on torque; 108 N stall on a stop'), ('Homing, 0.3 A', '65 N stall on the top pads'),
        ('Can aboard, driver on, 0.15 A', 'margin 10 to 13 against back-drive'),
        ('Top, empty, motor off', 'magnet 6 to 9 N against 3.33 N: margin 1.8 to 2.7'),
        ('Full can, motor off', 'margin 3.2 to 4.0 with detent; 0.8 to 1.0 on friction alone')]
t2 = table(['State', 'Result (estimate)'], hold, (196, None))
lead = [('Self-locking', 'yes', 'at friction 0.20 only', 'no (needs 0.35)'), ('Time for 1350 mm', '180 s', '90 s', '45 s'),
        ('Status', 'not recommended', 'fallback', 'designer&rsquo;s choice, 23 December')]
t3 = table(['Lead', '2 mm', '4 mm', '8 mm'], lead, (104, 108, 112, None))
# conditions of the host for a wall lift without a brake: check boxes
c = S(506, 56)
def cb(x, txt, sub, mark):
    col = {'y': GN, 'n': RD, 'q': AMD}[mark]
    c.r(x, 6, 18, 18, '#fff', col, 1.6)
    if mark == 'y': c.p(f'M{x+4} 15l4 5l7 -10', GN, 2.2)
    elif mark == 'n': c.p(f'M{x+4} 10l10 10M{x+14} 10l-10 10', RD, 2.2)
    else: c.t(x + 9, 20, '?', 13, AMD, 600, 'middle', 0)
    c.t(x + 24, 19, txt, 12.5, INK, 600); c.t(x + 24, 35, sub, 12, GR);
cb(0, 'Fixed tray', 'met, by the designer', 'y'); cb(166, 'Drop test, full can', 'promised, not run', 'n'); cb(340, 'Lifts off by hand', 'to be explained', 'q')
c.t(0, 52, 'Brake: none chosen; Rev H has no brake output; brake motor about $47 USD each (designer).', 12, GR)
drop = ul(['<b>Upper bound if the screw runs away:</b> 577 mm/s, 1.4 J at the bottom, over 1 kN if stopped in 1 mm: not acceptable. Test T5 (supply pulled with a full can, at the top and part way down) must pass first; not run.',
           '<b>Fallbacks named by the designer:</b> 4 mm lead, or a relay that shorts the motor windings when the supply drops.'])
right = ('<h2 style="margin-top:0">Parts <span>DESIGNED = to buy: the lift cannot be built or tested (T5) until bought</span></h2>' + t1 + '<h2 style="margin-top:4px">Holding by State</h2>' + t2 + '<h2 style="margin-top:4px">Lead Screw</h2>' + t3
         + '<h2 style="margin-top:4px">Power Loss With a Full Can</h2>' + drop + '<h2 style="margin-top:4px">Host&rsquo;s Conditions Without a Brake</h2>' + c.html())
body = f'<div class="row" style="gap:18px">{s.html()}<div style="flex:1">{right}</div></div>'
foot = ("Rule in the design: driver on at 0.15 A whenever a can is aboard; driver off only at the top with the gondola empty. "
        "Rail at about 2300 mm (planning): the designer drafted the whole lift 100 mm lower, or travel 1250 mm (42 s); not re-checked. "
        "Sources: lift designer's wall lift and lift kit files (draft, 26 December), statements and price list of 27 December; host decision of 25 December.")
finish(__file__, land('Wall Lift: Drive, Hold and Drop', body, foot=foot))
