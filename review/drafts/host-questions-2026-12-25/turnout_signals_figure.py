# Draws the turnout signal figure for the stakeholder report (SVG).
# Host, 2026-12-25: only the lights a signal needs, and every light pattern must follow CROR (forms in docs/cror-signals.md, 1.3 and 2.4).
import io, os, sys
R, Y, G, O = '#ff2a36', '#ffc21a', '#19d267', '#55575b'
INK, MUTE, BLUE, TRACK = '#2b2c30', '#6c6d6f', '#0000dd', '#2b2c30'
o = []


def text(x, y, t, a='middle', z=14, w=400, c='#3f4043'):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{c}">{t}</text>')


def sets(x, y, lit, s=1.0, low=False, plate=False, foot=True):
    """Upright signal; (x, y) = top centre. lit = one letter per set, capital = flashing. low = short mast. plate = A plate."""
    g = [f'<g transform="translate({x} {y}) scale({s})">']
    n = len(lit)
    m = 7 if low else 36
    if foot:
        g.append(f'<rect x="-2" y="{n * 48 - 4}" width="4" height="{m + 3}" fill="#808183"/><rect x="-10" y="{n * 48 + m - 2}" width="20" height="6" rx="1.5" fill="{MUTE}"/>')
    if plate:
        g.append(f'<rect x="-7.5" y="{n * 48 + 3}" width="15" height="15" rx="1.5" fill="#fff" stroke="{INK}" stroke-width="1.4"/><text x="0" y="{n * 48 + 15}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INK}">A</text>')
    for i, k in enumerate(lit):
        t = i * 48
        g.append(f'<rect x="-9" y="{t}" width="18" height="45" rx="4" fill="{INK}"/>')
        for q, (c_, c) in enumerate((('g', G), ('y', Y), ('r', R))):
            g.append(f'<circle cx="0" cy="{t + 8.5 + q * 14}" r="5.6" fill="{c if c_ == k.lower() else O}"/>')
        if k.isupper():
            cy = t + 8.5 + 14 * 'gyr'.index(k.lower())
            c = '#b98900' if k == 'Y' else '#d8121f'
            for q in (-1, 1):
                g.append(f'<path d="M{q * 13} {cy}h{q * 6}M{q * 12.4} {cy - 5}l{q * 5} -3.4M{q * 12.4} {cy + 5}l{q * 5} 3.4" stroke="{c}" stroke-width="1.8" stroke-linecap="round" fill="none"/>')
    g.append('</g>')
    o.append(''.join(g))


def caption(x, y, lines, rule):
    for i, t in enumerate(lines):
        text(x, y + i * 15, t, z=13, w=600)
    text(x, y + len(lines) * 15 + 1, f'Rule {rule}', z=12.5, c=MUTE)


def arrow(x1, x2, y):
    d = 9 if x2 > x1 else -9
    o.append(f'<path d="M{x1} {y}H{x2}M{x2 - d} {y - 5.5}L{x2} {y}L{x2 - d} {y + 5.5}" stroke="{BLUE}" stroke-width="2.4" fill="none"/>')


def stop(x, y, h=11):
    o.append(f'<path d="M{x} {y - h}V{y + h}" stroke="#d8121f" stroke-width="3.4"/>')


def card(x, y, w, h):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#f7f7f9" stroke="#d9dade"/>')


W, H = 1100, 940
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="D-DIN, Bahnschrift, Segoe UI, Arial, sans-serif"><title>KITT turnout signals</title><rect width="{W}" height="{H}" fill="#fff"/>')
text(30, 40, 'TURNOUT SIGNALS', 'start', 24, 400, MUTE)
text(30, 64, 'Each signal has only the lights it needs. A red mark on the track is where the train stops. Not to scale.', 'start', 15)

card(30, 84, 560, 122)
text(46, 108, 'The lights follow CROR', 'start', 15, 600)
for i, t in enumerate(('CROR is the Canadian Rail Operating Rules, the rule book from Transport Canada for', 'running trains in Canada. Its signals tell the driver how fast to go: normal speed, slow', 'or stop. The rule number is under each light. Rays mean the light flashes. A signal', 'with no lights on means stop (rule 27).')):
    text(46, 130 + i * 18, t, 'start', 13.5)

# the turnout
MY, SY = 312, 394
o.append(f'<g fill="none" stroke="{TRACK}" stroke-width="6" stroke-linecap="round"><path d="M40 {MY}H1060"/><path d="M455 {MY}C535 {MY} 560 {SY} 640 {SY}H1060"/></g>')
text(48, MY - 14, 'single track', 'start', 14)
text(1056, MY + 23, 'main', 'end', 15, 600)
text(1056, SY - 13, 'siding', 'end', 15, 600)
text(498, MY - 14, 'turnout', z=14)
stop(372, MY); stop(690, MY); stop(690, SY)
sets(372, MY + 15, 'gr', .62); text(392, MY + 50, 'Entry signal', 'start', 15, 600, BLUE)
arrow(215, 335, MY + 24); text(48, MY + 29, 'direction of travel', 'start', 13, 400, BLUE)
sets(690, MY - 66, 'r', .62, plate=True); text(708, MY - 42, 'Main signal', 'start', 15, 600, BLUE)
arrow(905, 820, MY - 24); text(911, MY - 19, 'direction of travel', 'start', 13, 400, BLUE)
sets(690, SY + 15, 'r', .62, low=True); text(708, SY + 38, 'Siding signal', 'start', 15, 600, BLUE)
arrow(905, 820, SY + 24); text(911, SY + 29, 'direction of travel', 'start', 13, 400, BLUE)

# entry
card(30, 436, 560, 206)
text(46, 460, 'Entry signal: two ways to go, two sets', 'start', 15, 600)
for x, l, c, r in ((66, 'rr', ('Stop',), 439), (142, 'gr', ('Main: go',), 405), (240, 'yr', ('Main: go, ready', 'to stop at the', 'next signal'), 411), (344, 'yy', ('Main: go, slow', 'at the next', 'signal'), 409), (436, 'rg', ('Siding:', 'go slowly'), 431), (530, 'rY', ('Siding: slowly,', 'ready to stop at', 'the next signal'), 435)):
    sets(x, 472, l, .66)
    caption(x, 580, c, r)

# main
card(610, 84, 460, 142)
text(626, 108, 'Main signal: one way to go, one set', 'start', 15, 600)
for i, t in enumerate(('The A plate', 'makes its red', 'a full stop.')):
    text(626, 134 + i * 17, t, 'start', 13.5)
for x, l, c, r in ((762, 'r', ('Stop',), 439), (858, 'g', ('Go',), 405), (982, 'y', ('Go, ready to stop', 'at the next signal'), 411)):
    sets(x, 118, l, .62, plate=True)
    caption(x, 188, c, r)

# siding
card(610, 470, 460, 172)
text(626, 494, 'Siding signal: one way to go, one set', 'start', 15, 600)
text(626, 514, 'A low signal, because the way out bends: always slow.', 'start', 13.5)
for x, l, c, r in ((680, 'r', ('Stop',), 439), (820, 'g', ('Go slowly',), 431), (965, 'Y', ('Slowly, ready to stop', 'at the next signal'), 435)):
    sets(x, 530, l, .72, low=True)
    caption(x, 588, c, r)

# two turnouts end to end, and where that is on the layout
card(30, 654, 520, 270)
text(46, 678, 'Two turnouts end to end', 'start', 15, 600)
text(46, 697, 'Main: two sets, because the train can run straight on or bend off.', 'start', 13.5)
text(46, 714, 'Siding: one low set, because every way out bends.', 'start', 13.5)
a, b = 786, 830
o.append(f'<g fill="none" stroke="{TRACK}" stroke-width="5" stroke-linecap="round"><path d="M50 {a}H385"/><path d="M50 {b}H122C160 {b} 164 {a} 202 {a}"/><path d="M233 {a}C271 {a} 275 {b} 313 {b}H385"/></g>')
for x in (112, 323):
    stop(x, a, 8); stop(x, b, 8)
    sets(x, a - 60, 'rr', .4); sets(x, b + 10, 'r', .4, low=True)
text(217, a - 25, 'no room for', z=13); text(217, a - 10, 'entry signals', z=13)
arrow(50, 92, a - 14); arrow(385, 343, a - 14)
text(48, b + 21, 'loading', 'start', 13); text(48, b + 36, 'siding', 'start', 13)
text(394, b + 21, 'unloading', 'end', 13); text(394, b + 36, 'siding', 'end', 13)
K_ = .32
mx, my = lambda x: 408 + (x - 556) * K_, lambda y: 744 + (y - 140) * K_
o.append(f'<g transform="translate(408 744) scale({K_}) translate(-556 -140)" fill="none" stroke-width="9"><path stroke="#b9babf" stroke-dasharray="14 9" d="M734 296Q760.5 296 760.5 270V167.6Q760.5 147.5 780.6 147.5H871Q891.4 147.5 891.4 167.6V318"/>'
         '<path stroke="#6c6d6f" d="M608 296H871Q891.4 296 891.4 316V450Q891.4 469.8 871 469.8H586Q568 469.8 568 452V336Q568 296 608 296Z"/><path stroke="#6c6d6f" d="M891.4 330C891.4 340 871 343 871 353V361C871 371 891.4 374 891.4 384M891.4 386C891.4 396 871 399 871 409V417C871 427 891.4 430 891.4 440"/></g>')
for n, y, dy in ((1, 385, 3), (2, 322, -3)):
    o.append(f'<circle cx="{mx(891.4):.1f}" cy="{my(y):.1f}" r="2.4" fill="{BLUE}"/><circle cx="{mx(891.4) + 14:.1f}" cy="{my(y) + dy:.1f}" r="8.5" fill="{BLUE}"/>')
    text(round(mx(891.4) + 14, 1), round(my(y) + dy + 4.2, 1), n, z=11.5, w=600, c='#fff')
text(mx(724), my(396), 'kitchen', z=12.5)
text(mx(655), my(222), 'wellness', z=12.5)
for n, y, t in ((1, 888, 'Between ELEV-LOAD-01 and ELEV-UNLOAD-01, on the east side of the kitchen.'), (2, 906, 'From Phase 2: where the wellness line joins. In Phase 3: also at the wye.')):
    o.append(f'<circle cx="54" cy="{y - 4.5}" r="8" fill="{BLUE}"/>'); text(54, y - .3, n, z=11.5, w=600, c='#fff'); text(68, y, t, 'start', 13)

# beer sidings
card(562, 654, 190, 270)
text(578, 678, 'Beer sidings', 'start', 15, 600)
text(578, 697, 'For the beer train only.', 'start', 13.5)
sets(612, 712, 'rR', .66); sets(702, 755, 'R', .66, low=True)
caption(612, 818, ('Creep in',), 438); caption(702, 818, ('Creep out',), 438)
for i, t in enumerate(('Otherwise they show', 'stop. Each barrier arm', 'has its own signal,', 'not shown here.')):
    text(578, 858 + i * 17, t, 'start', 13)

# the masts
card(764, 654, 306, 270)
text(780, 678, 'The three kinds of mast', 'start', 15, 600)
o.append('<path d="M784 818H1050" stroke="#a4793f" stroke-width="6"/>')
for x, l, low, t in ((826, 'gr', 0, 'entry'), (917, 'r', 0, 'main'), (1008, 'r', 1, 'siding')):
    n, s = 3 * len(l), .9
    top = 794 - (len(l) * 48 + (8 if low else 24)) * s
    o.append(f'<path d="M{x} 812V832" stroke="#808183" stroke-width="{1.5 + len(l)}" fill="none"/><rect x="{x - 1.8}" y="{top + 20:.1f}" width="3.6" height="{794 - top - 20:.1f}" fill="#808183"/>')
    sets(x, round(top, 1), l, s, plate=t == 'main', foot=False)
    o.append(f'<rect x="{x - 22}" y="793" width="44" height="22" rx="3" fill="#e9e9eb" stroke="{MUTE}" stroke-width="1.5"/>')
    for i in range(n):
        o.append(f'<rect x="{x - n * 3.3 + i * 6.6 + 1.3:.1f}" y="799" width="4" height="10" rx="1" fill="#c99a5b"/>')
    text(x, 846, t, z=13, w=600)
for i, t in enumerate(('Green, yellow, red: 5 mm lights.', 'One small resistor per light, in the foot.', 'Soldered at the bench, wired to the turnout box.', 'Normal turnout: 6 + 3 + 3 = 12 lights.')):
    text(780, 866 + i * 16, t, 'start', 12.8)
o.append('</svg>')

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'turnout-signals-names.svg')
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
print(out)
