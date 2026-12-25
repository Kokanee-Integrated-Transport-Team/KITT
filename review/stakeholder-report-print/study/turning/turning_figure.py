"""Draws turning.svg and the report page 46b-turning.html from the same track as final_check.py. Usage: python -I turning_figure.py ../train-paths/index.html"""
import sys, os, math, io
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import final_check as F
M = F.M; TR = F.track(sys.argv[1], 3, True, True); N = F.Net(TR, F.GTS); W = N.w
CW, CP, CO, INK, MUTE, RED, BLUE, PALE = '#1a9fd8', '#f08519', '#6c6d6f', '#2f3034', '#6c6d6f', '#e01f2d', '#0000dd', '#d9dade'
FONT = "D-DIN,Bahnschrift,'Segoe UI',sans-serif"
pd = lambda p: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in p[::6]+[p[-1]])
def cutp(k): a, d, _ = N.g[k]; return F.cut(TR[a], d)
WIN = ['WW', 'WA', 'WT', 'WQ', 'WX', 'WE']; PORT = ['NB', 'NM', 'NS', 'UT', 'SM', 'SS', 'ARRS']
part = {k: [(CW if k in WIN else CP if k in PORT else CO, p)] for k, p in TR.items()}
for g, far in (('W-G1', 1), ('W-G2', 1), ('W-G3', 0), ('W-G4', 0), ('P-G1', 0), ('P-G2', 0), ('P-G3', 1), ('P-G4', 1)):    # which half of the cut piece lies inside the district
    a, b = cutp(g); c = CW if g[0] == 'W' else CP; part[N.g[g][0]] = [(CO if far else c, a), (c if far else CO, b)]
def walls(w=2.5): return f'<g fill="none" stroke="#d3d4d7" stroke-width="{w}"><path d="M478 554.5H74.5V120H907.2V495.1H601V484M601 455V348.8M74.5 405H478V554.5M800.1 120V277.3H907.2"/></g>'
def tick(g, s=1., col=INK):                                                                      # a gap: two short bars across the track with white between
    a, b = cutp(g); x, y = b[0]; q = next(z for z in b if math.dist(z, b[0]) > 1); d = math.dist(q, b[0]); u, v = (q[0]-x)/d, (q[1]-y)/d; h = 6*s
    ln = lambda o: f'M{x+u*o-v*h:.1f} {y+v*o+u*h:.1f}L{x+u*o+v*h:.1f} {y+v*o-u*h:.1f}'
    return f'<path d="{ln(0)}" stroke="#fff" stroke-width="{3.4*s}" fill="none"/><path d="{ln(-1.7*s)}{ln(1.7*s)}" stroke="{col}" stroke-width="{1.5*s}" fill="none"/>'
def text(x, y, t, z=13, w=400, c=INK, a='start', e=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"{e}>{t}</text>'
def halo(x, y, t, z, w=400, c=INK, a='start'): return text(x, y, t, z, w, c, a, f' stroke="#fff" stroke-width="{z*.28:.1f}" stroke-linejoin="round" paint-order="stroke"')
def base(w=4.6, gaps=True, s=1.):
    o = [walls()]
    for k in sorted(part, key=lambda k: k in ('TB', 'TS')):
        for c, p in part[k]:
            o.append(f'<path d="{pd(p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
            if k in ('TB', 'TS'): o.append(f'<path d="{pd(p)}" fill="none" stroke="#fff" stroke-width="{w*.36:.1f}" stroke-dasharray="{w*.9:.1f} {w*.9:.1f}"/>')
    if gaps: o += [tick(g, s) for g in N.g]
    return ''.join(o)
# where each label stands: gap, text x, y, anchor, end of its leader
LAB = {'W-G1': (722, 273, 'end', (725, 270)), 'W-G2': (786, 273, 'start', (783, 270)), 'W-G3': (850, 316, 'end', (853, 312)), 'W-G4': (921, 303, 'start', (918, 299)),
       'P-G1': (596, 270, 'start', (593, 268)), 'P-G2': (538, 326, 'end', (541, 322)), 'P-G3': (607, 521, 'start', (604, 515)), 'P-G4': (532, 508, 'middle', (549, 494))}
def plan(z, names=False):
    """z: letter size in map units"""
    o = [base()]
    for x, y, t in ((276, 486, 'Offices and boardroom'), (690, 222, 'Lounge'), (838, 200, 'Wellness'), (838, 200+z*1.15, 'room'), (720, 400, 'Kitchen'), (321, 346, 'Workstations')): o.append(text(x, y, t, z, 400, '#9b9ca1', 'middle'))
    for x, y, t in ((836, 139, 'A'), (877, 216, 'B'), (581, 407, 'C'), (302, 405, 'D')): o.append(f'<circle cx="{x}" cy="{y}" r="{z*.72:.1f}" fill="#fff" stroke="{MUTE}" stroke-width="1.2"/>'+text(x, y+z*.35, t, z, 600, MUTE, 'middle'))
    for x, y, w, h in ((796, 135, 8, 25), (880, 273, 24, 8)): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    if names: o += [text(792, 134, 'hatch 1', 10, 400, MUTE, 'end'), text(874, 272, 'hatch 2', 10, 400, MUTE, 'end'), text(541, 404, 'siding', 10, 400, MUTE, 'end'), text(836, 178, 'bypass', 10, 400, MUTE, 'middle')]
    for g, (x, y, a, e) in LAB.items():
        p = cutp(g)[1][0]; o.append(f'<path d="M{p[0]:.1f} {p[1]:.1f}L{e[0]} {e[1]}" stroke="{INK}" stroke-width=".9" fill="none"/>'); o.append(tick(g)); o.append(halo(x, y, f'<tspan font-weight="600">{g}</tspan> {N.g[g][2]}', z, 400, INK, a))
    o.append(f'<path d="M879 309L859 341" stroke="{INK}" stroke-width=".9"/>'+halo(856, 351, '<tspan font-weight="600">TB</tspan> new', z, 400, INK, 'end')); o.append(f'<path d="M569 459L626 444" stroke="{INK}" stroke-width=".9"/>'+halo(629, 447, '<tspan font-weight="600">TS</tspan> new', z))
    return ''.join(o)
def along(path, a, b):
    """points of a way (list of piece, sense) between two distances, map units"""
    out = []; s = 0
    for k, f in path:
        p = TR[k] if f else TR[k][::-1]; L = W[k]; lo, hi = max(a-s, 0), min(b-s, L)
        if hi > lo+.01:
            q = F.cut(p, lo)[1] if lo > 0 else p; r = F.cut(q, hi-lo)[0] if hi-lo < F.ln(q)-.01 else q; out += r
        s += L
    return out
def way(s): return [(k.strip('-'), k[0] != '-') for k in s.split()]
def gate(path, g): 
    s = 0
    for k, f in path:
        if N.g[g][0] == k: return s+(N.g[g][1] if f else W[k]-N.g[g][1])
        s += W[k]
# each turning way: pieces with sense, start, end, gap where the district flips
TURNS = [('U1', 'U2', 'Lounge triangle', 'clockwise to counter-clockwise', 'WTOP N1 L1 WW WA WT WX WE N2 N2b -L3 -N1 -WTOP', 90, 'W-G1', 'W-G3', 'E'),
         ('U5', 'U6', 'Lounge, new leg TB', 'counter-clockwise to clockwise', '-NW -E2 -CM TB N2b L2 WW WA WT WX WE E1 CM NW', 38, 'W-G2', 'W-G4', 'E'),
         ('U3', 'U4', 'Fort Langley wye', 'clockwise to counter-clockwise', 'S1 WLOW WC WJ -WYE -NB -NM -UT -SM -ARRS -ARRSa -S1', 250, 'P-G2', 'P-G3', 'W'),
         ('U7', 'U8', 'Arrival, new leg TS', 'counter-clockwise to clockwise', '-N1 -WTOP -WJ -WC TS ARRS SM UT NM NB NA N1', 40, 'P-G4', 'P-G1', 'W')]
def panel(i, x, y, w, h):
    n, r, place, sense, s, st, gi, go, side = TURNS[i]; p = way(s); tot = sum(W[k] for k, _ in p); bx = (596, 112, 324, 306) if side == 'E' else (66, 112, 850, 450); sc = min(w/bx[2], h/bx[3]); c = CW if gi[0] == 'W' else CP; e = gate(p, go); end = {'E': tot-(75 if i == 0 else 20), 'W': tot-(210 if i == 2 else 40)}[side]; k = 1/sc
    o = [f'<svg x="{x+(w-bx[2]*sc)/2:.1f}" y="{y}" width="{bx[2]*sc:.1f}" height="{bx[3]*sc:.1f}" viewBox="{bx[0]} {bx[1]} {bx[2]} {bx[3]}" overflow="hidden">', walls(1.2*k)]
    o += [f'<path d="{pd(q)}" fill="none" stroke="{PALE}" stroke-width="{2.4*k:.1f}"/>' for q in TR.values()]
    m = gate(p, gi)
    if i == 0: end = e+W['N2b']+(W['N2']-N.g['W-G3'][1])+W['L3']+W['N1']-24
    if i == 1: end = e+(W['E1']-N.g['W-G4'][1])+W['CM']+6
    for a, b, col, q in ((st, m, CO, 2.4), (e, end, CO, 2.4), (m, e, c, 3.2)): o.append(f'<path d="{pd(along(p, a, b))}" fill="none" stroke="{col}" stroke-width="{q*k:.1f}" stroke-linejoin="round"/>')
    t = along(p, e-6-5.1*M, e-6); o.append(f'<path d="{pd(t)}" fill="none" stroke="{INK}" stroke-width="{6*k:.1f}"/>')
    def head(d, col, z):
        a, b = along(p, d-9, d)[0], along(p, d-9, d)[-1]; g = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return f'<path transform="translate({b[0]:.1f} {b[1]:.1f}) rotate({g:.0f}) scale({z*k:.2f})" d="M-7 -5.5L5 0L-7 5.5z" fill="{col}" stroke="#fff" stroke-width=".8"/>'
    o.append(head(st+(m-st)*(.45 if i > 1 else .62 if i == 0 else .22), CO, 1)); o.append(head(end, CO, 1.1)); o += [tick(g, .8*k, INK) for g in (gi, go)]
    q = cutp(go)[1][0]; o.append(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{8*k:.1f}" fill="none" stroke="{RED}" stroke-width="{1.8*k:.1f}"/></svg>')
    return ''.join(o), (e-m)/M
if __name__ == '__main__':
    inside = [panel(i, 0, 0, 100, 100)[1] for i in range(4)]; print('way inside the district', [round(v, 2) for v in inside], 'free with 5.1 m', [round(v-5.1, 1) for v in inside])
    ft = lambda v: f'{v:.1f} m ({v*3.2808:.0f} ft)'
    H = 1000; o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 {H}" width="1100" height="{H}" font-family="{FONT}"><title>Turning every train in both directions: two reversing districts</title><rect width="1100" height="{H}" fill="#fff"/>',
         text(30, 40, 'TURNING TRAINS: TWO REVERSING DISTRICTS', 24, 400, MUTE), text(30, 64, 'Plan view. Proposed, not constructed or tested. Lengths scaled from the layout plan, estimated tolerance ±15 %, subject to field verification.', 15)]
    o.append(f'<g transform="translate({30-74.5*1.2:.1f} {82-120*1.2:.1f}) scale(1.2)">'+plan(11, True)+'</g>')
    for i, (c, a, b) in enumerate(((CW, 'Windermere district', f'11.4 m (37 ft) from gap to gap'), (CP, 'Port district', '30.2 m (99 ft) from gap to gap'), (CO, 'Ordinary track', 'one fixed polarity'))):
        x = 30+i*300; o.append(f'<path d="M{x} 630h34" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'+text(x+44, 628, a, 14, 600)+text(x+44, 645, b, 13))
    o.append(f'<path d="M936 622v16M941 622v16" stroke="{INK}" stroke-width="2"/>'+text(952, 628, 'Gap, both rails', 14, 600)+text(952, 645, 'letter: setting', 13))
    o.append(text(30, 690, 'The path of a turning train at each place', 18, 600)+text(1070, 690, 'Every path is also run the other way round, with the same result.', 14, 400, MUTE, 'end'))
    for i, u in enumerate(TURNS):
        x = 30+i*264; g, v = panel(i, x, 746, 248, 150); o.append(f'<rect x="{x}" y="704" width="248" height="250" rx="4" fill="none" stroke="{PALE}"/>'+text(x+10, 724, f'{u[0]} and {u[1]}: {u[2]}', 14, 600)+text(x+10, 740, u[3], 13)+g)
        o.append(text(x+10, 916, f'enters at {u[6]}, reversal at {u[7]}', 13)+text(x+10, 932, f'{ft(v)} inside', 13)+text(x+10, 948, f'{ft(v-5.1)} spare with the longest train', 13))
    o.append(f'<path d="M30 976h40" stroke="{INK}" stroke-width="6"/>'+text(78, 981, 'longest train, 5.1 m (17 ft), to scale: it stands wholly inside before it reaches the second gap', 13)+f'<circle cx="640" cy="976" r="8" fill="none" stroke="{RED}" stroke-width="1.8"/>'+text(655, 981, 'the polarity of the district is exchanged here', 13)+'</svg>')
    io.open(os.path.join(D, 'turning.svg'), 'w', encoding='utf-8').write('\n'.join(o))
    # ---- report page
    b = lambda x, y, k, t, c=BLUE: f'<circle cx="{x+3}" cy="{y-4.4:.1f}" r="2.6" fill="{c}"/>'+''.join(text(x+12, y+16*j, (f'<tspan font-weight="600">{k}</tspan> ' if j == 0 and k else '')+l) for j, l in enumerate(t.split('|')))
    def box(x, y, w, h, title, items, c=MUTE):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#f7f7fa" stroke="{c}" stroke-width="1.5"/>'+text(x+11, y+19, title, 14.5, 600); yy = y+37
        for it in items: s += b(x+11, yy, *it[:2], *(it[2:])); yy += 16*(it[1].count('|')+1)
        return s
    P = [f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>TURNING TRAINS: TWO REVERSING DISTRICTS</title><rect width="1000" height="715" fill="#fff"/>',
         text(0, 24, 'TURNING TRAINS: TWO REVERSING DISTRICTS', 26, 400, MUTE), text(0, 47, 'Proposed design, not constructed or tested. Two long track sections with exchangeable polarity, sized so that every train can turn, whichever way it runs.', 14)]
    S = .735; P.append(f'<g transform="translate({2-74.5*S:.1f} {64-120*S:.1f}) scale({S})">'+plan(17.5)+'</g>')
    for i, (c, t) in enumerate(((CW, 'Windermere district'), (CP, 'Port district'), (CO, 'ordinary track'))): x = i*160+[0, 6, -30][i]; P.append(f'<path d="M{x+3} 397h22" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'+text(x+32, 401.5, t))
    P.append(f'<path d="M438 390v14M442 390v14" stroke="{INK}" stroke-width="1.6"/>'+text(450, 401.5, 'gap in both rails, with setting'))
    P.append(text(684, 78, 'Why Two Long Districts', 16, 600)); y = 97
    for k, t in (('Polarity:', 'which rail is fed from which side of|the supply. A turned train meets it exchanged,|which is a short circuit without provisions'), ('District:', 'a track section with its own power|output, cut off by gaps in both rails'), ('Wellness room:', '11.4 m (37 ft), gap to gap'), ('BC Rail Port Line:', '30.2 m (99 ft)'), ('Longest train:', '5.1 m (17 ft), estimated. It stands|wholly inside before the polarity is exchanged'), ('Spare length:', '6.3 m (21 ft) or more (scaled)'), ('Superseded:', 'sections of 1.45 and 1.7 m (4 ft 9 in|and 5 ft 6 in), too short for most trains')): P.append(b(684, y, k, t)); y += 16*(t.count('|')+1)+2
    P.append(text(684, y+14, 'Two Added Legs', 16, 600)); y += 33
    for k, t in (('Reason:', 'the track as drawn turns clockwise trains|only; the reverse needs a leg laid the other way'), ('TB:', '1.7 m (5 ft 7 in), two turnouts, Phase 2'), ('TS:', '1.5 m (4 ft 11 in), two turnouts, Phase 3')): P.append(b(684, y, k, t)); y += 16*(t.count('|')+1)+2
    P.append(text(0, 430, 'Four Paths, Each Usable in Both Directions of Travel', 16, 600)+text(1000, 430, 'black: longest train, to scale; red circle: polarity is exchanged here', 13, 400, MUTE, 'end'))
    for i, u in enumerate(TURNS): x = i*252; g, v = panel(i, x, 474, 240, 100); P.append(f'<path d="M{x} 438h240" stroke="{PALE}"/>'+text(x, 453, u[2], 13, 600)+text(x, 469, u[3], 13)+g)
    P.append(box(1, 583, 324, 130, 'How the Polarity Is Exchanged', [('Automatic:', 'the output reverses at the first short|circuit a wheel makes at a gap'), ('Time limit:', '5 ms (per firmware), before the|overcurrent protection of the next output acts'), ('Inrush current', '(peak at switch-on) may also cause|a reversal: to be tested; soft start recommended')]))
    P.append(box(338, 583, 324, 130, 'Rule for Several Trains', [('One booking', 'covers the whole way to a standing|place; no long train waits in the wellness room'), ('One setting', 'for all gaps in use in a district'), ('Beer goes first,', 'the oldest order before the others'), ('Simulated, Phase 3:', '16 direction mixes, 192 h,|no conflict, no deadlock (simplified model)')]))
    P.append(box(675, 583, 324, 130, 'To Be Decided or Verified', [('Legs TB and TS.', 'Recommended: yes, both'), ('Gap locations', 'before Phase 1 track is laid'), ('Reversal time', 'and inrush current: bench test', RED), ('Passenger train:', 'curves as drawn are tighter than|advised, 0.91 m (36 in)', RED), ('All lengths:', 'field verification', RED)], BLUE))
    P.append('</svg></section>'); io.open(os.path.join(D, '46b-turning.html'), 'w', encoding='utf-8').write('\n'.join(P))
