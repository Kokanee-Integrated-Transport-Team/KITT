# Layout map with its three phases, for the stakeholder report. Track pieces are read from the map page, so both stay the same.
import io, math, os, re, sys
NEXT = True  # the old picture with the kitchen first is in the git history; this one waits for the host's yes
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


total = lambda: sum(length(v) for k, v in P.items() if k not in ('CR', 'NL')) / 36.1
M0 = total(), length(P['SS']) / 36.1
M1 = total(), length(P['SS']) / 36.1
ft = lambda v: (lambda v: f'{v} m ({round(v * 3.2808)} ft)' if v >= 4 else f'{v} m ({int(round(v * 39.37)) // 12} ft' + (f' {int(round(v * 39.37)) % 12} in)' if int(round(v * 39.37)) % 12 else ')'))(float(v))
print('track now %.1f m, siding %.2f m; drawn %.1f m, siding %.2f m; clear length minus 2 x 0.89 m' % (M0 + M1))
C = {1: '#1a9fd8', 2: '#0000dd', 3: '#f08519'}  # Windermere, Nelson, BC Rail Port
PH = {1: 'N2 L2 WE WA WT WQ WX WW'.split(), 2: 'N1 L1 L3 E1 CM E2 NW S1 WLOW WC WB WJ WTOP'.split(), 3: 'WYE ARRS SM SS UT NM NS NB NA'.split()}
assert set(P) == set(sum(PH.values(), []) + ['CR', 'NL']), set(P) ^ set(sum(PH.values(), []))
T = {1: [(811, 147.5), (868, 147.5)], 2: [(568, 446), (568, 358)], 3: [(452, 386.2), (180, 386.2), (180, 296), (463, 296)]}
# roughed in for the next phase, in the colour of the phase that lays them
RI = {1: [(725, 296), (796, 296), (760.5, 262), (891.4, 264)], 2: [(586, 469.8), (608, 296), (568, 352), (528, 296)]}
RT = {1: ['M725 296 H700', P['L1'], P['L3'], 'M891.4 264 V308'], 2: ['M586 469.8 H566 Q546 469.8 546 490', P['NA'], P['WYE']]}
W_ = [sum(length(P[k]) for n in range(1, m + 1) for k in PH[n] if k != 'L3') / 36.1 for m in (1, 2, 3)]; print('track per phase', [round(x, 1) for x in W_])
fits = lambda k, a, b: math.floor((length(P[k]) - a - b) / 36.1 * 10) / 10; print('sidings', fits('NS', 32, 32), fits('SS', 32, 32), 'main beside', fits('SM', 25.7, 25.7))
INK, MUTE = '#2b2c30', '#6c6d6f'
o = []


def text(x, y, t, a='middle', z=14, w=400, c='#3f4043', e=''):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{c}"{e}>{t}</text>')


XH = 24 if NEXT else 0  # extra height of the cards for the real routes
W, H = 1100, 932 + XH
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="D-DIN, Bahnschrift, Segoe UI, Arial, sans-serif"><title>KITT layout and its three phases</title><rect width="{W}" height="{H}" fill="#fff"/>')
text(30, 40, 'LAYOUT PLAN AND PHASES', 'start', 24, 400, MUTE)
text(30, 64, ('Plan view' if NEXT else 'Seen from above') + '. Preliminary design, not constructed. Lengths are scaled from the layout drawing, estimated tolerance ±15 %, subject to field verification.', 'start', 15)
K = 1.247
o.append(f'<g transform="translate({30 - 74.5 * K + 1:.1f} {82 - 120 * K + 1:.1f}) scale({K})">')
o.append('<g fill="none" stroke="#d3d4d7" stroke-width="2.5"><path d="M478 554.5 H74.5 V120 H907.2 V495.1 H601 V484 M601 455 V348.8"/><path d="M74.5 554.5 V405 H478 V554.5"/><path d="M800.1 120 V277.3 H907.2"/></g>')
rm = ' letter-spacing=".08em"'
for x, y, t in ((340 if NEXT else 330, 346 if NEXT else 350, 'WORKSTATIONS'), (690, 250, 'LOUNGE'), (838, 243, 'WELLNESS'), (838, 255, 'ROOM'), (276, 486, 'OFFICES AND BOARDROOM'), (610, 528, 'ARRIVAL'), (690, 335, 'KITCHEN')):
    text(x, y, t, z=10, c='#9b9ca1', e=rm)
for n in (3, 2, 1):
    o.append(f'<g fill="none" stroke="{C[n]}" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{P[k]}"/>' for k in PH[n]) + '</g>')
# openings in the wall, with hatches
for x, y, w, h in ((795.5, 135, 9, 25), (879, 272.8, 25, 9)):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<path d="{P["WE"]}{P["WA"]}{P["WT"]}{P["WX"]}{P["WW"]}" fill="none" stroke="{C[1]}" stroke-width="4.6"/>')
text(792, 170, 'hatch 1', 'end', 9); text(836, 171.5, 'bypass', z=9); text(541, 404, 'siding', 'end', 9); text(874, 271, 'hatch 2', 'end', 9); text(760, 310, 'triangle', 'middle', 9.5)
for n in (2, 1):
    o.append(f'<g fill="none" stroke="{C[n]}" stroke-width="4.6" stroke-linecap="round">' + ''.join(f'<path d="{q}"/>' for q in RT[n]) + '</g>')
    for x, y in RI[n]:
        o.append(f'<circle cx="{x}" cy="{y}" r="4.6" fill="#fff" stroke="{C[n]}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="1.9" fill="#d8121f"/>')
for n in T:
    for x, y in T[n]:
        o.append(f'<circle cx="{x}" cy="{y}" r="4.1" fill="#fff" stroke="{C[n]}" stroke-width="2"/>')
# Creston and Nelson: optional sidings, dashed
o.append(f'<path d="M891.4 330 C891.4 340 871 343 871 353 V361 C871 371 891.4 374 891.4 384M891.4 386 C891.4 396 871 399 871 409 V417 C871 427 891.4 430 891.4 440" fill="none" stroke="{C[2]}" stroke-width="2.4" stroke-dasharray="5 4"/>')
for y in (348, 405):
    o.append(f'<rect x="845" y="{y}" width="18" height="16" rx="1.5" fill="#fff" stroke="{C[2]}" stroke-width="1.3" stroke-dasharray="3 2.4"/>')
for y, a, b in ((353, 'CRESTON', '0.7 m (2 ft 4 in): locomotive + 2 flat cars'), (410, 'NELSON', '0.6 m (2 ft): locomotive + 1 flat car')):
    text(841, y, a, 'end', 12.5, 700, INK); text(841, y + 11.5, 'ELEV-LOAD-02, optional' if y < 400 else 'ELEV-UNLOAD-04, optional', 'end', 9.3, 600, C[2]); text(841, y + 23, b, 'end', 9.5)
# the fridge and both lifts of Phase 1
for x, y, w, t in ((828, 122.6, 16, 'A'), (868, 205, 16, 'B')):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="15" rx="1.5" fill="#e4f4fc" stroke="{C[1]}" stroke-width="1.8"/>'); text(x + w / 2, y + 11.5, t, z=11, w=600)
o.append(f'<rect x="847" y="122.6" width="27" height="15" rx="1.5" fill="#fff" stroke="{MUTE}" stroke-width="1.3"/>'); text(860.5, 133.2, 'fridge', z=8.6)
text(812, 184, 'ELEV-LOAD-01', 'start', 9.3, 600, C[1]); text(864, 210, 'ELEV-', 'end', 9.3, 600, C[1]); text(864, 220.5, 'UNLOAD-01', 'end', 9.3, 600, C[1])
text(302, 417, 'PORT OF VANCOUVER', 'middle', 12, 700, INK); text(302, 429, 'Roberts Bank', 'middle', 10.5); text(302, 441, 'ELEV-UNLOAD-02', 'middle', 9.3, 600, C[3])
text(605, 445, 'C: ELEV-UNLOAD-03, optional', 'start', 9.3, 600, C[2]); text(605, 456.5, f"{ft(fits('WB', 30, 30))}: locomotive + {int((fits('WB', 30, 30) - .241) / .2)} flat cars", 'start', 9.5)
o.append(f'<rect x="294" y="389.5" width="16" height="15" rx="1.5" fill="#fef1e2" stroke="{C[3]}" stroke-width="1.8"/>'); text(302, 401, 'D', z=11, w=600)
for x, y, t in ((579.5, 401, 'C'),):
    o.append(f'<rect x="{x - 7.5}" y="{y - 7.5}" width="15" height="15" rx="1.5" fill="#fff" stroke="{MUTE}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    text(x, y + 4, t, z=11, w=600)
text(130, 280, 'BC Rail Port Line', 'start', 12.5, 600, C[3]); text(568, 288, 'FORT LANGLEY', 'middle', 11.5, 600, C[2])
text(545, 340, 'wye', 'middle', 11.5, 600, C[2])
text(340, 328, f"passing siding, {ft(fits('NS', 32, 32))}: 2 locomotives + {int((fits('NS', 32, 32) - .426) / .235)} box cars", 'middle', 9.5); text(340, 362, f"passing siding, {ft(fits('SS', 32, 32))}: 2 locomotives + {int((fits('SS', 32, 32) - .426) / .235)} box cars", 'middle', 9.5)
text(796, 462, 'Nelson Line', 'start', 12.5, 600, C[2]); text(755, 215, 'Windermere Line', 'end', 12.5, 600, C[1])
o.append(f'<path d="M{700} 540H{700 + 36.1 * 5}M700 536V544M{700 + 36.1 * 5} 536V544" stroke="{INK}" stroke-width="1.4" fill="none"/>')
text(700 + 36.1 * 2.5, 534, 'approx. 5 m (16 ft)', z=10)
o.append('</g>')
if NEXT:
    for j, (n, t, a, b) in enumerate(((1, 'Actual Windermere Line, 233 km (145 mi)', 'Long coal trains of Canadian Pacific, often with SD40-2 locomotives.', 'CPKC. In service: mainly coal to the coast, some mixed freight.'),
                                      (2, 'Actual Nelson Line, 222 km (138 mi)', 'Canadian Pacific freight for the smelter in Trail: lead and zinc.', 'Freight only, as the Kootenay Valley Railway of CPKC (to be confirmed).'),
                                      (3, 'Actual BC Rail Port Line, approximately 40 km (25 mi)', "Coal trains of CN, CP and Burlington Northern, on BC Rail track.", 'Owned by the province. Coal trains, and container trains since 1997.'))):
        y = 108 + j * 51
        text(54, y, t, 'start', 13, 600, C[n])
        for k, (l, s) in enumerate((('Mid 1990s', a), ('Today', b))):
            text(54, y + 15 + k * 14, l, 'start', 11.6, 600); text(112, y + 15 + k * 14, s, 'start', 11.6)
y0 = 636
cards = ((1, 'Phase 1: Windermere Line, wellness', ('Four turnouts for Phase 2 are roughed in, including', 'the triangle. Signals toward inactive track stay red.', 'A bypass at A lets trains pass a waiting beer train.'), (f'{W_[0]:.0f} m', '6', '1')),
         (2, 'Phase 2: Nelson Line, kitchen', ('Four turnouts for Phase 3 are roughed in, including', 'the wye. Signals toward inactive track stay red.', 'A siding at C allows two trains to pass.'), (f'{W_[1]:.0f} m', '12', '2')),
         (3, 'Phase 3: BC Rail Port Line, offices', ('Connected to the Nelson Line by the wye. Turning', 'trains there requires polarity reversal, not designed.', 'Two passing sidings; unloading at D, near the offices.'), (f'{W_[2]:.0f} m', '16', '6')))
for i, (n, t, L, F) in enumerate(cards):
    x = 30 + i * 350
    o.append(f'<rect x="{x}" y="{y0}" width="340" height="{228 + XH}" rx="5" fill="#f7f7f9" stroke="#d9dade"/><rect x="{x}" y="{y0}" width="340" height="6" rx="3" fill="{C[n]}"/>')
    text(x + 16, y0 + 30, t, 'start', 16, 600)
    for j, s in enumerate(L):
        text(x + 16, y0 + 52 + j * 17, s, 'start', 13.5)
    if NEXT:
        text(x + 16, y0 + 111, 'Actual route', 'start', 13, 600, C[n])
        for j, s in enumerate((('From Golden along the Columbia River, between the', 'Rockies and the Purcell Mountains, past Radium Hot', 'Springs and Canal Flats, to Fort Steele.'),
                               ('From Cranbrook past Moyie Lake, Yahk and Creston,', 'then along Kootenay Lake to Nelson. Until about', '1931, rail cars crossed the lake by barge.'),
                               ('From Langley through Surrey and Delta to the sea at', 'Roberts Bank. The port there has a coal terminal and', 'a container terminal.'))[i]):
            text(x + 16, y0 + 127 + j * 15.5, s, 'start', 12.8)
    for (v, s), dx in zip(zip(F, (f'({round(W_[n - 1]) * 3.2808:.0f} ft) of track', 'turnouts', 'routes' if n > 1 else 'route')), (16, 128, 262)):
        text(x + dx, y0 + 166 + XH, v, 'start', 24, 400, C[n]); text(x + dx, y0 + 184 + XH, s, 'start', 12.5)
    # every number in the phase colour; the number of new ones is bold only when there are any
    num = lambda s: re.sub(r'\*(\d+)', lambda m: f'<tspan fill="{C[n]}" font-weight="{700 if int(m[1]) else 400}">{m[1]}</tspan>', re.sub(r'(?<![*\d])(\d+)(?!\d)', f'<tspan fill="{C[n]}">\\1</tspan>', s))
    text(x + 128, y0 + 200 + XH, num(('*6 new', '6 existing + *6 new', '12 existing + *4 new')[i]), 'start', 12.5, 400, MUTE)
    text(x + 128, y0 + 216 + XH, num(('2 in use, 4 roughed in', '8 in use, 4 roughed in', 'all 16 in use')[i]), 'start', 12.5, 400, MUTE)
text(30, 887 + XH, 'Each phase includes all preceding phases.', 'start', 13)
o.append(f'<circle cx="290" cy="{882.5 + XH}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'); text(301, 887 + XH, 'turnout', 'start', 13)
o.append(f'<circle cx="372" cy="{882.5 + XH}" r="5.4" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="372" cy="{882.5 + XH}" r="2.2" fill="#d8121f"/>'); text(384, 887 + XH, 'turnout roughed in for the next phase, signal red toward inactive track', 'start', 13)
o.append(f'<rect x="30" y="{898 + XH}" width="15" height="15" rx="1.5" fill="#fff" stroke="{MUTE}" stroke-width="1.2" stroke-dasharray="3 2"/>'); text(52, 910 + XH, 'dashed: optional, from Phase 2 on; Creston and Nelson require 4 additional turnouts', 'start', 13)
if NEXT:
    text(1070, 887 + XH, 'Sidings: longest train that fits, calculated', 'end', 13)
    text(1070, 910 + XH, 'Estimated train lengths: beer 0.45 m (1 ft 6 in), passenger 4.9 m (16 ft), freight 5.1 m (17 ft)', 'end', 13)
o.append('</svg>')
out = os.path.join(D, 'report', 'fig', 'layout-map.svg') if not NEXT else os.path.join(D, 'layout-map-next.svg')
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(o)); print(out)
