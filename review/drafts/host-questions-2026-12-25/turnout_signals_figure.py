# Draws the turnout signal figure for the stakeholder report (SVG).
# Host, 2026-12-25: only the lights a signal needs, and every light pattern must follow CROR (forms in docs/cror-signals.md, 1.3 and 2.4).
import io, os, sys
R, Y, G, O = '#ff2a36', '#ffc21a', '#19d267', '#55575b'
INK, MUTE, BLUE, TRACK = '#2b2c30', '#6c6d6f', '#0000dd', '#2b2c30'
LIGHT = '#8485dd'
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


def arrow(x1, x2, y, c=BLUE, w=2.4):
    d = 10 if x2 > x1 else -10
    o.append(f'<path d="M{x1} {y}H{x2 - d * .8}" stroke="{c}" stroke-width="{w}" fill="none"/><path d="M{x2} {y}L{x2 - d} {y - 3.2}V{y + 3.2}Z" fill="{c}"/>')


def travel(x, y, right, above):
    """Direction of travel: a short light arrow nearest the track, its label stacked on it. (x, y) = arrow centre."""
    arrow(x - 22 if right else x + 22, x + 22 if right else x - 22, y, LIGHT, 2)
    text(x, y - 11 if above else y + 20, 'direction of travel', z=13, c=LIGHT)


def stop(x, y, h=11):
    o.append(f'<path d="M{x} {y - h}V{y + h}" stroke="#d8121f" stroke-width="3.4"/>')


def card(x, y, w, h):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#f7f7f9" stroke="#d9dade"/>')


W, H = 1100, 966
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="D-DIN, Bahnschrift, Segoe UI, Arial, sans-serif"><title>KITT turnout signals</title><rect width="{W}" height="{H}" fill="#fff"/>')
text(30, 40, 'TURNOUT SIGNALS', 'start', 24, 400, MUTE)
text(30, 64, 'Each signal has only the lights it needs. A red mark on the track is where the train stops. Not to scale.', 'start', 15)

card(30, 84, 560, 122)
text(46, 108, 'The lights follow CROR', 'start', 15, 600)
for i, t in enumerate(('CROR is the Canadian Rail Operating Rules, the rule book from Transport Canada for', 'running trains in Canada. Its signals tell the driver how fast to go. KITT uses four:', 'normal speed, slow, creep and stop. The rule number is under each light. Rays mean', 'the light flashes. A signal with no lights on means stop (rule 27).')):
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
travel(110, MY + 21, True, False)
sets(690, MY - 66, 'r', .62, plate=True); text(708, MY - 42, 'Main signal', 'start', 15, 600, BLUE)
travel(900, MY - 21, False, True)
sets(690, SY + 15, 'r', .62, low=True); text(708, SY + 38, 'Siding signal', 'start', 15, 600, BLUE)
travel(900, SY + 21, False, False)

# entry
card(30, 436, 560, 206)
text(46, 460, 'Entry signal: two ways to go, two sets', 'start', 15, 600)
for x, l, c, r in ((66, 'rr', ('Stop',), 439), (142, 'gr', ('Main: go',), 405), (240, 'yr', ('Main: go, ready', 'to stop at the', 'next signal'), 411), (344, 'yy', ('Main: go, slow', 'at the next', 'signal'), 409), (436, 'rg', ('Siding: go', 'slowly'), 431), (530, 'rY', ('Siding: slowly,', 'ready to stop at', 'the next signal'), 435)):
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
card(30, 654, 520, 296)
text(46, 678, 'Two turnouts end to end', 'start', 15, 600)
text(46, 697, 'Main: two sets, because the train can run straight on or bend off.', 'start', 13.5)
text(46, 714, 'Siding: one low set, because every way out bends.', 'start', 13.5)
a, b = 786, 830
o.append(f'<g fill="none" stroke="{TRACK}" stroke-width="5" stroke-linecap="round"><path d="M50 {a}H385"/><path d="M50 {b}H122C160 {b} 164 {a} 202 {a}"/><path d="M233 {a}C271 {a} 275 {b} 313 {b}H385"/></g>')
for x in (112, 323):
    stop(x, a, 8); stop(x, b, 8)
    sets(x, a - 60, 'rr', .4); sets(x, b + 10, 'r', .4, low=True)
text(217, a - 25, 'no train stops here:', z=13); text(217, a - 10, 'no entry signals', z=13)
arrow(54, 90, a - 13, LIGHT, 2); arrow(381, 345, a - 13, LIGHT, 2)
text(48, b + 21, 'Creston', 'start', 13); text(48, b + 36, 'siding', 'start', 13)
text(394, b + 21, 'Nelson', 'end', 13); text(394, b + 36, 'siding', 'end', 13)
K_ = .292
mx, my = lambda x: 397 + (x - 440) * K_, lambda y: 742 + (y - 140) * K_
P_ = {'N1': 'M608 296H725', 'L1': 'M725 296Q760.5 296 760.5 262', 'L2': 'M796 296Q760.5 296 760.5 262', 'L3': 'M725 296H796', 'N2': 'M891.4 264Q891.4 296 862 296H796', 'WQ': 'M804 147.5C814 147.5 813 163.5 823 163.5H849C859 163.5 858 147.5 868 147.5', 'WB': 'M568 446C568 436 546 433 546 423V381C546 371 568 368 568 358', 'WW': 'M760.5 262V167.6Q760.5 147.5 780.6 147.5H871Q891.4 147.5 891.4 167.6V440',
      'S1': 'M891.4 440V450Q891.4 469.8 871 469.8H566Q546 469.8 546 490V500', 'WC': 'M586 469.8Q568 469.8 568 452V336Q568 296 608 296', 'WYE': 'M528 296Q568 296 568 336V352', 'NB': 'M442 296H608', 'NS': 'M442 312.4L463 296'}
o.append(f'<g transform="translate(397 742) scale({K_}) translate(-440 -140)" fill="none" stroke-width="9"><path stroke="#6c6d6f" d="{"".join(P_.values())}"/><path stroke="#6c6d6f" stroke-dasharray="13 8" d="M891.4 330C891.4 340 871 343 871 353V361C871 371 891.4 374 891.4 384M891.4 386C891.4 396 871 399 871 409V417C871 427 891.4 430 891.4 440"/>'
         '<path stroke="#2b2c30" stroke-width="13" d="M463 296H528M891.4 372V398M568 346V364"/></g>')
for n, x, y, dx, dy in ((1, 891.4, 385, 13, 0), (2, 568, 355, 13, 0), (3, 495, 296, 0, -14)):
    o.append(f'<circle cx="{mx(x):.1f}" cy="{my(y):.1f}" r="2.6" fill="{BLUE}" stroke="#fff" stroke-width="1"/><circle cx="{mx(x) + dx:.1f}" cy="{my(y) + dy:.1f}" r="8.5" fill="{BLUE}"/>')
    text(round(mx(x) + dx, 1), round(my(y) + dy + 4.2, 1), n, z=11.5, w=600, c='#fff')
text(round(mx(722), 1), round(my(392), 1), 'kitchen', z=12.5)
text(round(mx(826), 1), round(my(228), 1), 'well-', z=11.5); text(round(mx(826), 1), round(my(228) + 12, 1), 'ness', z=11.5)
for n, y, t in ((1, 890, 'In the kitchen, between Creston and Nelson, if both are built.'), (2, 908, 'Beside the kitchen, between the siding at C and the wye.'), (3, 926, 'Phase 3: between the north passing siding and the wye. The signals')):
    o.append(f'<circle cx="54" cy="{y - 4.5}" r="8" fill="{BLUE}"/>'); text(54, y - .3, n, z=11.5, w=600, c='#fff'); text(68, y, t, 'start', 13)
text(68, 942, 'on the wye side are not designed yet.', 'start', 13)

# beer sidings
card(562, 654, 190, 296)
text(578, 678, 'Beer sidings, if built', 'start', 15, 600)
text(578, 697, 'Creston and Nelson only.', 'start', 13.5)
sets(612, 712, 'rR', .66); sets(702, 755, 'R', .66, low=True)
caption(612, 818, ('Creep in',), 438); caption(702, 818, ('Creep out',), 438)
for i, t in enumerate(('Otherwise: stop.', 'Trains on the main see', 'the normal lights. Each', 'barrier arm has its own', 'signal, not shown here.')):
    text(578, 858 + i * 17, t, 'start', 13)

# the masts
card(764, 654, 306, 296)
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
for i, t in enumerate(('5 mm lights, each with a resistor in the foot.', 'Soldered at the bench, wired to the turnout hut.', 'Normal turnout: 6 + 3 + 3 = 12 lights.', 'Turnout hut: one Arduino Mega, 68 usable pins.', 'Planned: 56 used, 12 spare. Lights take 18:', '12 signals, 3 block lights, 3 street lamps.')):
    text(780, 865 + i * 15.6, t, 'start', 12.8)
o.append('</svg>')

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'turnout-signals-names.svg')
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
print(out)
