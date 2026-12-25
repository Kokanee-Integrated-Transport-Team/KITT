# Layout map with its three phases, for the stakeholder report. Track pieces are read from the map page, so both stay the same.
import io, math, os, re, sys
NEXT = '--next' in sys.argv  # preview: real-life text and the longer siding (host's sketch, 2026-12-25), before the host says yes
D = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(D, 'train-paths', 'index.html'), encoding='utf-8').read()
P = dict(re.findall(r"(\w+):'(M[^']+)'", src[src.index('const P={'):src.index('};', src.index('const P={'))]))
def length(d):
    n = [float(v) if v[-1] not in 'MHVQLCA' else v for v in re.findall(r'[MHVQLCA]|-?[\d.]+', d)]; x = y = s = 0.0; i = 0; c = ''
    while i < len(n):
        if isinstance(n[i], str): c = n[i]; i += 1
        if c in 'ML': q = (n[i], n[i + 1]); s += math.dist((x, y), q) if c == 'L' else 0; x, y = q; i += 2; c = 'L' if c == 'M' else c
        elif c == 'H': s += abs(n[i] - x); x = n[i]; i += 1
        elif c == 'V': s += abs(n[i] - y); y = n[i]; i += 1
        elif c == 'A': s += math.pi * n[i]; x, y = n[i + 5], n[i + 6]; i += 7  # the only arc is a half circle
        else:
            k = 2 if c == 'Q' else 3; pt = [(x, y)] + [(n[i + 2 * j], n[i + 2 * j + 1]) for j in range(k)]; i += 2 * k; last = pt[0]
            for m in range(1, 201):
                t = m / 200; w = pt
                while len(w) > 1: w = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(w, w[1:])]
                s += math.dist(last, w[0]); last = w[0]
            x, y = pt[-1]
    return s


total = lambda: sum(length(v) for k, v in P.items() if k != 'WB') / 36.1
M0 = total(), length(P['SS']) / 36.1
if NEXT: P['SS'] = 'M496.5 452 C496.5 440 513 436 513 424 V410 Q513 368 471 368 H203 L180 386.2'
M1 = total(), length(P['SS']) / 36.1
print('track now %.1f m, siding %.2f m; drawn %.1f m, siding %.2f m; clear length minus 2 x 0.89 m' % (M0 + M1))
C = {1: '#0000dd', 2: '#1a9fd8', 3: '#f08519'}
PH = {1: 'N1 N2 E0 E1 LOAD E2 E3 UNLOAD S1 WLOW WC WJ WTOP'.split(), 2: ['WELL'], 3: 'WYE ARRS SM SS UT NM NS NB NA'.split()}
assert set(P) == set(sum(PH.values(), []) + ['WB']), set(P) ^ set(sum(PH.values(), []))
T = {1: [(891.4, 330), (891.4, 382), (891.4, 390), (891.4, 440)], 3: [(460, 386.2), (180, 386.2), (180, 296), (501, 296)]}
if NEXT: T[3][0] = (496.5, 452)
# roughed in during Phase 1 (host's mark-up): both wellness turnouts, the arrival turnout and the whole wye, with their first bit of track
RI = [(728, 296), (891.4, 316), (586, 469.8), (608, 296), (568, 352), (528, 296)]
RT = ['M728 296 H734 Q760.5 296 760.5 270', 'M891.4 290 V318', 'M586 469.8 H566 Q546 469.8 546 490', P['NA'], P['WYE']]
INK, MUTE = '#2b2c30', '#6c6d6f'
o = []


def text(x, y, t, a='middle', z=14, w=400, c='#3f4043', e=''):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{c}"{e}>{t}</text>')


XH = 58 if NEXT else 0  # extra height of the cards for the real routes
W, H = 1100, 932 + XH
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="D-DIN, Bahnschrift, Segoe UI, Arial, sans-serif"><title>KITT layout and its three phases</title><rect width="{W}" height="{H}" fill="#fff"/>')
text(30, 40, 'THE LAYOUT IN THREE PHASES', 'start', 24, 400, MUTE)
text(30, 64, ('Plan view' if NEXT else 'Seen from above') + '. Not measured on site yet: every length is an estimate.', 'start', 15)
K = 1.247
o.append(f'<g transform="translate({30 - 74.5 * K + 1:.1f} {82 - 120 * K + 1:.1f}) scale({K})">')
o.append('<g fill="none" stroke="#d3d4d7" stroke-width="2.5"><path d="M478 554.5 H74.5 V120 H907.2 V495.1 H601 V484 M601 455 V348.8"/><path d="M74.5 554.5 V405 H478 V554.5"/><path d="M800.1 120 V277.3 H907.2"/></g>')
rm = ' letter-spacing=".08em"'
for x, y, t in ((340 if NEXT else 330, 346 if NEXT else 350, 'WORKSTATIONS'), (670, 230, 'LOUNGE'), (840, 222, 'WELLNESS'), (840, 234, 'ROOM'), (276, 486, 'OFFICES AND BOARDROOM'), (610, 528, 'ARRIVAL'), (672, 402, 'KITCHEN')):
    text(x, y, t, z=10, c='#9b9ca1', e=rm)
for n in (3, 2, 1):
    o.append(f'<g fill="none" stroke="{C[n]}" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{P[k]}"/>' for k in PH[n]) + '</g>')
# openings in the wall, with hatches
for x, y, w, h in ((795.5, 135, 9, 25), (879, 272.8, 25, 9)):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<path d="{P["WELL"]}" fill="none" stroke="{C[2]}" stroke-width="4.6"/>')
text(808, 172, 'hatch 1', 'start', 9.5); text(874, 270, 'hatch 2', 'end', 9.5)
o.append(f'<g fill="none" stroke="{C[1]}" stroke-width="4.6" stroke-linecap="round">' + ''.join(f'<path d="{q}"/>' for q in RT) + '</g>')
for x, y in RI:
    o.append(f'<circle cx="{x}" cy="{y}" r="4.6" fill="#fff" stroke="{C[1]}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="1.9" fill="#d8121f"/>')
for n in T:
    for x, y in T[n]:
        o.append(f'<circle cx="{x}" cy="{y}" r="4.1" fill="#fff" stroke="{C[n]}" stroke-width="2"/>')
for x, y, w, h, t, a, tx, ty in ((845, 348, 18, 16, 'ELEV-LOAD-01', 'end', 841, 354.5), (845, 405, 18, 16, 'ELEV-UNLOAD-01', 'end', 841, 411.5)):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#e9e9fb" stroke="{C[1]}" stroke-width="1.6"/>')
    text(tx, ty, t, a, 10.5, 600, C[1])
text(841, 368, 'CRESTON', 'end', 12.5, 700, INK); text(841, 425, 'NELSON', 'end', 12.5, 700, INK); text(302, 417, 'PORT OF VANCOUVER', 'middle', 12, 700, INK); text(302, 429, 'Roberts Bank', 'middle', 10.5)
for x, y, t in ((820, 132, 'A'), (872, 200, 'B'), (579.5, 401, 'C'), (302, 397, 'D')):
    o.append(f'<rect x="{x - 7.5}" y="{y - 7.5}" width="15" height="15" rx="1.5" fill="#fff" stroke="{MUTE}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    text(x, y + 4, t, z=11, w=600)
text(130, 280, 'BC Rail Port Line', 'start', 12.5, 600, C[3]); text(568 if NEXT else 572, 288, 'FORT LANGLEY' if NEXT else 'wye, FORT LANGLEY', 'middle', 11.5, 600, C[1])
if NEXT:  # length that stands clear of the turnouts (marks of the map page), rounded down
    text(545, 340, 'wye', 'middle', 11.5, 600, C[1])
    text(340, 328, 'passing siding, fits 7.4 m', 'middle', 9.5); text(340, 362, 'passing siding, fits 9.6 m', 'middle', 9.5)
    text(841, 379.5, 'siding, fits 0.7 m', 'end', 9.5); text(841, 436.5, 'siding, fits 0.6 m', 'end', 9.5)
else: text(330, 330, 'passing sidings', 'middle', 9.5)
text(650, 463, 'Nelson Line', 'start', 12.5, 600, C[1]); text(755, 250, 'Windermere Line', 'end', 12.5, 600, C[2])
o.append(f'<path d="M{700} 540H{700 + 36.1 * 5}M700 536V544M{700 + 36.1 * 5} 536V544" stroke="{INK}" stroke-width="1.4" fill="none"/>')
text(700 + 36.1 * 2.5, 534, 'about 5 m', z=10)
o.append('</g>')
if NEXT:
    text(54, 106, 'THE REAL LINES AND THEIR TRAINS', 'start', 10.5, 600, MUTE, ' letter-spacing=".06em"')
    for j, (n, t, a, b) in enumerate(((1, 'Nelson Line', '222 km, owned by CPKC. Known for freight of the smelter', 'in Trail: lead, zinc and fertilizer.'),
                                      (2, 'Windermere Line', '229 km, owned by CPKC. Long coal trains from the mines', 'near the Crowsnest Pass, and mixed freight.'),
                                      (3, 'BC Rail Port Line', '40 km, owned by the province. Coal and container trains', 'of CN, CPKC and BNSF.'))):
        y = 123 + j * 49
        text(54, y, t, 'start', 13, 600, C[n]); text(54, y + 14.5, a, 'start', 11.8); text(54, y + 28, b, 'start', 11.8)
y0 = 636
cards = ((1, 'Phase 1: Nelson Line, kitchen', ('One loop around the kitchen, on wall shelves', 'about 2.3 m above the floor.', 'Beer is loaded and unloaded by the pool table.', 'Six turnouts for later phases are roughed in', 'now. Their signals stay red.'), ('31 m', '10', '1')),
         (2, 'Phase 2: Windermere Line, wellness', ('A second way around, through the wellness', 'room. It goes through two openings in the wall,', 'each with a hatch.', 'Opens two more places for beer: A and B.', ''), ('43 m', '10', '2')),
         (3, 'Phase 3: BC Rail Port Line, offices', ('A loop past the workstations and the offices.', 'The wye joins it to the Nelson Line, so a train', 'can also turn around.', 'Long passing sidings, and beer at the offices', 'at place D.'), ('98 m' if NEXT else '94 m', '14', '10')))
for i, (n, t, L, F) in enumerate(cards):
    x = 30 + i * 350
    o.append(f'<rect x="{x}" y="{y0}" width="340" height="{228 + XH}" rx="5" fill="#f7f7f9" stroke="#d9dade"/><rect x="{x}" y="{y0}" width="340" height="6" rx="3" fill="{C[n]}"/>')
    text(x + 16, y0 + 30, t, 'start', 16, 600)
    for j, s in enumerate(L):
        text(x + 16, y0 + 52 + j * 17, s, 'start', 13.5)
    if NEXT:
        text(x + 16, y0 + 145, 'The real route', 'start', 13, 600, C[n])
        for j, s in enumerate((('From Cranbrook past Moyie Lake, Yahk and Creston,', 'then along Kootenay Lake to Nelson. Until about', '1931, rail cars crossed the lake by barge.'),
                               ('From Golden along the Columbia River, between the', 'Rockies and the Purcell Mountains, past Radium Hot', 'Springs and Canal Flats, to Fort Steele.'),
                               ('From Langley through Surrey and Delta to the sea at', 'Roberts Bank. The port there has a coal terminal and', 'a container terminal.'))[i]):
            text(x + 16, y0 + 161 + j * 15.5, s, 'start', 12.8)
    for (v, s), dx in zip(zip(F, ('of track in use', 'turnouts', 'routes' if n > 1 else 'route')), (16, 128, 262)):
        text(x + dx, y0 + 166 + XH, v, 'start', 24, 400, C[n]); text(x + dx, y0 + 184 + XH, s, 'start', 12.5)
    # every number in the phase colour; the number of new ones is bold only when there are any
    num = lambda s: re.sub(r'\*(\d+)', lambda m: f'<tspan fill="{C[n]}" font-weight="{700 if int(m[1]) else 400}">{m[1]}</tspan>', re.sub(r'(?<![*\d])(\d+)(?!\d)', f'<tspan fill="{C[n]}">\\1</tspan>', s))
    text(x + 128, y0 + 200 + XH, num(('*10 new', '10 existing + *0 new', '10 existing + *4 new')[i]), 'start', 12.5, 400, MUTE)
    text(x + 128, y0 + 216 + XH, num(('4 in use, 6 for later', '6 in use, 4 for later', 'all 14 in use')[i]), 'start', 12.5, 400, MUTE)
text(30, 887 + XH, 'Each phase includes the ones before it.', 'start', 13)
o.append(f'<circle cx="290" cy="{882.5 + XH}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'); text(301, 887 + XH, 'turnout', 'start', 13)
o.append(f'<circle cx="372" cy="{882.5 + XH}" r="5.4" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="372" cy="{882.5 + XH}" r="2.2" fill="#d8121f"/>'); text(384, 887 + XH, 'turnout roughed in during Phase 1, not used yet, its signal stays red', 'start', 13)
o.append(f'<rect x="30" y="{898 + XH}" width="15" height="15" rx="1.5" fill="#fff" stroke="{MUTE}" stroke-width="1.2" stroke-dasharray="3 2"/>'); text(52, 910 + XH, 'possible place for a beer stop: A and B for loading or unloading, C and D for unloading', 'start', 13)
if NEXT:
    text(1070, 887 + XH, 'fits: the longest train that can wait there', 'end', 13)
    text(1070, 910 + XH, 'Our trains: beer 0.45 m, passenger 4.7 m, freight 5.1 m', 'end', 13)
o.append('</svg>')
out = os.path.join(D, 'report', 'fig', 'layout-map.svg') if not NEXT else os.path.join(D, 'layout-map-next.svg')
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(o)); print(out)
