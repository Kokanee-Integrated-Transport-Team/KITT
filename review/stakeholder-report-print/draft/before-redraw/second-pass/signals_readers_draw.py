# Draws the redrawn pages of 60-turnout-signals.html (all but the text page and the parts page) and all pages of 64-readers.html: one question per page.
# 3D pictures: signals_readers_render.py. Track lines and page style: layout-study/pages/draw.py. python -I signals_readers_draw.py
import io, json, os, re
D = os.path.dirname(os.path.abspath(__file__)); LS = os.path.normpath(os.path.join(D, '..', '..', 'layout-study', 'pages'))
src = io.open(LS + '/draw.py', encoding='utf-8').read(); G = {'__file__': LS + '/draw.py'}; exec(src[:src.index('BP,WT=N')], G)
T, track, plan, MAIN, tag = G['T'], G['track'], G['plan'], G['MAIN'], G['tag']
Q = json.load(io.open(D + '/signals_readers_points.json'))
BLUE, INK, GR, LINE, TRK, RED, GREEN = '#0000dd', '#2f3034', '#6c6d6f', '#b4b6bb', '#55575b', '#c8102e', '#12863c'
def lines(x, y, l, fs=18, b=0, c=INK, a='start', d=22): return ''.join(T(x, y + d * i, s, fs, b, c, a) for i, s in enumerate(l))
def note(*l): return ''.join(T(0, 704 - 23 * (len(l) - 1 - i), s, 17, 0, GR) for i, s in enumerate(l))
def page(q, ans, body, foot=()): return T(0, 26, q.upper(), 26, 0, GR) + T(0, 62, ans, 20, 1) + body + note(*foot)
def sec(o, t): return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{G["FONT"]}" fill="{INK}"><title>{t}</title>\n<rect width="1000" height="715" fill="#fff"/>\n{o}</svg></section>'
def img(n, x, y, w, h, k=1): return f'<image href="fig/sr-{n}.jpg" x="{x}" y="{y}" width="{w*k:.1f}" height="{h*k:.1f}"/>\n'
def lead(q, to, l, a='start', sub=()):  # q: point on the part, to: end of the line, where the words stand
    e = {'start': 7, 'end': -7, 'middle': 0}[a]; y = to[1] + (6 if a != 'middle' else (-10 - 21 * len(sub) if to[1] < q[1] else 22))
    return f'<path d="M{q[0]:.1f} {q[1]:.1f}L{to[0]:.1f} {to[1]:.1f}" stroke="{BLUE}" stroke-width="1.5"/><circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="3" fill="{BLUE}"/>' + T(to[0] + e, y, l, 18, 1, INK, a) + lines(to[0] + e, y + 21, sub, 17, 0, INK, a, 21)
def arrow(x1, y, x2, c=GR, w=2.4):
    s = 1 if x2 > x1 else -1
    return f'<path d="M{x1} {y}H{x2-8*s}" stroke="{c}" stroke-width="{w}"/><path d="M{x2} {y}l{-11*s} -5v10Z" fill="{c}"/>'
COL = {'g': '#19d267', 'y': '#ffc21a', 'r': '#ff2a36'}
def mast(x, y, heads, k=1.0, plate=0, pole=30, flash=None):  # y: top of the mast; heads: one letter per head, the light that is on, or None
    o = f'<g transform="translate({x} {y}) scale({k})">'; h = len(heads) * 48 - 3
    o += f'<rect x="-2" y="{h-1}" width="4" height="{pole+(20 if plate else 0)}" fill="#808183"/><rect x="-10" y="{h+pole+(20 if plate else 0)-2}" width="20" height="6" rx="1.5" fill="#6c6d6f"/>'
    for i, on in enumerate(heads):
        o += f'<rect x="-9" y="{48*i}" width="18" height="45" rx="4" fill="#2b2c30"/>'
        for j, c in enumerate('gyr'):
            cy = 48 * i + 8.5 + 14 * j; o += f'<circle cx="0" cy="{cy}" r="5.6" fill="{COL[c] if on == c else "#55575b"}"/>'
            if flash == i and on == c: o += ''.join(f'<path d="M{13*s} {cy}h{6*s}M{12.4*s} {cy-5}l{5*s} -3.4M{12.4*s} {cy+5}l{5*s} 3.4" stroke="#b98900" stroke-width="1.8" stroke-linecap="round" fill="none"/>' for s in (1, -1))
    if plate: o += f'<rect x="-8.5" y="{h+5}" width="17" height="17" rx="1.5" fill="#fff" stroke="#2b2c30" stroke-width="1.4"/><text x="0" y="{h+18.5}" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2c30">A</text>'
    return o + '</g>\n'
def mh(heads, k, plate=0, pole=30): return (len(heads) * 48 + 1 + pole + (20 if plate else 0)) * k  # height of a mast
stop = lambda x, y: f'<path d="M{x} {y-17}V{y+17}" stroke="{RED}" stroke-width="5"/>'

def s1():
    ym, ys, k = 330, 450, 1.25
    o = f'<g fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"><path d="M10 {ym}H990"/><path d="M400 {ym}C500 {ym} 520 {ys} 620 {ys}H990"/></g>'
    o += stop(290, ym) + stop(720, ym) + stop(720, ys)
    o += mast(290, ym + 26, 'gr', k) + mast(720, ym - 24 - mh('r', k, 1), 'r', k, 1) + mast(720, ys + 26, 'r', k, 0, 8)
    o += arrow(20, ym - 24, 150) + arrow(980, ym - 24, 850) + arrow(980, ys - 24, 850)
    o += T(20, ym - 38, 'train', 17, 0, GR) + T(980, ym - 38, 'train', 17, 0, GR, 'end') + T(980, ys - 38, 'train', 17, 0, GR, 'end')
    o += T(470, ym - 18, 'turnout', 17, 0, GR, 'middle') + T(990, ym + 29, 'main track', 17, 0, GR, 'end') + T(990, ys + 29, 'siding', 17, 0, GR, 'end')
    o += T(262, ym + 62, 'Entry signal', 20, 1, BLUE, 'end') + lines(262, ym + 86, ['two routes ahead:', 'two heads of three lights'], 18, a='end')
    o += T(692, ym - 118, 'Main signal', 20, 1, BLUE, 'end') + lines(692, ym - 94, ['one route ahead: one head.', 'A plate: absolute stop'], 18, a='end')
    o += T(692, ys + 62, 'Siding signal', 20, 1, BLUE, 'end') + lines(692, ys + 86, ['one route ahead, always slow:', 'one low head'], 18, a='end')
    return page('Where do the signals stand?', 'One on each of the three tracks that meet at a turnout. A train stops at the red mark.', o,
        ('Turnout: a track switch. Head: a group of three lights. Each signal has only the lights it needs: 12 lights per turnout.', 'The siding signal stands to the left of its track, which the rules permit.', 'Not constructed. Not to scale.'))
def s2():
    X = [215, 345, 487, 640, 787, 920]; o = ''; H = [['Stop'], ['Proceed'], ['Proceed,', 'prepare to stop', 'at next signal'], ['Proceed,', 'next signal', 'at slow speed'], ['Slow', 'speed'], ['Slow speed,', 'prepare to stop', 'at next signal']]
    o += f'<rect x="284" y="98" width="432" height="502" rx="6" fill="#f4f5f7"/><rect x="728" y="98" width="272" height="502" rx="6" fill="#f4f5f7"/>'
    o += T(500, 124, 'Straight through', 18, 0, GR, 'middle') + T(864, 124, 'Through the curve', 18, 0, GR, 'middle')
    for x, l in zip(X, H): o += lines(x, 152, l, 17, 1, INK, 'middle', 20)
    for y, n, sub in ((272, 'Entry signal', '2 heads'), (415, 'Main signal', '1 head, A plate'), (528, 'Siding signal', '1 low head')): o += T(0, y, n, 19, 1, BLUE) + T(0, y + 22, sub, 17, 0, INK)
    for y in (350, 470): o += f'<path d="M0 {y}H1000" stroke="#d3d4d8"/>'
    o += f'<path d="M0 562H1000" stroke="#d3d4d8"/>'
    k = 1.0
    for x, h, f in ((X[0], 'rr', None), (X[1], 'gr', None), (X[2], 'yr', None), (X[3], 'yy', None), (X[4], 'rg', None), (X[5], 'ry', 1)): o += mast(x, 211, h, k, 0, 30, f)
    for x, h in ((X[0], 'r'), (X[1], 'g'), (X[2], 'y')): o += mast(x, 358, h, k, 1, 26)
    for x, h, f in ((X[0], 'r', None), (X[4], 'g', None), (X[5], 'y', 0)): o += mast(x, 482, h, k, 0, 14, f)
    o += T(0, 587, 'Rule number', 17, 0, GR) + ''.join(T(x, 587, r, 17, 0, GR, 'middle') for x, r in zip(X, ('439', '405', '411', '409', '431', '435')))
    return page('What do the lights mean?', 'Red alone means stop. Any green or yellow light allows the train to proceed.', o,
        ('Rays: flashing light. A plate: red is an absolute stop. An unlit signal counts as stop (rule 27).', 'Rules: Canadian Rail Operating Rules, Transport Canada.', 'Not designed yet: signals at the beer sidings (rule 438, flashing red, is planned there), the triangle and the wye.'))
def s3():
    ym, ys, k = 300, 420, 1.2; o = f'<rect x="330" y="{ym-26}" width="340" height="52" rx="8" fill="#fbe4e7"/>'
    o += f'<g fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"><path d="M10 {ym}H990"/><path d="M10 {ys}H200C300 {ys} 320 {ym} 420 {ym}"/><path d="M990 {ys}H800C700 {ys} 680 {ym} 580 {ym}"/></g>'
    for x in (150, 850): o += stop(x, ym) + stop(x, ys) + mast(x, ym - 24 - mh('rr', k, 0, 20), 'rr', k, 0, 20) + mast(x, ys + 24, 'r', k, 0, 8)
    o += T(500, ym - 66, 'No signal here', 20, 1, RED, 'middle') + T(500, ym - 42, 'no train may stop between the turnouts', 18, 0, INK, 'middle')
    o += arrow(10, ym - 24, 100) + arrow(990, ym - 24, 900) + arrow(10, ys - 24, 100) + arrow(990, ys - 24, 900)
    o += T(178, ym - 118, 'Main signal', 20, 1, BLUE) + lines(178, ym - 94, ['two heads, as an entry signal'], 18) + T(822, ym - 118, 'Main signal', 20, 1, BLUE, 'end') + lines(822, ym - 94, ['two heads'], 18, a='end')
    o += T(178, ys + 52, 'Siding signal', 20, 1, BLUE) + lines(178, ys + 76, ['one low head, always slow'], 18) + T(822, ys + 52, 'Siding signal', 20, 1, BLUE, 'end') + lines(822, ys + 76, ['one low head'], 18, a='end')
    o += T(0, 566, 'Where this occurs', 18, 1)
    for i, (a, b) in enumerate((('Phase 3:', 'between the north office siding and the wye'), ('Optional:', 'in the kitchen, if both beer sidings there are constructed; beside the kitchen, if the siding at C is constructed'))): o += T(0, 592 + 25 * i, a, 18) + T(84, 592 + 25 * i, b, 18)
    return page('What if two turnouts meet?', 'The two turnouts share their signals: four in all, and none between them.', o, ('Wye: the track triangle where a train can turn. Its own signals are not designed yet.', 'Not constructed. Not to scale.'))
def s4():
    m, f = Q['mast'], Q['foot']; k1, k2 = 1.0, .98; mx, my, fx, fy = 85, 88, 430, 170; M = lambda n: (mx + m[n][0] * k1, my + m[n][1] * k1); F = lambda n: (fx + f[n][0] * k2, fy + f[n][1] * k2)
    o = img('mast', mx, my, 250, 540, k1) + img('foot', fx, fy, 560, 400, k2)
    o += T(0, 106, 'Entry signal, cut open', 18, 0, GR) + T(fx, 106, 'Foot, enlarged', 18, 0, GR)
    a = M('led'); o += lead(a, (a[0] + 48, a[1] + 6), 'lights')
    a = M('mast'); o += lead(a, (a[0] - 48, a[1]), 'hollow mast', 'end')
    a = M('foot'); o += lead(a, (a[0] - 52, a[1] - 34), 'foot', 'end')
    c = (fx - 24, 420); b = M('foot'); o += f'<path d="M{b[0]+48:.0f} {b[1]-30:.0f}L{fx+150} 190M{b[0]+48:.0f} {b[1]+46:.0f}L{fx+10} 480" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="5 5"/>'
    a = F('wires'); o += lead(a, (a[0] + 64, 136), '7 conductors from the lights', sub=('0.05 mm² (30 AWG)',))
    a = F('res'); o += lead(a, (a[0] + 78, a[1] - 66), 'one resistor per light', sub=('limits the current',))
    a = F('tie'); o += lead(a, (a[0] - 116, a[1] + 150), 'cable tie', 'end', ('takes the pull',))
    a = F('cable'); o += f'<path d="M{a[0]-90:.1f} {a[1]+14:.1f}L{a[0]-90:.1f} {a[1]+44:.1f}" stroke="{BLUE}" stroke-width="1.5"/><circle cx="{a[0]-90:.1f}" cy="{a[1]+14:.1f}" r="3" fill="{BLUE}"/>' + T(1000, a[1] + 64, 'ribbon cable to the turnout hut', 18, 1, INK, 'end') + T(1000, a[1] + 85, '10 conductors, 0.08 mm² (28 AWG)', 17, 0, INK, 'end')
    return page('How is a signal wired?', 'Inside the hollow mast, down to the foot, then through the shelf to the turnout hut.', o,
        ('Turnout hut: the controller enclosure beside the turnout. All soldering is done at the bench, not at the shelf.', 'Main and siding signals: 4 conductors in the mast, 5 in the cable. Shelf hole: 14 mm (9/16 in). Not constructed or tested.'))
def s5():
    N = [('#ff8a1f', '+5 V', ''), ('#19c267', 'green', 'main'), ('#ff8a1f', '+5 V', ''), ('#19c267', 'green', 'siding'), ('#ff8a1f', '+5 V', ''), ('#f0bd12', 'yellow', 'siding'), ('#f0bd12', 'yellow', 'main'), ('#ff8a1f', '+5 V', ''), ('#ff2a36', 'red', 'main'), ('#ff2a36', 'red', 'siding')]
    o = T(0, 116, 'Ribbon cable of an entry signal, 10 conductors side by side', 18, 0, GR)
    for i, (c, a, b) in enumerate(N):
        x = 4 + i * 100; o += f'<rect x="{x}" y="146" width="92" height="66" rx="12" fill="{c}"/>' + T(x + 46, 238, a, 18, a == 'green', INK, 'middle') + T(x + 46, 260, b, 17, 0, GR, 'middle')
    o += f'<path d="M50 136V128H250V136M250 136V128H450V136" fill="none" stroke="{INK}" stroke-width="0"/>'
    y = 330; o += T(0, y, 'If the green conductor', 18, 0, GR) + T(420, y, 'the green light', 18, 0, GR); y += 18
    for a, b, bad in (('touches the +5 V supply beside it', 'stays dark, which counts as stop', 0), ('breaks', 'stays dark, which counts as stop', 0), ('touches 0 V, or a light that is switched on', 'could light by mistake, and this is not detected', 1)):
        o += f'<path d="M0 {y}H1000" stroke="#d3d4d8"/>' + T(0, y + 36, a, 19) + T(420, y + 36, b, 19, 1, RED if bad else GREEN); y += 58
    return page('Can a damaged cable show a false green?', 'It is unlikely, because each green conductor lies between two supply conductors. A test must confirm it.', o,
        ('The hut switches a light on by connecting its conductor to 0 V. The +5 V supply is shared by all lights.', 'Main and siding signals use the same order with 5 conductors: +5 V, green, +5 V, yellow, red.', 'Not constructed or tested. The test on a crushed cable is outstanding.'))

def r1():
    c = Q['cutaway']; k = 1.0; ox, oy = 190, 82; P = lambda n: (ox + c[n][0] * k, oy + c[n][1] * k)
    o = img('cutaway', ox, oy, 620, 430, k) + f'<g transform="translate({ox} {oy}) scale({k})">{Q["canName"]}'
    q, w = c['t0'], c['r0']
    for t in (.3, .52, .74): x = q[0] + (w[0] - q[0]) * t; y = q[1] + (w[1] - q[1]) * t; o += f'<path d="M{x-14-t*10:.1f} {y-3:.1f}Q{x:.1f} {y+9:.1f} {x+14+t*10:.1f} {y-3:.1f}" fill="none" stroke="#fff" stroke-width="5"/><path d="M{x-14-t*10:.1f} {y-3:.1f}Q{x:.1f} {y+9:.1f} {x+14+t*10:.1f} {y-3:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
    o += '</g>'
    o += lead(P('tag'), (208, 230), 'tag', 'end', ('25 mm (1 in), under the car',)) + lead(P('reader'), (208, 415), 'reader', 'end', ('below the track',)) + lead(P('cable'), (600, 452), 'cable to the turnout hut')
    S = (('Tag', 'has a fixed number,', 'needs no battery'), ('Reader', 'reads the number', 'as the train passes'), ('Turnout hut', 'passes it on with', 'the reader location'), ('Main computer', 'finds the train that', 'has this number'))
    for i, s in enumerate(S):
        x = i * 262; o += T(x, 530, s[0], 20, 1, BLUE) + lines(x, 556, s[1:], 18)
        if i < 3: o += arrow(x + 186, 523, x + 236, BLUE)
    return page('How does the railway know which train is passing?', 'A reader below the track reads a tag under every locomotive and every car.', o,
        ('RFID, radio-frequency identification: a reader (PN532, 13.56 MHz) reads a small tag by radio.', 'Tag to reader: at most 25 mm (1 in), calculated. Published range: 50 to 70 mm (2 to 2 3/4 in) in free air, not yet tested under track.', 'Not constructed. 15 readers and 50 tags are on order.'))
RD = {1: [(814, 296), (776, 147.8), (851.8, 161.1), (836, 147.5), (891.4, 212)], 2: [(707, 296), (891.4, 282), (604, 469.8), (568, 380), (549, 377.4)], 3: [(470, 386.2), (302, 386.2), (203.7, 368), (166.1, 297.2), (439, 296), (439.2, 314)]}
def r2():
    k = 1.07; ox, oy = 50, 100; X = lambda x: (x - 74) * k + ox; Y = lambda y: (y - 120) * k + oy
    o = plan(ox, oy, k, track(MAIN + ['WB', 'WQ', 'NS', 'SS'], LINE, 4))
    for x, y, s in ((660, 425, 'Kitchen'), (276, 520, 'Offices'), (822, 240, 'Wellness'), (822, 257, 'room')): o += T(X(x), Y(y), s, 17, 0, '#7b7d82', 'middle')
    for n, l in RD.items():
        for x, y in l: o += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="10.2" fill="{BLUE}" stroke="#fff" stroke-width="1.6"/><text x="{X(x):.1f}" y="{Y(y)+5:.1f}" font-size="15" font-weight="600" fill="#fff" text-anchor="middle">{n}</text>'
    o += tag(X(836), Y(128), 'A') + tag(X(869), Y(212), 'B') + tag(X(302), Y(412), 'D')
    o += tag(X(588), Y(408), 'C') + f'<path d="M{X(549)-10:.1f} {Y(377.4)-3:.1f}L{X(533):.1f} {Y(362):.1f}" stroke="{INK}" stroke-width="1.5"/>' + lines(X(530), Y(343), ['only with the', 'siding at C'], 17, a='end', d=20)
    for i, (n, p, t) in enumerate(((1, 'Phase 1', '5 readers'), (2, 'Phase 2', '5 more'), (3, 'Phase 3', '6 more'))):
        x, y = X(100), Y(160) + 30 * i; o += f'<circle cx="{x}" cy="{y}" r="10.2" fill="{BLUE}"/><text x="{x}" y="{y+5:.1f}" font-size="15" font-weight="600" fill="#fff" text-anchor="middle">{n}</text>' + T(x + 20, y + 6, p + ':', 18, 1) + T(x + 92, y + 6, t, 18)
    return page('Where are the readers?', 'One in every stretch of track where a train can stop: 16 in the complete layout.', o,
        ('A: loading at the fridge. B: unloading in the wellness room. C: possible extra stop. D: unloading at the offices.', 'Proposed locations. 15 readers are on order; the 16th is needed only if the siding at C is constructed.'))
def table(cols, rows, y, h, fs=18, hl=()):
    o = ''.join(T(x, y, t, 17, 0, GR) for x, t in cols); y += 14
    for i, r in enumerate(rows):
        o += f'<path d="M0 {y}H1000" stroke="#d3d4d8"/>'
        for j, ((x, _), c) in enumerate(zip(cols, r)):
            l = c.split('|'); o += lines(x, y + h / 2 + 6 - 11 * (len(l) - 1), l, fs, j == 0)
        y += h
    return o
def r3():
    o = table(((0, 'What happens'), (330, 'Response')), (('One tag is not read', 'The train continues.|A lift does not move without a valid reading.'), ('Three misses in a row', 'The train finishes its movement.|It gets no new one until an operator has inspected it.'),
        ('The last car is not read', 'The track behind the train stays reserved|until a later reader reads the car.'), ('An unexpected tag is read', 'The trains concerned are stopped.|If the tag is unknown, all trains are stopped.'), ('A reader fails', 'The turnout and its signals keep working.|The hut reports the fault.')), 122, 84, 19)
    return page('What if a tag is not read?', 'The train continues, but no lift moves without a valid reading.', o,
        ('A reader never reports track as clear, because it sees only passing tags. That is the task of the occupancy detectors.', 'Planned, not constructed or tested.'))
def r4():
    o = table(((0, 'Measure'), (225, 'Hazard reduced'), (560, 'Why it is needed')), (
        ('Reader', 'Track is reserved|for the wrong train', 'The occupancy detector shows that a train is there,|not which one, for example after a computer restart.'),
        ('One reader|per block', 'A train moves against its route,|toward another train', 'A locomotive can be placed facing the other way.|The order of the readers gives the direction.'),
        ('Tag on every car', 'A train runs into a detached car,|or a lift moves without the beer car', 'A coupler can open. Detectors sense a car only by its|resistor wheelsets, which are planned for all cars.'),
        ('Separate 5 V|supply and fuse', 'A damaged reader cable|shuts down the turnout hut', 'A screw or a hatch can pinch the cable.|Turnout and signals must keep working.'),
        ('Cover', 'Track voltage reaches|the turnout hut', 'A loose conductor or a screw can touch the reader,|which has no electrical isolation from the hut.')), 122, 86, 17)
    return page('Which hazards do the readers reduce?', 'Mainly two: a train mistaken for another, and a car left behind.', o,
        ('Block: a stretch of track that only one train may occupy. Resistor wheelset: an axle that draws a small current, so that the car is detected.', 'Direction is also checked by infrared beams at the turnouts, and the first move of a train is slow, on clear track.', 'One reader per block instead of the two on the test track. Planned, not constructed or tested.'))
def r5():
    o = f'<rect x="60" y="130" width="190" height="250" rx="8" fill="#eaf5ef" stroke="#1f7a4d" stroke-width="2"/>' + T(155, 246, 'Reader', 22, 1, INK, 'middle') + T(155, 272, 'below the track', 18, 0, INK, 'middle')
    o += f'<rect x="750" y="130" width="190" height="250" rx="8" fill="#f1f1f3" stroke="{GR}" stroke-width="2"/>' + T(845, 246, 'Turnout hut', 22, 1, INK, 'middle') + T(845, 272, 'beside the turnout', 18, 0, INK, 'middle')
    for y, c, t, d in ((168, '#ff3040', '+5 V supply', 0), (226, '#34363c', '0 V', 0), (284, '#19a45a', 'tag number', 1), (342, '#e0a800', 'commands', -1)):
        o += f'<path d="M250 {y}H750" stroke="{c}" stroke-width="6"/>' + T(500, y - 12, t, 18, 0, INK, 'middle')
        if d: o += f'<path d="M{(748 if d>0 else 252)} {y}l{-20*d} -11v22Z" fill="{c}"/>'
    for i, (a, b) in enumerate((('0.20 mm² (24 AWG)', ('conductor size, proposed',)), ('3 readers per hut', ('possible; at most 2 are planned',)), ('0.75 A fuse', ('for all readers of one hut;', 'each draws 0.18 A, calculated')))):
        x = 60 + i * 330; o += T(x, 470, a, 24, 1) + lines(x, 498, b, 18)
    return page('How is a reader connected?', 'By one shielded cable with four conductors, at most 1 m (3 ft) long, to the nearest turnout hut.', o,
        ('Shield: a metal layer around the conductors that keeps electrical noise out. Up to 2 m (6 ft 6 in) only after a bench test.', 'At a lift, the reader connects to the controller of that lift, which is designed on paper.', 'Not constructed or tested.'))
def r6():
    a, b = Q['above'], Q['below']; k = 1.0; oy = 118; bx = 520; A = lambda n: (a[n][0] * k, oy + a[n][1] * k); B = lambda n: (bx + b[n][0] * k, oy + b[n][1] * k)
    o = img('above', 0, oy, 480, 250, k) + img('below', bx, oy, 480, 250, k)
    o += T(0, 108, 'Above the shelf', 21, 1) + T(bx, 108, 'Below the shelf', 21, 1, GREEN) + T(bx + 158, 108, 'recommended', 18, 0, GREEN)
    p = A('reader'); o += lead(p, (p[0] - 60, p[1] + 42), 'reader', 'end'); p = A('cable'); o += lead(p, (p[0] + 34, p[1] - 52), 'cable', 'start', ('in a covered trench',)); p = A('hut'); o += lead((p[0] + 90, p[1] - 22), (p[0] + 150, p[1] - 66), 'turnout hut')
    p = B('reader'); o += lead(p, (p[0] + 22, p[1] - 74), 'reader'); p = B('cable'); o += lead(p, (p[0] - 30, p[1] + 36), 'cable in clips', 'end')
    rows = (('Repair', 'from above, close to the ceiling', 'from below; the track stays in place'), ('Interference', 'beside the energized rails, approx. 30 mm (1 1/4 in)', 'at least 50 mm (2 in) from track conductors'), ('Damage', 'by a derailed train or a dropped tool', 'by a ladder or a box: cover strip planned'), ('Appearance', 'hidden in the scenery', 'visible from the floor: cover strip planned'))
    y = 400
    for r in rows: o += f'<path d="M0 {y}H1000" stroke="#d3d4d8"/>' + T(0, y + 34, r[0], 18, 1) + T(125, y + 34, r[1], 17.5) + T(610, y + 34, r[2], 17.5); y += 54
    return page('Should the reader cable run above or below the shelf?', 'Below: the cable can be repaired without disturbing the track.', o,
        ('Above the shelf only where the shelf cannot be drilled, for example over a bracket. Hole below the reader: 8 mm (5/16 in).', 'To reach the reader itself, the track must be lifted in both cases. The 50 mm (2 in) is preliminary.', 'Not constructed or tested.'))
def r7():
    c = Q['cover']; k = 1.0; ox, oy = 30, 110; P = lambda n: (ox + c[n][0] * k, oy + c[n][1] * k); o = img('cover', ox, oy, 460, 420, k)
    o += lead((436, 214), (505, 196), 'lid', 'start', ('1 mm (0.04 in)',)) + lead((418, 306), (505, 300), 'reader') + lead((436, 376), (505, 376), 'tray'); p = P('slot'); o += lead(p, (p[0] - 50, p[1] + 34), 'cable opening', 'end')
    for i, (h, l) in enumerate((('Size', ('47 x 45 x 6.5 mm', '(1.9 x 1.8 x 0.26 in)')), ('Material', ('plastic without metal or carbon,', 'as both weaken the radio field')), ('Location', ('in a pocket in the shelf, 7 mm (0.3 in)', 'deep, below the cork and the track')))):
        o += T(690, 190 + i * 112, h, 20, 1, BLUE) + lines(690, 216 + i * 112, l, 18, d=24)
    return page('How is the reader protected?', 'By a printed plastic cover, so that no rail, conductor or screw can touch it.', o,
        ('Cork below the track damps noise and evens out the shelf.', 'The cover adds an estimated 1.5 to 3 mm (1/16 to 1/8 in) between tag and reader. To be tested: reading at 25 mm (1 in).', 'Not constructed or tested.'))

def out(f): o = f(); t = re.search('>([^<]+)</text>', o)[1]; small = [s for s in re.findall(r'font-size="([\d.]+)"', o) if float(s) * .96 < 14 and s not in ('14',)]; assert not small, (t, small); print(len(re.sub('<[^>]+>', ' ', o).split()), 'words', t); return sec(o, t)
if __name__ == '__main__':
    M = '<!-- made by signals_readers_draw.py -->\n'; rd = lambda p: io.open(p, encoding='utf-8').read()
    def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    n = os.path.join(D, 'chapters', '60-turnout-signals.html'); S = re.findall(r'<section.*?</section>', rd(n), re.S); text = S[0]; parts = [s for s in S if 'fig/signal-parts.png' in s]; assert len(parts) == 1 and 'class="page' in text[:30]
    wr(n, M + '\n'.join([text, out(s1), out(s2), out(s3), parts[0], out(s4), out(s5)]) + '\n')
    wr(os.path.join(D, 'chapters', '64-readers.html'), M + '\n'.join(map(out, (r1, r2, r3, r4, r5, r6, r7))) + '\n')
