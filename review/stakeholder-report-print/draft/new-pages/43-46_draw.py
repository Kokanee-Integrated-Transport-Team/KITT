# Draws 43-lifts.html and 46-backing.html (one question per page) into new-pages/ and chapters/. python -I 43-46_draw.py
import io, os
D = os.path.dirname(os.path.abspath(__file__))
GREEN, RED, BLUE, INK, GR, LINE, PALE = '#12863c', '#c8102e', '#0000dd', '#2f3034', '#6c6d6f', '#b4b6bb', '#eeeff1'
FONT = "D-DIN,Bahnschrift,'Segoe UI',sans-serif"
def T(x, y, s, fs=18, b=0, c=INK, a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>\n'
def L(x, y, ls, fs=18, c=INK, a='start', lh=23, b=0): return ''.join(T(x, y + i * lh, s, fs, b, c, a) for i, s in enumerate(ls))
def P(d, c=INK, w=2, f='none', x=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {x}/>\n'
def R(x, y, w, h, f='#fff', c=GR, sw=1.6, r=3, x2=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}" {x2}/>\n'
def C(x, y, r, f='#fff', c=GR, sw=1.6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>\n'
def arrow(x1, y1, x2, y2, c=INK, w=4):
    import math
    a = math.atan2(y2 - y1, x2 - x1); s = 3.2 * w; bx, by = x2 - s * math.cos(a), y2 - s * math.sin(a); px, py = -math.sin(a) * s * .55, math.cos(a) * s * .55
    return P(f'M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}', c, w) + f'<path d="M{x2:.1f} {y2:.1f}L{bx+px:.1f} {by+py:.1f}L{bx-px:.1f} {by-py:.1f}z" fill="{c}"/>\n'
def dim(x1, x2, y, s, c=GR):
    m = (x1 + x2) / 2; w = len(s) * 3.7 + 8
    return P(f'M{x1} {y-6}V{y+6}M{x2} {y-6}V{y+6}', c, 1.4) + P(f'M{x1} {y}H{m-w:.1f}M{m+w:.1f} {y}H{x2}', c, 1.4) + T(m, y + 6, s, 17, 0, c, 'middle')
def head(q, ans): return T(0, 26, q.upper(), 26, 0, GR) + L(0, 62, ans, 20, INK, lh=26, b=1)
def note(ls): return ''.join(T(0, 704 - 23 * (len(ls) - 1 - i), s, 17, 0, GR) for i, s in enumerate(ls))
def page(q, ans, body, foot):
    ans = [ans] if isinstance(ans, str) else ans
    t = q.replace('&', '&amp;')
    return (f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}">'
            f'<title>{t.upper()}</title>\n<rect width="1000" height="715" fill="#fff"/>\n' + head(q, ans) + body + note(foot) + '</svg></section>\n')
# table: xs = column starts, hd = headings, rows = lists of cells; a cell is a string, a list of lines, or (colour, string)
def table(y, xs, hd, rows, rh=56, b0=1, fs=18, hy=30):
    o = ''.join(L(x, y - 23 * (len(h) - 1 if isinstance(h, list) else 0), h if isinstance(h, list) else [h], 17, GR) for x, h in zip(xs, hd)); y += 14
    o += P(f'M0 {y}H1000', LINE, 1.6)
    for r in rows:
        n = max(len(c) if isinstance(c, list) else 1 for c in r); H = max(rh, 23 * n + 20)
        for i, (x, c) in enumerate(zip(xs, r)):
            col = INK
            if isinstance(c, tuple): col, c = c
            c = c if isinstance(c, list) else [c]
            for j, q in enumerate(c):
                cc, q = q if isinstance(q, tuple) else (col, q); o += T(x, y + H / 2 + 6 - 11.5 * (len(c) - 1) + 23 * j, q, fs, (i == 0 and b0) or cc != INK, cc)
        y += H; o += P(f'M0 {y}H1000', '#dfe0e3', 1.2)
    return o
# ---- side view pictures
def wheels(xs, y, r): return ''.join(C(x, y - r, r, GR, GR, 0) for x in xs)
def car(x, y, k, can=0, w=225):   # flat car, left end x, top of rail y, k px per mm
    o = wheels([x + k * a for a in (28, 52, w - 52, w - 28)], y, 6.5 * k) + R(x + 3 * k, y - 21 * k, (w - 6) * k, 9 * k, '#d9dade', GR, 1.4, 1)
    o += R(x + 6 * k, y - 54 * k, 5 * k, 33 * k, '#d9dade', GR, 1.2, 0) + R(x + (w - 11) * k, y - 54 * k, 5 * k, 33 * k, '#d9dade', GR, 1.2, 0)
    if can: o += can_(x + w / 2 * k, y - 21 * k, k)
    return o
def can_(cx, y, k, dash=0, c=INK): return R(cx - 61 * k, y - 62 * k, 122 * k, 60 * k, '#fff', c, 2.4, 8 * k, 'stroke-dasharray="6 5"' if dash else '')
def loco(x, y, k, left=0):       # nose to the right, or to the left
    pts = [(4, 12), (4, 40), (24, 40), (24, 58), (178, 58), (178, 66), (214, 66), (214, 42), (237, 42), (237, 12)]
    d = 'M' + 'L'.join(f'{(x + (241 - a if left else a) * k):.1f} {y - b * k:.1f}' for a, b in pts) + 'z'
    return wheels([x + k * a for a in (26, 46, 66, 175, 195, 215)], y, 6.5 * k) + P(d, GR, 1.4, '#c9cbd0')
def box(x, y, k, w=214): return wheels([x + k * a for a in (24, 44, w - 44, w - 24)], y, 6.5 * k) + R(x + 3 * k, y - 60 * k, (w - 6) * k, 48 * k, '#fff', GR, 1.6, 1)
def arm(x, y, k, up=1, c=INK):
    if up: return R(x - 4, y - 34 * k, 8, 34 * k, '#d9dade', GR, 1.2, 0) + P(f'M{x} {y-34*k:.1f}V{y-125*k:.1f}', RED, 5) + P(f'M{x} {y-34*k:.1f}V{y-125*k:.1f}', '#fff', 5, x='stroke-dasharray="7 7"') + P(f'M{x-2.5} {y-34*k:.1f}V{y-125*k:.1f}M{x+2.5} {y-34*k:.1f}V{y-125*k:.1f}', GR, .8)
    return R(x - 5, y - 34 * k, 10, 34 * k, '#d9dade', GR, 1.2, 0) + C(x, y - 17 * k, 7, RED, '#fff', 2.5)
def track(x1, x2, y, c, w=6): return P(f'M{x1} {y+w/2}H{x2}', c, w)

# ================= 43 =================
def a1():
    o = ''; k = 1.3; y = 282
    for i in (0, 1):
        x0 = i * 530; X = lambda m: x0 + 30 + (m - 90) * k; cx = X(193); s0, s1 = X(248), X(358); mx = (s0 + s1) / 2; c = (GREEN, RED)[i]
        o += T(x0, 118, ('The train may move', 'The lift may move')[i], 21, 1)
        o += R(s0, 142, s1 - s0, 340, PALE, PALE, 0, 0) + P(f'M{s1:.1f} 142V482M{s0:.1f} {y+4}V482', GR, 3.5) + R(X(100), y + 7, X(242) - X(100), 11, '#d9dade', GR, 1.3, 0)
        if i == 0:
            o += endcar(cx, y, k, c, 0, 1); f = y + 150 * k * .82
            o += R(s0 + 7, f, s1 - s0 - 14, 8, INK, INK, 0, 0) + C(mx, f - 33 * k, 33 * k, '#f6b73c', '#9a6206', 2) + T(mx, f - 33 * k + 6, 'can', 18, 1, INK, 'middle')
            o += T(X(100), y + 48, 'track', 18, 0, GR) + T(s1 + 12, f - 60, 'cart waits', 18, 0, GR) + T(s1 + 12, f - 38, 'below the', 18, 0, GR) + T(s1 + 12, f - 16, 'track', 18, 0, GR)
        else:
            o += endcar(cx, y, k, c, 1); f = y - 24 * k; o += P(f'M{s0+5:.1f} {f+4:.1f}L{s1-8:.1f} {f-14:.1f}', INK, 7) + ghost(mx + 2, f - 40 * k, k)
            o += P(f'M{mx-12:.1f} {f-46*k:.1f}Q{(cx+mx)/2:.1f} {f-64*k:.1f} {cx+30:.1f} {y-68*k:.1f}', BLUE, 4) + f'<path d="M{cx+22:.1f} {y-63*k:.1f}l18 -7l-6 17z" fill="{BLUE}"/>'
            o += arrow(mx, 455, mx, y + 26, INK, 5) + T(X(100), y + 48, 'track', 18, 0, GR) + T(s1 + 12, y - 40, 'cart is at', 18, 0, GR) + T(s1 + 12, y - 18, 'the track', 18, 0, GR)
        o += onoff(x0 + 30, (('Track', ('on', 'off')[i], (GREEN, RED)[i]), ('Lift motor', ('off, the brake holds', 'on')[i], (RED, GREEN)[i])))
    o += P('M500 100V570', '#dfe0e3', 1.6)
    return page('What Keeps the Lift and the Train Apart?', 'The track and the lift motor never have power together. Wiring sees to it, not software.', o,
        ('Loading lift at A, seen along the track. Its shaft stands beside the track. The can and the cart at the top reach into the way of the train.', 'Off: the track at the lift has no power, so no locomotive can drive there.', 'Proposed design, not constructed or tested. If the drive belt breaks, the brake does not help: the can falls inside the closed shaft.'))
def a2():   # not used: 23-elev-load.html now has this page
    k = 1.38; y = 200; cx = 250; sx = cx + 55 * k; sw = 92 * k; o = ''
    o += R(60, y + 6, 235, 16, PALE, GR, 1.2, 0)                                  # shelf
    o += ''.join(R(cx + s * 8.3 * k - 3, y - 0, 6, 7, INK, INK, 0, 0) for s in (-1, 1))
    o += wheels([cx - 11, cx + 11], y, 8) + R(cx - 21 * k, y - 57 * k, 42 * k, 48 * k, '#c9cbd0', GR, 1.6, 4) + T(cx, y - 57 * k - 12, 'train passes', 18, 0, GR, 'middle')
    o += P(f'M{sx:.1f} {y}V590M{sx+sw:.1f} {y-70}V590', GR, 3)
    f = y + 150 * k; mx = sx + sw / 2
    o += R(sx + 7, f, sw - 14, 8, '#d9dade', GR, 1.4, 1) + C(mx, f - 33 * k, 33 * k, '#fff', INK, 2.6) + T(mx, f - 33 * k + 6, 'can', 18, 1, INK, 'middle')
    o += R(mx - 24, f + 52, 48, 26, BLUE, BLUE, 0, 3) + P(f'M{mx:.1f} {f+8:.1f}V{f+52:.1f}', GR, 3) + T(mx, f + 98, 'brake', 18, 1, BLUE, 'middle')
    ct = f - 66 * k; xx = sx - 34
    o += P(f'M{xx-12:.1f} {ct:.1f}H{mx-6:.1f}', GR, 1.2) + arrow(xx, (y + ct) / 2, xx, y + 24, GR, 2.4) + arrow(xx, (y + ct) / 2, xx, ct, GR, 2.4)
    o += T(xx - 14, (y + ct) / 2 + 9, '84 mm', 20, 1, INK, 'end') + T(xx - 14, (y + ct) / 2 + 31, '(3.3 in)', 18, 0, INK, 'end') + T(60, y + 48, 'track', 18, 0, GR)
    X = 555
    for i, (a, b) in enumerate((('It cannot rise under a train', ['The motor has no power while the track is on,', 'by wiring.']), ('It is held without power', ['A spring-applied brake holds cart and can.']), ('It does not wait for long', ['After 10 minutes the lift takes the can down.']))):
        yy = 160 + i * 96; o += T(X, yy, a, 20, 1, BLUE) + L(X, yy + 26, b)
    o += T(X, 462, 'Not solved yet', 20, 1, RED) + L(X, 488, ['A hand can reach into the lift opening at the track.', 'No unattended deliveries before this is solved.'])
    return page('How Can a Can Wait Under a Passing Train?', 'It waits in the lift shaft, just below the track, held by a brake.', o,
        ('Decided: a can may wait here. The rest is proposed, not constructed or tested. End view, heights to scale.', 'Worst case 59 mm (2.3 in) below the rail, estimated. The brake does not hold if the belt breaks: the can then falls inside the closed shaft.', 'Not before the brake is fitted and tested. No lift motor runs before the emergency stop is constructed and tested.'))
def a3():
    W, S = (BLUE, 'wiring'), 'software'
    rows = [['Train enters', ['Lift is below the track. Both barrier arms are up'], W, 'Track stays off'],
            ['Track goes off', ['Beer car stands at its mark'], S, 'Lift stays down'],
            ['Lift rises to the car', ['Track is off: two relays report it', 'Beer car is still at its mark'], [W, S], 'Lift stops below the track'],
            ['Lift goes down', ['Can is on the car'], S, 'All stand still, operator called'],
            ['Track goes on', ['Lift is below the track. Both barrier arms are up'], W, 'Track stays off'],
            ['Train leaves', ['The way ahead is clear'], S, 'Train is held']]
    o = table(122, (0, 200, 600, 720), ('Step', 'What must be proven first', 'Proven by', 'If not proven'), rows, 62)
    return page('What Is Proven Before Each Step at the Loading Lift?', 'Each step waits for its proof. Without it, train and lift stand still.', o,
        ('Barrier arms: small gates across the track at both ends of the lift. Mark: the place where the beer car must stand.', 'Wiring: switches and relays that work without software. A broken wire, lost power or a stopped program counts as not proven.', 'Proposed design, not constructed or tested. The unloader at B works in the same way.'))
def chain(y, src, links, res, c):
    n = len(links); x = 92; w = 148; g = (800 - x - n * w) / n; o = R(0, y - 34, 72, 68, PALE, GR, 1.4, 4) + L(36, y - 5, src, 18, INK, 'middle')
    o += P(f'M72 {y}H{x+n*(w+g):.1f}', INK, 3)
    for i, (a, b, prog) in enumerate(links):
        xx = x + g / 2 + i * (w + g); o += R(xx, y - 42, w, 84, '#fff', GR if prog else BLUE, 2 if prog else 2.6, 5, 'stroke-dasharray="7 5"' if prog else '') + L(xx + w / 2, y - 5, [a, b], 18, INK if prog else BLUE, 'middle', b=1)
    return o + arrow(800, y, 838, y, INK, 3.4) + L(848, y - 5, res, 20, c, b=1)
def a4():
    o = T(0, 138, 'Power to the track at A', 21, 1) + chain(208, ['track', 'supply'], [('Stop button', 'not pressed', 0), ('Lift below', 'the track', 0), ('Both barrier', 'arms up', 0), ('Released by', 'software', 1)], ['Track on'], GREEN)
    o += T(0, 318, 'Power to the motor of the loading lift', 21, 1) + chain(388, ['24 V', 'supply'], [('Stop button', 'not pressed', 0), ('Lower guard', 'closed', 0), ('Track off,', '2 relays', 0), ('Car at its', 'mark', 1)], ['Motor on,', 'brake lets go'], GREEN)
    o += R(0, 476, 24, 18, '#fff', BLUE, 2.6, 3) + T(36, 491, 'wiring: a switch or relay', 18) + R(290, 476, 24, 18, '#fff', GR, 2, 3, 'stroke-dasharray="5 4"') + T(326, 491, 'software', 18)
    o += C(5, 538, 4, INK, INK, 0) + T(22, 544, 'One open link is enough: the power is off, and the brake holds the lift.', 19)
    o += C(5, 574, 4, RED, RED, 0) + T(22, 580, 'Weak point:', 19, 1, RED) + T(126, 580, 'whether the car is at its mark is known to software only. This matters for the last 110 mm (4.3 in)', 19) + T(22, 605, 'of lift travel, where the cart enters the way of the train.', 19)
    return page('Can Software Alone Start the Lift or the Track?', 'No. A row of switches in the wiring must be closed as well.', o,
        ('Lower guard: the cover of the lift shaft at the fridge. A timer also switches the track at A off after 50 s at the latest.', 'Proposed design, not constructed or tested. No circuit is final.'))
def a5():
    o = ''; k = 1.3; y = 330
    for i in (0, 1):
        x0 = i * 530; cx = x0 + 292; wx = x0 + 112; c = (GREEN, RED)[i]
        o += T(x0, 118, ('The train may move', 'The unloader may work')[i], 21, 1)
        o += R(x0 + 14, 150, 12, 260, '#d9dade', '#d9dade', 0, 0) + T(x0 + 34, 404, 'wall', 18, 0, GR) + R(cx - 110, y + 8, 220, 12, '#d9dade', GR, 1.3, 0) + T(cx, y + 48, 'track', 18, 0, GR, 'middle')
        o += P(f'M{wx-50} {y-120}V{y-14}h112', INK, 4)
        if i == 0:
            o += endcar(cx, y, k, c, 0, 1) + T(wx + 4, y + 14, 'wall lift', 18, 0, GR, 'middle')
            for s in (-1, 1): o += P(f'M{cx+s*96} {y-150}V{y-24}h{-s*26}', BLUE, 8)
            o += T(cx, y - 172, 'both plates open', 18, 1, BLUE, 'middle')
        else:
            o += endcar(cx, y, k, c, 0) + C(cx, y - 68 * k, 33 * k, '#f6b73c', '#9a6206', 2) + T(cx, y - 68 * k + 6, 'can', 18, 1, INK, 'middle')
            for s in (-1, 1): o += P(f'M{cx+s*58} {y-(96 if s<0 else 150)}V{y-32*k:.1f}h{-s*30}', BLUE, 8)
            o += ghost(wx + 6, y - 16 - 33 * k, k) + P(f'M{cx-30} {y-104*k:.1f}Q{(cx+wx)/2:.1f} {y-134*k:.1f} {wx+24:.1f} {y-66*k:.1f}', BLUE, 4) + f'<path d="M{wx+16:.1f} {y-55*k:.1f}l1 -20l16 10z" fill="{BLUE}"/>'
            o += T(cx + 6, y - 172, 'plates lift and tip the can', 18, 1, BLUE, 'middle') + T(wx + 4, y + 14, 'wall lift at the', 18, 0, GR, 'middle') + T(wx + 4, y + 36, 'top and empty', 18, 0, GR, 'middle')
        o += onoff(x0 + 30, (('Track', ('on', 'off *')[i], (GREEN, RED)[i]), ('Plates', ('proven open, one switch each', 'closed; a spring opens them again')[i], (GREEN, INK)[i])))
    o += P('M500 100V570', '#dfe0e3', 1.6)
    return page('How Is the Unloader at B Kept Away From the Train?', 'It closes only on a standing train, and a spring opens it after every can and when power fails.', o,
        ('Unloader and wall lift, seen along the track, schematic. If the can does not arrive on the wall lift, the train is held: the can may lie on the track.', 'B is on the only main line, so a fault at B stops the whole loop. Proposed design, not constructed or tested.', '* Switching the track off at B is recommended, not decided.'))
def hatchpic(x0, y0, k, pos, tr=1):   # pos 0 open .. 1 closed
    g = lambda x: x0 + x * k; h = lambda y: y0 + y * k; o = P(f'M{g(0)} {h(170)}H{g(440)}', GR, 2)
    o += R(g(230), h(20), 160 * k, 150 * k, PALE, GR, 2, 0) + R(g(246), h(152), 128 * k, 14 * k, '#d9dade', GR, 1.4, 0)
    c = GREEN if tr == 1 else RED
    o += R(g(290), h(142), 9 * k, 10 * k, c, c, 0, 0) + R(g(321), h(142), 9 * k, 10 * k, c, c, 0, 0)
    if tr == 1: o += R(g(281), h(80), 58 * k, 52 * k, '#c9cbd0', GR, 1.6, 4) + C(g(295), h(137), 5 * k, GR, GR, 0) + C(g(325), h(137), 5 * k, GR, GR, 0)
    px = 56 + 172 * pos; n = 8; a, b = 6, px; st = (b - a) / n
    o += P('M' + 'L'.join(f'{g(a + i * st):.1f} {h(82 + (0 if i in (0, n) else (9 if i % 2 else -9))):.1f}' for i in range(n + 1)), GR, 2)
    o += R(g(px), h(30), 164 * k, 108 * k, '#fff' if pos < 1 else '#d9dade', INK, 2.4, 3)
    o += R(g(400), h(50), 20 * k, 60 * k, INK if pos == 1 else '#fff', INK, 1.8, 2)
    return o, g, h
def a6():
    o = ''
    for i in (0, 1):
        x0 = i * 540; s, g, h = hatchpic(x0, 168, 1.04, i, 1 - i); o += T(x0, 128, ('Open: a train may pass', 'Closed: all track is off')[i], 21, 1, (GREEN, RED)[i]) + s
        o += T(g(138 if i == 0 else 310), h(90), 'panel', 20, 1, INK, 'middle') + T(g(30), h(196), 'spring', 18, 0, GR, 'middle') + T(g(410), h(196), 'magnet', 18, 0, GR, 'middle') + T(g(410), h(196) + 22, ('off', 'on')[i], 18, 1, INK, 'middle') + T(g(310), h(196), 'wall opening', 18, 0, GR, 'middle')
        if i == 0: o += T(g(310), h(64), 'train', 18, 0, INK, 'middle')
    for i, (a, b) in enumerate((('Closes', 'by a motor, slowly; a magnet then holds the panel.'), ('Opens', 'by a spring, on request or whenever power fails.'), ('Track on', 'only if both hatches are proven open, each by two separate switches.'))):
        o += T(0, 448 + 34 * i, a + ':', 20, 1) + T(100, 448 + 34 * i, b, 20)
    return page('What Does a Wall Hatch Do?', ['It closes the opening in the wellness room wall for privacy and sound.', 'While one of the two hatches is closed, no train runs.'], o,
        ('Schematic. Decided: two hatches, with motors from the start. The walls are not fire-rated. The door remains the exit of the room.', 'In work: the opening sizes, and at hatch 2 the place of the drive. The curve and the turnout there may move, so that one track passes the wall.', 'Proposed design, not constructed or tested. No motor runs before the emergency stop is constructed and tested.'))
def a7():
    o = ''; k = .47; w = 250
    def step(x, y, n, pos, tr, a, b, mot=''):
        s, g, h = hatchpic(x, y, k, pos, tr); s += T(x, y + 116, f'{n}. {a}', 20, 1) + L(x, y + 140, b, 18); 
        return s + mot
    o += T(0, 122, 'Closing', 21, 1, BLUE)
    y = 142
    o += step(0, y, 1, 0, 0, 'Track goes off', ['Trains stand clear,', 'both openings are empty'])
    o += step(w, y, 2, .5, 0, 'Motor closes it', ['after a short wait, in case', 'a train still rolls'], arrow(w + 100, y + 6, w + 150, y + 6, BLUE, 4))
    o += step(2 * w, y, 3, 1, 0, 'Magnet holds it', ['the motor switches off'])
    o += P('M0 338H1000', '#dfe0e3', 1.6) + T(0, 372, 'Opening', 21, 1, BLUE)
    y = 392
    o += step(0, y, 1, .5, 0, 'Spring opens it', ['by a button, an e-stop,', 'a push or a power cut'], arrow(150, y + 6, 100, y + 6, BLUE, 4))
    o += step(w, y, 2, 0, 0, 'Operator resets', ['looks at the hatch first,', 'all train speeds at zero'])
    o += step(2 * w, y, 3, 0, 1, 'Track goes on', ['after a separate track', 'reset and restart'])
    X = 770; o += T(X, 160, 'Something in the way?', 20, 1, RED) + L(X, 186, ['The motor loses power', 'and the spring opens', 'the hatch.']) + T(X, 410, 'Not proven open?', 20, 1, RED) + L(X, 436, ['The reset is refused and', 'the track stays off.'])
    return page('How Does a Hatch Close and Open?', 'The track goes off before the panel moves. After opening, an operator restarts the trains.', o,
        ('Trains stand at least 400 mm (16 in) from the panel, estimated.', 'Proposed design, not constructed or tested.'))
def a8():
    rows = [['A hand is in the opening', ['A row of light beams on both sides of the wall sees it.', 'The motor goes off and the spring opens the panel']],
            ['The panel touches a hand', ['A contact strip on the frame switches the motor off.', 'A slip clutch limits the push to 20 N (4.5 lbf)']],
            ['A hand is behind a closed panel', ['A push of 20 N (4.5 lbf) or less opens it, from either side']],
            ['A train is still rolling', ['Track off first, then a fixed wait, then the panel moves.', 'It is slow: at most 50 mm/s (2 in/s)']],
            ['A finger is drawn in as the panel opens', ['A guard covers the slot beside the opening.', 'A damper limits the panel to 100 mm/s (4 in/s)']],
            ['Power or the controller fails', ['The magnet lets go and the spring opens the panel']]]
    o = table(124, (0, 400), ('Hazard', 'Protection'), rows, 58)
    return page('What Protects a Hand or a Train at a Hatch?', 'The panel moves slowly, pushes lightly and opens by itself when in doubt.', o,
        ('None of this relies on care: the operator who closes a hatch cannot see a hand on the other side of the wall.', 'Force and speed limits are proposed values, to be proven by test. No part is selected.', 'Proposed design, not constructed or tested.'))
def a9():
    o = ''; x1, x2, y1, y2 = 330, 650, 112, 540
    o += P(f'M{x1} {y1}H{x2}V{y2}H522M450 {y2}H{x1}z M{x1} {y2}V{y1}', GR, 8, x='stroke-linejoin="miter"').replace('z M', 'M')
    o += P('M565 178H250Q215 178 215 213V560Q215 595 250 595H565Q600 595 600 560V213Q600 178 565 178', LINE, 5) + P('M388 178c14 0 14 26 32 26h86c18 0 18 -26 32 -26', LINE, 5)
    o += R(x1 - 8, 158, 16, 40, '#fff', INK, 2, 2) + R(580, y2 - 8, 40, 16, '#fff', INK, 2, 2)
    o += P('M345 428V236H298', BLUE, 3) + P('M362 420V146H438', BLUE, 3) + P('M455 440H545V356', BLUE, 3) + P('M455 478H545V566', BLUE, 3)
    o += R(320, 224, 20, 24, BLUE, '#fff', 1.5, 3) + R(533, 530, 24, 20, BLUE, '#fff', 1.5, 3)
    o += R(346, 420, 110, 78, '#fff', BLUE, 2.4, 4) + L(401, 454, ['control', 'enclosure'], 18, BLUE, 'middle', b=1)
    for n, x, y in (('A', 452, 146), ('B', 545, 342)): o += R(x - 14, y - 14, 28, 28, '#fff', INK, 1.8, 3) + T(x, y + 7, n, 19, 1, INK, 'middle')
    o += T(474, 152, 'loading', 18) + T(526, 322, 'unloading', 18, a='middle') + T(486, 560, 'door', 18, 0, GR, 'middle') + T(228, 400, 'Lounge', 18, 0, GR) + T(478, 282, 'Wellness room', 18, 0, GR, 'middle') + T(228, 584, 'track', 17, 0, GR)
    o += T(200, 182, 'hatch 1', 18, 0, INK, 'end') + T(666, 552, 'hatch 2', 18)
    o += T(200, 230, 'three sleeves,', 18, 1, BLUE, 'end') + T(200, 252, 'to the track outside', 17, 0, INK, 'end') + arrow(298, 236, 262, 236, BLUE, 3) + T(666, 578, 'three sleeves,', 18, 1, BLUE) + T(666, 600, 'to the track outside', 17) + arrow(545, 560, 545, 588, BLUE, 3) + P('M660 572H572', BLUE, 1.2)
    X = 760
    for i, (a, b) in enumerate((('Inside the room', ['Short cables from the', 'enclosure to both lifts']), ('Through the wall', ['Only beside the hatches,', 'in the fixed frame, never', 'through the moving panel']), ('120 V', ['Through none of', 'the sleeves']))):
        yy = (150, 250, 373)[i]; o += T(X, yy, a, 20, 1) + L(X, yy + 26, b)
    return page('Where Do the Cables Run?', 'From one enclosure in the wellness room, through three sleeves beside each hatch.', o,
        ('Sleeve: a tube through the wall. Grey: track and walls. Blue: cable routes. Plan view, positions approximate, subject to field verification.', 'The place of the enclosure is to be decided; this room is recommended for Phase 1. It then needs a master stop outside the room.', 'Proposed design, not constructed.'))
def a10():
    rows = [['Track', ['Power to the track, 2.1 mm² (14 AWG)', 'Wires of the train detectors, 0.33 mm² (22 AWG)'], ['12 V, 24 V, 120 V, data']],
            ['Supplies', ['12 V and 24 V, 0.82 mm² (18 AWG) *', 'Stop and alarm circuits'], ['Track power, 120 V']],
            ['Data', ['One network cable', 'One spare cable'], ['Power of any kind']]]
    o = table(150, (0, 190, 700), ('Sleeve', 'Carries', 'Never carries'), rows, 88, fs=20)
    o += C(5, 494, 4, INK, INK, 0) + T(22, 500, 'The track sleeve keeps 50 mm (2 in) distance from the other two.', 20)
    return page('Why Three Sleeves and Not One?', 'Other power on the rails could make a locomotive run away, even from one damaged cable.', o,
        ('Three sleeves beside each of the two hatches. AWG: North American wire size; a smaller number is a thicker wire.', '* To be settled: the section 24 V Distribution calculates 1.3 mm² (16 AWG) or more for the motors.', 'Proposed design, not constructed.'))
def a11():
    rows = [['Track off at B while unloading?', 'Yes', 'Otherwise a train could drive into the unloader'],
            ['Track off before a lift moves, by its controller?', 'Yes', 'The lift then never starts beside track that is on'],
            ['Train leaves A with the cart just below the track?', ['Yes, with one', 'more light beam'], ['Stop of 20 s in place of 34 s, estimated; the beam', 'proves that no can hangs in the opening']],
            ['Hatches open when power fails?', 'Yes', 'Frees a hand and the track, but ends the privacy'],
            ['All track off while a hatch is not proven open?', 'Yes, in Phase 1', 'Also stops a train that has its cars in front'],
            ['Allow locomotives that coast on stored power?', 'Not until tested', 'They could roll into a lift or a hatch'],
            ['Control enclosure in the wellness room?', 'Yes, in Phase 1', 'Short cables; needs a master stop outside the room']]
    o = table(122, (0, 405, 555), ('Question', 'Recommended', 'Reason'), rows, 56)
    return page('What Must the Owners Decide on Lifts and Hatches?', 'Seven points. All of them concern designs on paper.', o,
        ('Already decided: hatch motors from the start, barrier arms, a can that waits below the track, brakes at both lifts, trains run while the', 'room is occupied. The brake at the wall lift is reviewed only after a fixed tray, a passed drop test and a platform that lifts off by hand.', 'Not yet selected: safety relay, brakes, sensors.'))
# ================= 46 =================
def beam(x, y, r=6): return C(x, y, r, '#fff', BLUE, 3)
def b1():
    k = 1; y = 330; o = track(0, 1000, y, LINE, 7) + arm(50, y, 1.1) + arm(950, y, 1.1) + loco(612.5, y, k) + car(387.5, y, k, 1)
    for x in (50, 950): o += beam(x, y - 12)
    for x in (379.5, 395.5, 604.5, 620.5): o += beam(x, y - 12)
    o += beam(500, y - 50, 7) + R(482, y + 11, 36, 9, BLUE, BLUE, 0, 2) + P(f'M500 {y+24}V{y+150}', GR, 1.2, x='stroke-dasharray="6 5"')
    o += T(500, 180, 'Can beam', 20, 1, BLUE, 'middle') + T(500, 204, 'sees whether a can is there', 18, 0, INK, 'middle') + P(f'M500 212V{y-60}', BLUE, 1.4)
    o += T(500, y + 46, 'Tag reader', 20, 1, BLUE, 'middle').replace('<text', '<text stroke="#fff" stroke-width="8" paint-order="stroke"', 1) + T(500, y + 70, 'reads which car it is', 18, 0, INK, 'middle').replace('<text', '<text stroke="#fff" stroke-width="8" paint-order="stroke"', 1)
    for x, a, xx in ((387.5, 'end', 300), (612.5, 'start', 700)):
        o += P(f'M{x-8} {y-4}L{x} {y+30}L{x+8} {y-4}M{x} {y+30}L{xx+(6 if a=="end" else -6)} {y+44}', BLUE, 1.4) + T(xx, y + 50, 'Two car end beams', 20, 1, BLUE, a) + T(xx, y + 74, 'the end of the car must', 18, 0, INK, a) + T(xx, y + 96, 'stand between them', 18, 0, INK, a)
    o += T(76, 200, 'Arm beam', 20, 1, BLUE) + T(76, 224, 'train arrives,', 18) + T(76, 246, 'slow down', 18) + P(f'M84 254L57 {y-20}', BLUE, 1.4) + T(76, 172, 'barrier arm, raised', 17, 0, GR)
    o += T(924, 200, 'Arm beam', 20, 1, BLUE, 'end') + T(924, 224, 'the same from', 18, 0, INK, 'end') + T(924, 246, 'the other side', 18, 0, INK, 'end') + P(f'M916 254L943 {y-20}', BLUE, 1.4) + T(924, 172, 'barrier arm, raised', 17, 0, GR, 'end')
    o += P('M50 340V520M950 340V520', '#dfe0e3', 1.2) + dim(50, 500, 510, '450 mm (18 in) at A, 480 mm (19 in) at B') + dim(500, 950, 510, 'the same')
    o += T(500, 546, 'mark: centre of the car and of the lift', 18, 0, GR, 'middle')
    return page('How Does the Beer Car Find Its Mark?', 'Light beams across the track see both ends of the car, whichever side the train comes from.', o,
        ('Barrier arm: a small gate across the track, as at a level crossing.', 'The car end beams are 104.5 and 120.5 mm (4.1 and 4.7 in) from the mark, set for a beer car of 225 mm (8.9 in).', 'Side view, lengths to scale. Proposed design, not constructed or tested. All lengths estimated.'))
def b2():
    o = ''; k = .22; y = 215; W = 262
    S = (('1', '50 mm/s', '(2 in/s)', 'Slow', ['The train reaches the', 'beam at the barrier arm'], 118), ('2', '15 mm/s', '(0.6 in/s)', 'Creep', ['approx. 75 mm (3 in)', 'before the mark'], 26), ('3', '0', '', 'Stop', ['The end of the car', 'reaches its beam'], 0), ('4', '0', '', 'Track off', ['The lift starts once nothing', 'has moved for 0.5 s'], 0))
    for i, (n, v, u, a, t, off) in enumerate(S):
        x = i * W; m = x + 130; o += track(x, x + 214, y, RED if i == 3 else GREEN, 6) + P(f'M{m} {y-72}V{y+22}', BLUE, 2, x='stroke-dasharray="6 5"')
        cl = m - off - 112.5 * k
        if off < 100: o += car(cl, y, k, 1) + loco(cl + 225 * k, y, k)
        else: o += car(x + 4, y, k, 1) + loco(x + 4 + 225 * k, y, k)
        if i < 2: o += arrow(x + 40, y - 40, x + 40 + (62 if i == 0 else 34), y - 40, INK, 4)
        o += T(x, 330, v, 34, 1) + (T(x + (132 if len(v) > 2 else 0), 330, u, 18, 0, GR)) + T(x, 372, f'{n}. {a}', 21, 1) + L(x, 398, t)
    o += T(130, 134, 'mark', 18, 1, BLUE, 'middle')
    o += T(0, 480, 'How exact?', 20, 1) + L(130, 480, ['In 99 % of the simulated stops the car stands between 6 mm (0.24 in) short of the mark', 'and 4 mm (0.16 in) past it. 8 mm (0.3 in) is allowed.'], 18, lh=25)
    o += T(0, 550, 'Other ways', 20, 1) + L(130, 550, ['From the other side: the same, mirrored. With the car in front of the locomotive: one more step', 'at 30 mm/s (1.2 in/s), and a short move back and forth to prove the beam.'], 18, lh=25)
    return page('What Happens as the Beer Train Arrives?', 'It slows in two steps, stops at the mark, and only then the track goes off.', o,
        ('The train arrives at 100 mm/s (4 in/s). When its front reaches the arm beam, the car still has 800 mm (32 in) to go,', 'or 560 mm (22 in) if the car is in front of the locomotive.', 'Simulated, not tested.'))
def b3():
    rows = [['It is the beer car', ['Its own radio tag is read, and the car on record has the right length']],
            ['It stands at its mark', ['Each end of the car stands between its two beams']],
            ['The whole train is inside the arms', ['Both arm beams are clear']],
            ['The can is where it should be', ['At A: the car is empty. At B: a can is on it']],
            ['The train stands still', ['No beam changes for 0.5 s after the track is off']],
            ['The beams themselves work', ['Each one was seen to change as the train arrived']]]
    return page('What Must Be True Before a Lift Moves?', 'Six things. If one is not proven, the lift stays where it is and the train is held.', table(126, (0, 380), ('Condition', 'Proof'), rows, 58, fs=19),
        ('These checks are made by software. After a computer restart, a short move of the train proves the beams.', 'To be tested first: whether the beams also see the narrow coupler between two cars.', 'Proposed design, not constructed or tested.'))
def b4():
    rows = [['The car is 8 mm (0.3 in) past its mark', ['The next beam sees it, and the track goes off'], ['within 20 to 40 ms,', 'estimated']],
            ['The car does not reach its mark', ['The track goes off'], ['after 35 s']]]
    o = table(130, (0, 400, 800), ('What goes wrong', 'What happens', 'How fast'), rows, 74, fs=19)
    o += T(0, 366, 'Both of these need software. Without it:', 21, 1, BLUE) + L(0, 396, ['While a barrier arm is down or the lift is up, the wiring keeps the track off,', 'so no locomotive can drive into them.'], 19, lh=27)
    o += T(0, 486, 'Remaining risk', 21, 1, RED) + L(0, 516, ['A locomotive stops on track that is off. A car that it pushes ahead rolls on a little.', 'The next page shows how far.'], 19, lh=27)
    return page('What If the Car Does Not Stop at Its Mark?', 'The track at the lift goes off.', o, ('Proposed design, not constructed or tested.',))
def b5():
    k = .8; X0 = 930; o = ''
    X = lambda mm: X0 - mm * k
    for i, (cut, name, nom, wor) in enumerate(((1000, 'Track off for 1.0 m (39 in) before the lift', 485, 235), (825, 'Track off for 0.83 m (33 in) only', 320, 95))):
        y = 252 + i * 190
        o += T(0, y - 112, name + (', recommended' if i == 0 else ''), 21, 1, GREEN if i == 0 else INK) + track(0, X(cut), y, LINE, 7) + track(X(cut), 1000, y, RED, 7) + P(f'M{X(cut)} {y-8}V{y+16}', INK, 3)
        o += R(X(95), y - 74, 95 * k + 70, 74, PALE, GR, 1.6, 2) + T(X(95) + 72, y - 32, 'lift', 20, 1, INK, 'middle')
        fr = X(nom); o += loco(fr - 466 * k, y, k) + car(fr - 225 * k, y, k) + arm(X(450), y, .9, 0) + (P(f'M{X(450)} {y-34}V{y-74}', GR, 1.2) + T(X(450), y - 82, 'barrier arm, down', 18, 0, GR, 'middle')) + (T(fr - 112 * k, y - 26 * k - 24, 'pushed car', 18, 0, INK, 'middle') if i == 0 else '')
        for mm, c, t in ((nom, INK, 'rests here'), (wor, RED, 'worst case')): o += f'<path d="M{X(mm):.1f} {y+10}l-9 17h18z" fill="{c}"/>' + T(X(mm) + (0 if mm > 100 else -6), y + 46, t, 18, 1, c, 'middle')
        o += T(X(cut) + 8, y + 30, 'track off from here', 17, 0, RED)
    o += T(X(485), 320, '35 mm (1.4 in) before the arm', 17, 0, INK, 'middle') + T(X(235) + 40, 320, '140 mm (5.5 in) before the lift', 17, 0, RED, 'middle')
    o += T(X(320) - 10, 510, 'past the arm', 17, 0, INK, 'middle') + T(X(95) - 6, 510, 'touches the lift', 17, 0, RED, 'middle')
    o += arrow(20, 230, 80, 230, INK, 4)
    for i, (a, b, c) in enumerate((('Not certain:', 'whether 1.0 m on both sides fits between the walls. To be measured before the track is laid.', RED), ('Speed limit:', '100 mm/s (4 in/s) near the lift. At 150 mm/s (6 in/s) the car could reach the lift in 4 % of the runs.', INK))):
        yy = 566 + i * 32; o += C(5, yy - 6, 4, c, c, 0) + f'<text x="22" y="{yy}" font-size="18" fill="{INK}"><tspan font-weight="600" fill="{c}">{a}</tspan> {b}</text>\n'
    return page('How Much Track Must Go Off at A?', 'One metre on each side of the lift. With less, a pushed car could reach the lift.', o,
        ('Lengths are measured from the centre of the lift. 40,000 simulated runs at 100 mm/s, varied by 30 %. Nothing has been tested.', 'The barrier arm bends aside if it is touched.'))
def b6():
    k = .40; X0 = 905; y = 350; o = ''; X = lambda mm: X0 - mm * k
    o += track(0, X(1100), y, LINE, 7) + track(X(1100), 1000, y, RED, 7) + P(f'M{X(1100)} {y-10}V{y+18}', INK, 3)
    f = X(830); o += loco(f - 241 * k, y, k) + loco(f - 482 * k, y, k)
    for i in range(5): o += box(f - 482 * k - (i + 1) * 218 * k, y, k)
    o += arrow(20, y - 52, 90, y - 52, INK, 4) + car(X0 - 112 * k, y, k, 1)
    x = X(480); o += arm(x, y, .9, 0)
    x = X(900); o += P(f'M{x} {y-8}V{y-126}', BLUE, 1.6) + beam(x, y - 7, 6) + num2(x - 62, 146, 2) + T(x - 40, 153, 'Guard beam', 20, 1, BLUE) + L(x - 40, 177, ['900 mm (35 in) before the unloader.', 'A train blocks it: all track goes off'], 18, INK, 'start', 22)
    o += P(f'M{X(480)} {y-36}V{y-62}', GR, 1.2) + L(X(480), 262, ['barrier arm,', 'down'], 18, GR, 'middle', 21) + L(X0, 274, ['beer train at', 'the unloader'], 18, GR, 'middle', 22)
    o += num2(X(1100) - 330, y + 46, 1) + T(X(1100) - 308, y + 53, 'Track off from here', 20, 1, RED) + L(X(1100) - 308, y + 77, ['1.1 m (43 in) before the unloader,', 'while the unloader is in use'], 18)
    o += P(f'M{f:.1f} {y+12}V{y+30}M{f:.1f} {y+30}H{f+22:.1f}', INK, 1.4) + L(f + 28, y + 36, ['the freight train normally comes to rest', 'here, approx. 350 mm (14 in) before the arm'], 18)
    for i, t in enumerate(('Both stops work by wiring, without software. A broken wire counts as a blocked beam.', 'The other side of B has the same two stops, mirrored.', 'Both rely on the switches at the arms and at the unloader, which are tested at every visit.')): o += C(5, 516 + 32 * i, 4, INK, INK, 0) + T(22, 522 + 32 * i, t, 19)
    return page('What Stops a Train While the Unloader at B Is in Use?', 'Two stops, one after the other: track that is off, and a light beam.', o,
        ('All track is off within 0.25 s after the guard beam is blocked, estimated. Lengths to scale.', 'At A, the freight train uses the second track and does not pass the lift.', 'Both stops are recommended, not decided. Proposed design, not constructed or tested.'))
def b7():
    o = ''; x0 = 330; k = 2.7; rows = (('Beer train, locomotive in front', 105, 'also stops', INK), ('Beer train, car in front', 90, 'bends the arm', INK), ('Freight, both locomotives in front', 90, 'bends the arm', INK), ('Freight, a locomotive at each end', 90, 'may not stop', RED), ('Freight, 6 cars in front', 80, 'does not stop', RED), ('Freight, 20 cars in front', 55, 'does not stop', RED))
    inch = {105: '4 in', 90: '3.5 in', 80: '3 in', 55: '2 in'}
    o += T(x0, 112, 'With guard beams', 19, 1, GREEN) + T(x0, 134, 'distance left between train and barrier arm', 17, 0, GR) + T(790, 112, 'Without guard beams', 19, 1) + T(790, 134, 'track off only', 17, 0, GR)
    for i, (n, v, t, c) in enumerate(rows):
        y = 176 + i * 60; o += T(x0 - 16, y + 7, n, 19, 1, INK, 'end') + R(x0, y - 18, v * k, 36, GREEN, GREEN, 0, 0) + T(x0 + v * k + 12, y + 7, f'{v} mm', 20, 1) + T(x0 + v * k + 84, y + 7, f'({inch[v]})', 17, 0, GR) + T(790, y + 7, t, 19, c == RED, c)
    o += P(f'M{x0} 148V504', INK, 1.6)
    for i, (a, b) in enumerate((('Guard beam:', 'a light beam 900 mm (35 in) before the unloader. A train that blocks it switches all track off.'), ('Bends the arm:', 'the train passes the arm but stops at least 210 mm (8 in) before the unloader.'), ('Speed limit:', '100 mm/s (4 in/s). At 150 mm/s (6 in/s) only 20 mm (0.8 in) are left before the unloader.'))):
        yy = 546 + i * 30; o += C(5, yy - 6, 4, INK, INK, 0) + f'<text x="22" y="{yy}" font-size="18" fill="{INK}"><tspan font-weight="600">{a}</tspan> {b}</text>\n'
    return page('Does Every Train Stop Before the Unloader at B?', 'Yes, with guard beams. The closest simulated case stops 55 mm (2 in) before the barrier arm.', o,
        ('Bars: the worst of 40,000 simulated runs for each train and side, speed varied by 30 %. Normally approx. 300 mm (12 in) are left.', 'Nothing has been tested. The owners decide on the guard beams: see Decisions Required.'))
def b8():
    o = R(250, 104, 235, 446, '#e3f1e7', '#e3f1e7', 0, 4); xs = (266, 516, 766); k = .165
    for i, x in enumerate(xs):
        y = 172; o += track(x, x + 205, y, LINE, 4)
        if i == 0: o += ''.join(box(x + 2 + j * 36, y, k) for j in range(3)) + loco(x + 112, y, k) + loco(x + 153, y, k)
        if i == 1: o += loco(x + 2, y, k, 1) + ''.join(box(x + 43 + j * 36, y, k) for j in range(3)) + loco(x + 153, y, k)
        if i == 2: o += loco(x + 2, y, k) + loco(x + 43, y, k) + ''.join(box(x + 85 + j * 36, y, k) for j in range(3))
        o += arrow(x + 80, 128, x + 122, 128, INK, 3)
        o += L(x, 206, (('Both in front,', 'recommended'), ('One at each end', ''), ('Cars in front', ''))[i], 19, GREEN if i == 0 else INK, b=1)
    def row(y, h, cells):
        s = P(f'M0 {y-34}H1000', LINE, 1.2) + L(0, y, h, 18, b=1)
        for x, c in zip(xs, cells): s += L(x, y, c[1] if isinstance(c, tuple) else c, 18, c[0] if isinstance(c, tuple) else INK, b=isinstance(c, tuple))
        return s
    o += row(278, ['Track that is off', 'stops it'], ((GREEN, ['yes']), (RED, ['not certain:', 'the rear one still pushes']), (RED, ['no: the cars roll on'])))
    o += row(356, ['The guard beam', 'stops it'], ((GREEN, ['yes']), (GREEN, ['yes']), (GREEN, ['yes'])))
    o += row(434, ['To change', 'direction'], (['The whole train turns', 'round, 1.5 to 2.5 min'], ['Seconds'], ['Seconds']))
    o += row(512, ['Drawback'], (['Needs a turning track,', 'also in Phase 1'], ['One stop only'], ['One stop only; up to 20', 'cars pushed over turnouts']))
    return page('Why Do the Freight Locomotives Go in Front?', 'Only then do both stops at B hold the train. The price is a slower change of direction.', o,
        ('Fallback for Phase 1 without a turning track: one locomotive at each end, with guard beams at A as well.', 'Longer track sections that go off were examined: 2.5 m (8 ft) on each side of B for 6 cars. Turnouts and hatch 2 are in the way.', 'Paper study, to be decided by the owners.'))
def b9():
    rows = [['Four car end beams at each lift?', 'Yes', 'With two, the car stops correctly from one side only'],
            ['One beer car length, 225 mm (8.9 in)?', 'Yes', 'The beams are set for one length'],
            ['1.0 m (39 in) of switched track on each side of A?', 'Yes, if it fits', 'With less, a pushed car could reach the lift'],
            ['Guard beams at B?', 'Yes', 'The only stop that also holds cars in front'],
            ['Freight locomotives in front, train turns?', 'Yes', 'Needs the triangle and its tail track in Phase 1'],
            ['Beer train straight back from B to A?', 'Yes, after testing', 'Saves 50 to 70 s when the next order waits, estimated'],
            ['Both directions tested before first use?', 'Yes', 'Every train may arrive from either side'],
            ['Lit passenger cars: power from one truck only?', 'Yes', 'Otherwise they carry power onto track that is off']]
    return page('What Must the Owners Decide on Stopping Trains?', 'Eight points, all on paper. The guard beams and the space at A matter most.', table(122, (0, 420, 570), ('Question', 'Recommended', 'Reason'), rows, 55),
        ('Truck: the wheel assembly at one end of a car.', 'Beer trains need not turn: both lifts accept the locomotive or the car in front, from either side.', 'Until its lighting is tested, only the guard beams are counted on to stop the passenger train at B.'))
def b8b():
    rows = [['Phase 1', ['At the lounge triangle'], ['6 cars. Backs up 4.0 to 4.4 m', '(13 to 14 ft), away from both lifts'], '1.5 to 2.5 min'],
            ['Phase 2', ['Over a short added track beside', 'the wellness room, being simulated'], ['20 cars, forward only'], '1.5 to 2 min'],
            ['Phase 3', ['As in Phase 2, or at the Fort Langley', 'triangle near the offices'], ['20 cars, forward only'], 'as in Phase 2']]
    return page('How Does the Freight Train Change Direction?', 'The whole train turns on the track, and only when no beer has to wait for it.', table(140, (0, 130, 480, 830), ('', 'Where it turns', 'How', 'Time, estimated'), rows, 90, fs=19),
        ('Without the added track in Phase 2, one of the two turns needs a back-up move of 7.6 m (25 ft).', 'At Fort Langley only clockwise trains can turn. For the others, one more added track is under study.', 'Proposed design, not constructed or tested. Beer trains need not turn.'))
def endcar(cx, y, k, c, can=0, train=0):   # car or train seen from its end; y = top of rail
    o = ''.join(R(cx + s * 8.8 * k - 3, y, 6, 8, c, c, 0, 0) + C(cx + s * 8.8 * k, y - 5 * k, 4.8 * k, GR, GR, 0) for s in (-1, 1))
    if train: return o + R(cx - 18 * k, y - 74 * k, 36 * k, 62 * k, '#c9cbd0', GR, 1.8, 6) + T(cx, y - 40 * k, 'train', 18, 1, INK, 'middle')
    o += R(cx - 18 * k, y - 14 * k, 36 * k, 6 * k, GR, GR, 0, 1)
    return o + (C(cx, y - 47 * k, 33 * k, '#f6b73c', '#9a6206', 2) + T(cx, y - 47 * k + 6, 'can', 18, 1, INK, 'middle') if can else '')
def ghost(cx, cy, k): return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{33*k:.1f}" fill="#fef4e2" stroke="#b9770a" stroke-width="1.8" stroke-dasharray="6 5"/>\n'
def onoff(x0, rows):
    o = ''
    for j, (a, b, cc) in enumerate(rows): o += T(x0, 524 + 34 * j, a, 21, 0, INK) + T(x0 + 118, 524 + 34 * j, b, 21, 1, cc)
    return o
def num2(x, y, n): return C(x, y, 14, BLUE if n == 2 else RED, '#fff', 0) + T(x, y + 6.5, str(n), 18, 1, '#fff', 'middle')
def write(n, ps):
    s = ''.join(p() for p in ps)
    for d in ('new-pages', 'chapters'): io.open(os.path.join(D, '..', d, n), 'w', encoding='utf-8', newline='\n').write(s)
if __name__ == '__main__':
    write('43-lifts.html', (a1, a3, a4, a5, a6, a7, a8, a9, a10)); write('46-backing.html', (b1, b2, b3, b4, b5, b6, b7, b8))   # a11 and b9: now in 78-open-questions; b8b: now in 68-turning
