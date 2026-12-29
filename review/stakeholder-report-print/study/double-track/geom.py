"""geom.py: track paths of the layouts compared in the double track study (paper only, nothing measured).

Map units: x east, y south, 36.1 units per metre (turning-design.md lines 57 to 60; curves are sketches, +-15 %).
Sources of the paths:
  layout-map/index.html line 202 (const P): every as-drawn section       [MAP]
  study/layout-study/variants.py line 22 (GEO): TB, TS (TSL, ARA, WLOW, ARRS redrawn), S2      [VAR]
  this file, DT_*: the double track with handover, PROPOSED here (design.md section 1)

Layouts:
  AD   as drawn (Phase 3, without the optional Creston and Nelson sidings CR, NL)
  SL   as drawn plus the two short links: TB (hatch 2 triangle leg) and TS (south triangle leg, arrival bend redrawn)
  DT   double track with handover (this study): second track B inside the kitchen east and south sides,
       crossover X1 near hatch 2, crossover X2 near the kitchen west wall
  DTS  DT plus the arrival link (south triangle leg) on the line of the wye stem
  DOG  a pure two-loop line (only for the polarity test of the coordinator's reading; not a proposal)
"""
import os, re, io, math, sys, json
H = os.path.dirname(os.path.abspath(__file__))
G1 = os.path.normpath(os.path.join(H, '..', '..', 'rev100', 'pages', '100-layout-map'))
sys.path.insert(0, G1)
import g1map                                   # read only: subpaths(), metres(), ROOM outline, P from the map page
U = 36.1
P = dict(g1map.P)                              # [MAP] line 202

# ---------------------------------------------------------------- the double track, proposed (design.md 1.1)
S = 9.0                                        # track centres, map units (0.249 m): spacing of S2 to S1 in [VAR] line 19/22 comment
XA = 891.4                                     # track A, kitchen east side, as drawn [MAP]
XB = XA - S                                    # track B, inside: 882.4
YA = 469.8                                     # track A, kitchen south side, as drawn [MAP]
YB = YA - S                                    # track B, inside: 460.8
R_N = 33.0                                     # north curve of B: 0.914 m, the 0.91 m (36 in) advised for 85 ft cars [TD line 115]
R_C = 22.0                                     # B corners: 0.609 m, the host's 610 mm (24 in) [D-825 (2)]
XT2 = XB - R_N                                 # turnout T2 on N2: 849.4
YX1B, YX1A = 332.0, 384.0                      # crossover X1: point on B, point on A (A point = K2 of the map, end of CM)
XX2A, XX2B = 664.0, 612.0                      # crossover X2: point on A, point on B
YQ = 438.8                                     # where B joins the kitchen west side (x 568): 460.8 - 22

DT_NEW = {
    'N2a': f'M891.4 264 Q891.4 296 862 296 H{XT2:g}',                            # TE to T2 (part of N2)
    'N2b': f'M{XT2:g} 296 H796',                                                 # T2 to TL (part of N2)
    'B1':  f'M{XT2:g} 296 A{R_N:g} {R_N:g} 0 0 1 {XB:g} {296+R_N:g} V{YX1B:g}',   # T2, curve, to X1 on B
    'XD1': f'M{XB:g} {YX1B:g} C{XB:g} {(YX1B+YX1A)/2:g} {XA:g} {(YX1B+YX1A)/2:g} {XA:g} {YX1A:g}',  # crossover X1 diagonal (drawn as an S)
    'B2':  f'M{XB:g} {YX1B:g} V{YB-R_C:g} A{R_C:g} {R_C:g} 0 0 1 {XB-R_C:g} {YB:g} H{XX2B:g}',      # X1 to X2 on B
    'XD2': f'M{XX2A:g} {YA:g} C{(XX2A+XX2B)/2:g} {YA:g} {(XX2A+XX2B)/2:g} {YB:g} {XX2B:g} {YB:g}',   # crossover X2 diagonal
    'B3':  f'M{XX2B:g} {YB:g} H{568+R_C:g} A{R_C:g} {R_C:g} 0 0 1 568 {YQ:g}',    # X2 to the kitchen west side
    'NW':  f'M891.4 386 V{YB-R_C:g}',                                            # A: NW ends where its redrawn corner starts
    'S1a': f'M891.4 {YB-R_C:g} A{R_C+S:g} {R_C+S:g} 0 0 1 {XB-R_C:g} 469.8 H{XX2A:g}',  # A: corner redrawn 0.86 m, concentric with B's corner, to X2
    'S1b': f'M{XX2A:g} 469.8 H586',                                              # A: X2 to the start of ARRS (TS left out)
    'WC':  f'M568 {YQ:g} V358',                                                  # kitchen west side, now from where B joins
}
TB = 'M852 296 A39.4 39.4 0 0 1 891.4 335.4'                                     # [VAR] GEO
TS = {'S1': P['S1'].replace('H586', 'H592'), 'WLOW': 'M592 469.8 A24 24 0 0 1 568 446',
      'ARA': 'M592 469.8 A24 24 0 0 0 568 493.8 V500',
      'ARRS': 'M568 500 A35.75 35.75 0 0 1 496.5 500 V414.8 Q496.5 386.2 468 386.2 H452', 'TSL': 'M568 446 V500'}   # [VAR] GEO

def layout(name):
    L = {k: v for k, v in P.items() if k not in ('CR', 'NL')}
    if name == 'AD':
        return L
    if name == 'SL':                                                             # [VAR] GEO with ONTB and ONTS
        L.update({'N2': 'M852 296 H796', 'NX': 'M891.4 264 Q891.4 296 862 296 H852', 'TB': TB,
                  'E1': 'M891.4 264 V335.4', 'CM': 'M891.4 335.4 V389.4', 'E2': 'M891.4 389.4 V391.4',
                  'NW': 'M891.4 391.4 V445.4', 'S1': P['S1'].replace('M891.4 440', 'M891.4 445.4')})
        L.update({k: v for k, v in TS.items() if k != 'S1'}); L['S1'] = L['S1'].replace('H586', 'H592')
        return L
    if name in ('DT', 'DTS'):
        for k in ('N2', 'S1', 'WLOW', 'WB', 'WC'): L.pop(k)
        L.update(DT_NEW)
        if name == 'DTS':                                                        # arrival link: A runs into the redrawn arrival curve
            L['S1b'] = f'M{XX2A:g} 469.8 H592'; L['ARA'] = TS['ARA']; L['ARRS'] = TS['ARRS']; L['TSL'] = f'M568 {YQ:g} V500'
        return L
    if name == 'DOG':                                                            # pure two loops joined by the double track
        D = layout('DT')
        for k in ('N1', 'L1', 'L3', 'NA', 'WTOP', 'N2a'): D.pop(k)
        # north loop: WE runs on into E1 (track A) only (no TE); N2 runs on into B1 (track B) only (no T2)
        # south loop: ARRS end on A, WC end on B; the wye keeps only its WYE leg (no NA, no WTOP), no kitchen north side
        return D
    raise KeyError(name)

PHASE1 = set('N2 N2a N2b NX L2 WW WA WT WQ WX WE'.split())
OFFS = set('ARRS SM SS UT NM NS NB NA WYE TSL ARA'.split())
LEFT_OUT = set(['L3'])                         # map page method: L3 not counted (page 100 sources)
def phase(k, name):
    if k in PHASE1: return 1
    if k in OFFS: return 3
    if name == 'SL' and k in ('WLOW', 'S1'): return 2
    return 2
def metres(d): return g1map.metres(d)

def track_table(name):
    L = layout(name); out = {1: 0.0, 2: 0.0, 3: 0.0}; per = {}
    for k, d in L.items():
        if k in LEFT_OUT: continue
        m = metres(d); per[k] = m; out[phase(k, name)] += m
    return out, per

def pts(d): return [p for s in g1map.subpaths(d, .25) for p in s]

def min_dist(d1, d2):
    a, b = pts(d1), pts(d2)
    return min(math.dist(p, q) for p in a[::2] for q in b[::2])

if __name__ == '__main__':
    R = {}
    for n in ('AD', 'SL', 'DT', 'DTS'):
        t, per = track_table(n); R[n] = {'phase_added_m': {k: round(v, 2) for k, v in t.items()}, 'sections_m': {k: round(v, 2) for k, v in per.items()}}
        print(n, 'added per phase, m:', {k: round(v, 2) for k, v in t.items()}, 'total', round(sum(t.values()), 2))
    L = layout('DT'); m = lambda k: metres(L[k])
    print('\nDT pieces, m:', {k: round(m(k), 2) for k in ('N2a', 'N2b', 'B1', 'XD1', 'B2', 'XD2', 'B3', 'S1a', 'S1b', 'WC')})
    print('B total (B1+B2+B3):', round(m('B1') + m('B2') + m('B3'), 2), ' crossovers:', round(m('XD1'), 2), round(m('XD2'), 2))
    east_par = (YB - R_C - YX1B) / U; south_par = ((XB - R_C) - XX2B) / U
    print('parallel straight on the east side (X1 on B to the corner):', round((YB - R_C - (296 + R_N)) / U, 2), 'm; south side corner to X2:', round(south_par, 2), 'm')
    print('X1 to X2 along B:', round((metres(f"M{XB:g} {YX1B:g} V{YB-R_C:g} A{R_C:g} {R_C:g} 0 0 1 {XB-R_C:g} {YB:g} H{XX2B:g}")), 2), 'm')
    # clearances
    print('\nclearances, map units and metres:')
    for a, b in (('B2', 'S1a'), ('B2', 'CM'), ('B2', 'NW'), ('B3', 'ARRS'), ('B1', 'N2a'), ('B1', 'E1'), ('B2', 'E2')):
        dd = min_dist(L[a], L[b]); print(f'  {a} to {b}: {dd:.1f} units = {dd/U:.3f} m')
    print('  B1 to the hatch 2 wall line y 277.3:', round((296 - 277.3) / U, 3), 'm (B1 starts on N2 at y 296 and runs south)')
    print('  B at the kitchen west wall x 601: y', YB, '; opening on the map y 455 to 484 [MAP] line 114; B is', round((YB - 455) / U, 3), 'm from its north end, A', round((484 - YA) / U, 3), 'm from its south end')
    print('  east outline x 907.2 to A:', round((907.2 - XA) / U, 3), 'm; south outline y 495.1 to A:', round((495.1 - YA) / U, 3), 'm')
    print('  T2 to W-G3 (877, 293):', round((877 - XT2) / U, 3), 'm; minus the turnout 0.26 m:', round((877 - XT2) / U - .26, 3), 'm; N2 west of T2 to TL:', round((XT2 - 796) / U, 3), 'm')
    print('  TB as drawn would leave T2 on the same tangent as B1: radius 1.09 m against 0.914 m')
    # SE corner spacing
    a, b = pts(L['S1a']), pts(f'M{XB:g} {YB-R_C-2:g} V{YB-R_C:g} A{R_C:g} {R_C:g} 0 0 1 {XB-R_C:g} {YB:g}')
    print('  SE corner, least distance A to B:', round(min(math.dist(p, q) for p in a for q in b) / U, 3), 'm; SW: B3 curve to ARRS', round(min_dist(L['B3'], L['ARRS']) / U, 3), 'm')
    R['DT_constants'] = dict(S=S, XB=XB, YB=YB, R_N=R_N, R_C=R_C, XT2=XT2, X1=(YX1B, YX1A), X2=(XX2A, XX2B), YQ=YQ)
    R['DT_paths'] = {k: L[k] for k in DT_NEW}
    json.dump(R, open(os.path.join(H, 'geom.json'), 'w'), indent=1)
