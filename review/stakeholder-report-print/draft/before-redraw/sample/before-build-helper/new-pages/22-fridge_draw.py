"""Draws 22-fridge.html, three pages on the fridge.   Run: python -I 22-fridge_draw.py
Geometry in mm read from the designer's front view (issue 172): box 285 x 1018. 10 s per can: allowance in lift-design/waiting-with-can.md section 9."""
import math, os, runpy
K_ = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_kit.py')); Page, write = K_['Page'], K_['write']
INK, GR, LG, BL, RD = (K_[k] for k in ('INK', 'GR', 'LG', 'BL', 'RD')); K = INK; B = BL
X = lambda p: (p - 150)*.4612
Y1 = lambda p: 172.6 + p*.4595
Y2 = lambda p: 560.4 + p*.4595
cans = [(X(x), Y1(y)) for x, y in [(349,69),(491,90),(631,127),(550,246),(406,258),(285,337),(402,421),(546,431),(566,574),(423,595),(285,635),(367,753),(511,765),(630,845)]]
cans += [(X(x), Y2(y)) for x, y in [(512,95),(367,108),(351,251),(494,270),(630,317),(543,431),(398,441),(285,530),(409,603),(553,619)]]
assert len(cans) == 24
left = [(Y1(72),Y1(150)),(Y1(409),Y1(487)),(Y1(746),Y1(824)),(Y2(254),Y2(331)),(Y2(591),Y2(668))]
right = [(Y1(240),Y1(318)),(Y1(578),Y1(655)),(Y2(86),Y2(161)),(Y2(423),Y2(500))]
BX, BY = 205.7, 913.3
def can(x, y, hot=False): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="32.3" fill="{"#f6b73c" if hot else "#cfe0f5"}" stroke="{"#9a6206" if hot else "#4a6fa5"}" stroke-width="1.6"/>'
def barrel(ang):                                   # 0: pocket faces the outlet; -95: pocket faces up
    px, r, R = 16., 34., 38.; x = (R*R - r*r + px*px)/(2*px); h = math.sqrt(max(0, R*R - x*x))
    return f'<g transform="translate({BX} {BY}) rotate({ang})"><path d="M{x:.2f} {-h:.2f}A{R} {R} 0 1 0 {x:.2f} {h:.2f}A{r} {r} 0 {1 if x > px else 0} 1 {x:.2f} {-h:.2f}Z" fill="#4d5260" stroke="{K}"/></g>'
def flap(deg):
    t = math.radians(deg); return f'<path d="M247.6 878.8L{247.6+75*math.sin(t):.1f} {878.8+75*math.cos(t):.1f}" stroke="#12873f" stroke-width="5" stroke-linecap="round"/><circle cx="247.6" cy="878.8" r="3" fill="{K}"/>'
def scene(cs, ang, fl):
    s = '<rect x="0" y="0" width="285" height="1018" fill="#f3dba6" stroke="#6c6d6f" stroke-width="2.5"/><rect x="30" y="55" width="225" height="918" fill="#eaf4fd" stroke="#6c6d6f"/><rect x="253" y="879" width="33.5" height="77" fill="#eaf4fd"/>'
    s += '<rect x="295" y="-170" width="110" height="1255" fill="#f1f1f3"/><path d="M297 -170V811M297 957V1085" stroke="#6c6d6f" stroke-width="5"/><path d="M405 -170V1085" stroke="#6c6d6f" stroke-width="3"/>'
    for k, r in left: s += f'<path d="M30 {k:.1f}L92 {r+1:.1f}L30 {r:.1f}Z" fill="{K}"/><path d="M30 {r:.1f}L{175 if r < 860 else 170} {r+8.5:.1f}" stroke="{K}" stroke-width="4"/>'
    for k, r in right: s += f'<path d="M255 {k:.1f}L193 {r+1:.1f}L255 {r:.1f}Z" fill="{K}"/><path d="M255 {r:.1f}L109 {r+8.6:.1f}" stroke="{K}" stroke-width="4"/>'
    s += '<rect x="238.5" y="791" width="16.5" height="88" fill="#9a9ca3"/>' + barrel(ang) + ''.join(can(*c) for c in cs)
    return s + f'<path d="M222.3 950L300 956.4" stroke="{K}" stroke-width="4"/><path d="M303 957L351 960L397 957V886H402V965H303Z" fill="{B}"/>' + fl

# ---- page 1: what it is
p = Page('THE FRIDGE (COLD-01)', ['Stores 24 cans at A and hands them, one at a time, to the loading lift.'],
         ['Proposed design, not constructed or tested. Front view with the door removed, to scale except the small fridge on top.'])
S, X0, Y0 = .455, 372, 178; px = lambda x: X0 + x*S; py = lambda y: Y0 + y*S
p.add(f'<g transform="translate({X0} {Y0}) scale({S})">' + scene(cans[:-1], 0, flap(14.5)) + can(*cans[-1], True)
      + f'<rect x="10" y="-165" width="265" height="162" fill="#fff" stroke="{B}" stroke-width="4" stroke-dasharray="14 9"/></g>')
p.t(px(142), py(-82) + 7, 'cooling', 19, BL, 600, 'middle')
p.arrow(f'M{px(351):.1f} {py(840):.1f}V{py(560):.1f}', 5)
def L(y, h, sub, tx, ty): p.lead(262, y - 6, tx, ty); p.lab(20, y, h, sub, z=20)
def Rr(y, h, sub, tx, ty): p.lead(642, y - 6, tx, ty); p.lab(650, y, h, sub, z=20)
L(150, 'Small fridge on top', ['a complete unit, not selected', 'yet; its cold air is led down'], px(10), py(-60))
L(320, '24 cans', ['roll down nine ramps by gravity'], px(cans[7][0] - 30), py(cans[7][1]))
L(470, 'Clear door in front', ['opened by hand to refill'], px(12), py(650))
Rr(320, 'Loading lift', ['takes the can up to the train'], px(405), py(300))
Rr(505, 'Flap', ['pushed open by the can,', 'keeps the cold in'], px(262), py(925))
Rr(604, 'Barrel', ['lets out one can at a time,', 'see the next page'], px(212), py(948))
P1 = p

# ---- page 2: one can
p = Page('HOW DOES ONLY ONE CAN COME OUT?', ['The barrel has one pocket. It takes one can, turns, and holds all others back.'],
         ['Time for one can: approximately 10 s, an assumption. Not constructed or tested. Enlarged from the lower end of the fridge.'])
def arc(a0, a1, rad=50):
    q = lambda t: (BX + rad*math.cos(math.radians(t)), BY + rad*math.sin(math.radians(t))); (x0, y0), (x1, y1) = q(a0), q(a1)
    return f'<path d="M{x0:.1f} {y0:.1f}A{rad} {rad} 0 0 {1 if a1 > a0 else 0} {x1:.1f} {y1:.1f}" fill="none" stroke="{B}" stroke-width="5" marker-end="url(#ab)"/>'
C1 = [(186, 844.8), (119.4, 837.5)]
fr = [scene([(171, 840.5), (105, 836.4)], -95, flap(14.5)) + can(206, 897, True) + arc(100, 190),
      scene(C1, 0, flap(75.6)) + can(275, 919.4, True) + arc(190, 100) + f'<path d="M318 921H352" stroke="{B}" stroke-width="5" marker-end="url(#ab)"/>',
      scene(C1, 0, flap(14.5)) + can(351, 926, True) + f'<path d="M351 886V822" stroke="{B}" stroke-width="6" marker-end="url(#ab)"/>']
cap = [('Take', 'The pocket turns up.', 'One can drops in.'), ('Release', 'The pocket turns to the outlet.', 'The can rolls through the flap.'), ('Confirm', 'A sensor sees the can on the', 'cart. Only then does it rise.')]
W, H = 312, 250; vw = 300; vh = vw*H/W
for i in range(3):
    x, y = i*344, 130
    p.add(f'<svg x="{x}" y="{y}" width="{W}" height="{H}" viewBox="112 {1000-vh:.1f} {vw} {vh:.1f}">{fr[i]}</svg>'); p.r(x, y, W, H, 'none', '#b9bbc2', 1.2)
    p.num(x + 16, y + H + 42, i + 1); p.lab(x + 44, y + H + 49, cap[i][0], cap[i][1:], z=21)
    if i < 2: p.arrow(f'M{x+W+7} {y+H/2}h14', 4, GR)
p.t(0, 560, '**No can seen on the cart:** no second can is released, the order is held and an operator is called.', 18)
P2 = p

# ---- page 3
p = Page('WHAT STOPS THE FRIDGE, AND WHAT IS STILL OPEN?', ['As designed, it releases no can unless the lift is ready below. The cabinet is still too wide for its place.'],
         ['Proposed design, not constructed or tested. Checked in a computer model: 29 of 30 checks passed.', 'Purchased so far: controls and hardware, $155.'])
y = p.points(0, 118, 'What Stops It', [('No lift cart at the outlet', 'the barrel cannot turn'), ('Fridge door or lift guard open', 'the barrel cannot turn'), ('Emergency stop at A', 'motor off, a brake holds the barrel')], dy=68)
p.r(1, y + 6, 459, 76, '#fdf1f2', RD, 1.8, 6); p.t(18, y + 38, 'The fridge stays energized (120 V)', 19, RD, 600); p.t(18, y + 64, 'after every stop. Unplug it before reaching in.', 17)
p.points(520, 118, 'Still Open', [('Too wide: 285 mm (11 1/4 in)', 'approximately 248 mm (9 3/4 in) is free, to be measured'), ('A full stack can turn the motor', 'the check that failed; gear and brake not selected'), ('Small fridge: not selected', '4 °C (39 °F) at the cans to be confirmed'), ('Refilling', 'who refills, and how the cans are counted')], RD, dy=72)
write('22-fridge.html', [P1, P2, p])
