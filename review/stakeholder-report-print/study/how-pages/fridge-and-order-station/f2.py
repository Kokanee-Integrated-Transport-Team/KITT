"""Pair 2: one can at a time."""
from scene import *
import barrel_curve as bc
C1 = [(186, 844.8), (119.4, 837.5)]
def frame(s, x, y, w, h, vx, vy, k, cs, ang, fl, extra=''):
    s.add(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vx} {vy} {w/k:.1f} {h/k:.1f}">' + scene(cs, ang, fl) + extra + '</svg>'); s.r(x, y, w, h, 'none', '#b9bbc2', 1.1)
def arc(a0, a1, rad=48, c=INK):
    q = lambda t: (BX + rad*math.cos(math.radians(t)), BY + rad*math.sin(math.radians(t))); (x0, y0), (x1, y1) = q(a0), q(a1)
    return f'<path d="M{x0:.1f} {y0:.1f}A{rad} {rad} 0 0 {1 if a1 > a0 else 0} {x1:.1f} {y1:.1f}" fill="none" stroke="{c}" stroke-width="4" marker-end="url(#ma)"/>'
MK = '<defs><marker id="ma" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2f3034"/></marker></defs>'
def a():
    s = S(960, 344); s.add(MK); K, FX, FY, W, H, VX, VY = 1.12, 118, 4, 356, 268, 92, 776
    px = lambda x: FX + (x - VX)*K; py = lambda y: FY + (y - VY)*K
    frame(s, FX, FY, W, H, VX, VY, K, C1, 0, flap(14.5))
    s.t(FX, FY + H + 17, 'At rest (\u201chome\u201d): pocket towards the outlet, brake on. +: axis', 12.5, INK, 600)
    def L(y, head, sub, tx, ty): s.t(0, y, head, 12.5, INK, 600); s.tt(0, y + 15, sub, 12, dy=14.5, head=0); s.lead(108, y - 4, tx, ty)
    L(22, 'Waiting can', ['rests on the', 'round back'], px(175), py(838)); L(92, 'Last ramp', ['4\u00b0'], px(140), py(874.5)); L(150, 'Barrel', ['\u00d8 76, 144 long,', 'printed PETG'], px(180), py(925)); L(224, 'Pocket', ['mouth 68, for a', 'can of \u00d8 66.2'], px(222), py(934))
    xr = 486
    def Rr(y, head, sub, tx, ty): s.t(xr, y, head, 12.5, INK, 600); s.tt(xr, y + 15, sub, 12, dy=14.5, head=0); s.lead(xr - 4, y - 4, tx, ty)
    Rr(22, 'Block', ['keeps the can', 'off the outlet'], px(250), py(835)); Rr(92, 'Flap', ['11 g, hangs', 'on its seat'], px(255), py(905)); Rr(162, 'Outlet ramp', ['5\u00b0'], px(275), py(954)); Rr(224, 'Cart', ['of the loading', 'lift, at the', 'bottom'], px(385), py(959))
    # three small frames
    k2, w2, h2, y2 = .76, 118, 152, 4
    fr = [(C1[:1] and [(171, 840.5), (105, 836.4)], -95, flap(14.5), can(*bc_seat(), 1) + arc(100, 190), 'Load', ['back 95\u00b0, one', 'can drops in']),
          ([(186, 844.8), (119.4, 837.5)], -41, flap(14.5), can(BX + 16*math.cos(math.radians(41)), BY - 16*math.sin(math.radians(41)), 1) + arc(190, 135), 'Shut', ['after 52\u00b0 the', 'others are held']),
          (C1, 0, flap(75.6), can(275, 919.4, 1) + '<path d="M312 921H334" stroke="#2f3034" stroke-width="4" marker-end="url(#ma)"/>', 'Release', ['forward 95\u00b0,', 'the can rolls'])]
    for i, (cs, ang, fl, ex, h, sub) in enumerate(fr):
        x = 582 + i*130; frame(s, x, y2, w2, h2, (112, 122, 182)[i], 802, k2, cs, ang, fl, ex); s.n(x + 9, y2 + h2 + 17, i + 1); s.t(x + 24, y2 + h2 + 21.5, h, 12.5, INK, 600); s.tt(x, y2 + h2 + 41, sub, 12, head=0)
    s.t(582, 236, '**Why no second can:** while the pocket is open upward,', 12.5); s.t(582, 251, 'the first can fills it. Before it opens towards the outlet,', 12.5); s.t(582, 266, 'the round back has closed the way for the next one.', 12.5)
    T = table(['', 'What happens', 'How it works, with the sum', 'Takes', 'Proof'], [
      ['1', 'Barrel turns back 95\u00b0', 'The step motor turns it through a 3:1 gear. From 43\u00b0 on, the waiting can slides over the edge of the pocket and drives the barrel by itself. It sinks 53 mm in all, the last 17 mm in free fall (0.07 J).', 'not known yet', 'switch \u201cload\u201d'],
      ['2', 'Barrel turns forward', 'For the first 52\u00b0 the next can lies on the can in the pocket, then on the round back. The weight of the can in the pocket now helps the motor.', 'not known yet', 'switch \u201chome\u201d'],
      ['3', 'Can rolls out', 'On 5\u00b0 it covers 130 mm. It lifts the flap from 15\u00b0 to 80\u00b0: this needs 0.09 N at most, its push is 0.26 N. It reaches the cart with 0.31 to 0.37 m/s.', '0.6 s', 'outlet switch free'],
      ['4', 'Lift confirms', 'The can presses a switch on the cart. Only then may the cart rise. The next can comes only once the empty cart is back at the bottom.', '1 s steady', 'switch \u201ccan on cart\u201d']], (20, 128, 560, 96, 156))
    B = ul(['<b class="rd">Weak point, step 1:</b> with a full box the cans turn the barrel with up to 0.92 Nm; the motor alone holds 0.59 Nm. It would be thrown round and lose its count. With the 3:1 gear it holds 1.77 Nm.', '<b>At rest nothing pushes:</b> the waiting can presses on the round back, straight towards the axis. That gives no turning force; only a stroke cut off half way needs the brake.'])
    B2 = ul(['<b>Power failure:</b> a spring brake on the motor shaft holds 0.5 Nm x 3 = 1.5 Nm. No can comes out by itself.', '<b>No can seen on the cart:</b> no second try. The order is held and an operator is called.', '<b>Why the motor stands outside:</b> no heat and no water at the motor. A 5 mm stainless shaft passes through the foam at the back.', '<b>Hard stops at both ends:</b> a barrel that slips on the back stroke turns towards \u201cload\u201d, away from release.'])
    return page('How does only one can come out?', 'A barrel with one pocket turns back by 95\u00b0, takes one can and turns forward again. Its round back holds all the others. Allowed for one can: 10 s.',
        s.at(0, 48) + box(0, 350, 960, T) + box(0, 520, 465, B) + box(495, 520, 465, B2), NEXT + 'Front view, to scale, mm. Designer\u2019s model: 29 of 30 checks passed; the failed one is the torque in step 1. 0.92 Nm without friction, 0.4 Nm with. Gear and brake: recommended, not selected. 10 s: allowance. Nothing constructed or tested.')
def bc_seat(): return BX + 16*math.cos(math.radians(-95)), BY + 16*math.sin(math.radians(-95))
def b():
    g = S(470, 236); x0, y0, W, H = 40, 24, 404, 172; fx = lambda d: x0 + d/95*W; fy = lambda q: y0 + (1.9 - q)/1.9*H
    for v in (0, .5, 1, 1.5): g.l(x0, fy(v), x0 + W, fy(v), LG, .8); g.t(x0 - 6, fy(v) + 4, f'{v:g}', 12, GR, 400, 'end')
    for d in (0, 20, 40, 60, 80, 95): g.t(fx(d), y0 + H + 16, f'{d}\u00b0' + (' load' if d == 95 else ' home' if d == 0 else ''), 12, GR, 400, 'middle')
    g.t(0, 12, 'Nm at the barrel', 12, GR); pts = [(d, max(0, q)) for d, q, _ in bc.curve(1)]; pts = [(0, 0)] + [p for p in pts if p[0] >= 42]
    f = .92/.342; g.p('M' + 'L'.join(f'{fx(d):.1f} {fy(q*f):.1f}' for d, q in pts), RD, 2.4); g.p('M' + 'L'.join(f'{fx(d):.1f} {fy(q*.4/.342):.1f}' for d, q in pts), RD, 1.6, dash='6 4'); g.p('M' + 'L'.join(f'{fx(d):.1f} {fy(q):.1f}' for d, q in pts), AMD, 1.8)
    for v, tx, c in ((1.77, 'motor with 3:1 gear, 1.77', INK), (1.5, 'brake with 3:1 gear, 1.50', GN), (.59, 'motor alone, 0.59', INK)): g.l(x0, fy(v), x0 + W, fy(v), c, 1.8); g.t(x0 + 6, fy(v) + (15 if v == 1.5 else -5), tx, 12.5, c, 600)
    g.t(fx(77), fy(1.03), 'full box, no friction: 0.92', 12.5, RD, 600, 'middle'); g.t(fx(39), fy(.38), 'full box, with friction: 0.4', 12, RD, 400, 'end'); g.lead(fx(39) + 3, fy(.41), fx(64), fy(.29), RD); g.t(fx(39), fy(.17), 'one can, no friction: 0.34', 12, AMD, 400, 'end'); g.lead(fx(39) + 3, fy(.2), fx(58), fy(.14), AMD)
    # drive train
    d = S(476, 206); y = 84
    d.r(4, y - 24, 40, 48, '#fff', BL, 1.3); d.tt(24, y - 2, ['spring', 'brake'], 12, BL, 'middle', head=0); d.r(58, y - 28, 58, 56, INK, INK, 1, 3); [d.t(87, y - 2 + 15*i, q, 12, '#fff', 600, 'middle', 0) for i, q in enumerate(('step', 'motor'))]; d.r(44, y - 2.5, 14, 5, '#fff', INK, 1)
    d.r(116, y - 2.5, 26, 5, '#fff', INK, 1); d.r(134, y - 10, 12, 20, LG, INK, 1.1); d.r(134, y + 10, 12, 56, LG, INK, 1.1); ys = y + 38
    d.r(146, ys - 2.5, 214, 5, '#fff', INK, 1); d.r(166, ys - 14, 8, 28, '#fff', INK, 1.1); d.r(182, ys - 14, 8, 28, '#fff', INK, 1.1); d.r(200, ys - 8, 22, 16, GR, INK, 1)
    d.r(236, 26, 20, 164, FOAM, GR, 1); d.p('M236 26V190M256 26V190', GR, 1); d.r(262, ys - 32, 122, 64, '#8a8d97', INK, 1.2); d.r(268, ys - 32, 110, 25, AIR, INK, 1); d.t(323, ys + 14, 'barrel, 144', 12.5, '#fff', 600, 'middle', 0); d.r(384, ys - 4, 22, 8, '#fff', INK, 1); d.r(392, ys - 15, 11, 30, LG, INK, 1.1)
    d.t(87, 28, '1.8\u00b0 per step', 12, INK, 400, 'middle'); d.t(140, y - 18, 'gear 3:1', 12.5, INK, 600, 'start'); d.lead(160, 158, 170, ys + 13); d.t(110, 171, 'two cams,', 12); d.t(110, 185, 'two switches', 12); d.lead(205, 60 - 2, 211, ys - 8); d.t(170, 40, 'flexible', 12); d.t(170, 54, 'coupling', 12)
    d.t(246, 18, 'back wall', 12, GR, 400, 'middle'); d.t(20, 200, 'warm, dry side', 12, GR); d.t(323, 200, 'cold side', 12, GR, 400, 'middle'); d.lead(424, 62, 399, ys - 14); d.tt(404, 28, ['bushing, or', 'ball bearing', '608'], 12, head=0)
    X = table(['Holding torque at the barrel and safety', '', 'full box, 0.92 Nm', 'tower, 1.06 Nm'], [
      ['Motor, 0.59 Nm, no gear', '0.59 Nm', '<b class="rd">0.64</b>', '<b class="rd">0.56</b>'], ['Brake, 0.5 Nm, no gear', '0.50 Nm', '<b class="rd">0.54</b>', '<b class="rd">0.47</b>'], ['Motor with 3:1 gear', '1.77 Nm', '1.9', '1.7'], ['Brake with 3:1 gear', '1.50 Nm', '<b class="gn">1.6</b>', '1.4']], (210, 60, 100, 100), (1, 2, 3))
    N = ul(['<b>Where the torque comes from:</b> torque = weight x sinking per angle. At 71\u00b0 one can (3.83 N) sinks 1.55 mm per degree: 3.83 N x 0.089 m = 0.34 Nm. This sum from the drawing and the designer\u2019s own model agree.',
            '<b>Why 24 cans push like 2.6:</b> 0.92 / 0.35 Nm per can. The ramps carry the others. In the upright test tower, 3 cans push with 1.06 Nm.',
            '<b>Smallest gear for the brake:</b> 0.92 / 0.5 = 1.9 : 1. With 3:1, one full step of the motor turns the barrel 0.6\u00b0; a stroke of 95\u00b0 is 158 steps.',
            '<b>Cams on the barrel shaft,</b> not on the motor: a slipping gear is then seen (recommended).'])
    ch = S(470, 128); cx = 118; cw = 340; cols = {'home': 0, 'back': 1, 'load': 2, 'fwd': 3, 'roll': 4, 'conf': 5}; xs = [cx, cx + 44, cx + 128, cx + 164, cx + 248, cx + 296, cx + cw]
    for x in xs[1:-1]: ch.l(x, 16, x, 122, LG, .9)
    for i, t in enumerate(('rest', 'back', 'load', 'forward', 'rolls', 'proof')): ch.t((xs[i] + xs[i+1])/2, 11, t, 12, GR, 400, 'middle')
    bars = [('brake released', [(1, 4)], GN), ('motor current', [(.85, 4.3)], GR), ('\u201chome\u201d pressed', [(0, 1.08), (3.92, 6)], BL), ('\u201cload\u201d pressed', [(1.94, 3.06)], BL), ('can on cart', [(4.95, 6)], AM)]
    at = lambda v: xs[int(v)] + (v - int(v))*(xs[min(int(v) + 1, 6)] - xs[int(v)]) if v < 6 else xs[6]
    for i, (n, sp, c) in enumerate(bars):
        yy = 20 + i*21; ch.t(0, yy + 12, n, 12.5)
        for u, v in sp: ch.r(at(u), yy + 1, at(v) - at(u), 13, c)
    F = table(['What fails', 'How it is noticed', 'What happens then'], [
      ['Barrel thrown round', '\u201cload\u201d closes too early by step count', 'hard stop; next stroke starts from the switch'],
      ['Two cans at once', 'mouth of 68 mm holds one can of 66.2 mm', 'dented cans: to be tested'],
      ['Flap sticks (ice, beer)', 'outlet switch stays pressed', 'no next can; operator. Spare push: 0.26 \u2212 0.09 = 0.17 N'],
      ['Can does not drop in', '\u201ccan on cart\u201d stays open for 30 s', 'order held; operator'],
      ['Both switches, or none', 'step count without its switch', 'motor off, brake on, message']], (130, 160, 180))
    TT = ul(['<b>Test 1:</b> motor and brake without power, full box: spring scale at every angle. Pass: brake holds 1.5 Nm, barrel still.', '<b>Test 2:</b> 1, 2, 3, then 24 cans, 100 cycles each: one can per cycle, no lost step.', '<b>Test 3:</b> can wet and cold; flap force on a scale.'])
    return page('How does only one can come out? In detail', 'The critical moment is the last half of the back stroke, when the cans push the barrel. It decides gear, brake and motor.',
        box(0, 50, 470, '<h2>Torque during the back stroke</h2>') + g.at(0, 66) + box(490, 50, 470, '<h2>Drive, seen from the side <span>not to scale</span></h2>') + d.at(486, 62) + box(490, 272, 470, X) + box(490, 376, 470, N) +
        box(0, 310, 470, '<h2>Order of one cycle <span>not to scale in time</span></h2>') + ch.at(0, 326) + box(0, 452, 470, F) + box(490, 552, 470, '<h2>Tests</h2>' + TT), 'Torque curve: calculated from the designer\u2019s front view for one can without friction (peak 0.342 Nm), scaled to the full-box figures 0.92 and 0.4 Nm. Safety = holding torque / load. Can 0.39 kg, assumed. Nothing is constructed or measured.')
