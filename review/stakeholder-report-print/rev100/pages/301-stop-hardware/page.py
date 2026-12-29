import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD}
SW = {'built': 'BUILT, TESTED', 'bought': 'BOUGHT', 'designed': 'DESIGNED', 'proposed': 'PROPOSED', 'unknown': 'NOT KNOWN'}
def dev(s, x, y, w, h, head, lines, stat):
    c = SC[stat]; s.r(x, y, w, h, '#fff', c, 1.6)
    s.t(x+7, y+16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x+7, y+16+14*(i+1), l, 12, GR, 400, 'start', 0)
    s.t(x+7, y+16+14*(len(lines)+1), SW[stat], 12, c, 600, 'start', 0)
def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def pw(s, p, dash=''): s.p(pts(p), INK, 2.2, dash=dash)
def lg(s, p, dash=''): s.p(pts(p), BL, 1.3, dash=dash, ex=f'marker-end="url(#m{BL[1:]})"')
def tk(s, x1, y, x2): s.l(x1, y-2.5, x2, y-2.5, GN, 1.6); s.l(x1, y+2.5, x2, y+2.5, GN, 1.6)
def coil(s, x, y, lab):
    s.l(x, y, x, y+10, INK, 1.2); s.r(x-20, y+10, 40, 20, '#fff', INK, 1.2); s.t(x, y+25, lab, 12, INK, 600, 'middle', 0)

s = S(960, 434)
A, B, C, D = 0, 232, 496, 742
# row 1 and 2: stop loop and status
dev(s, A, 0, 168, 62, 'Master buttons, RESET M', ['MS1, ES5, MS2, ES6: 2 NC each', 'latching, forced open'], 'proposed')
dev(s, A, 82, 168, 62, 'EST, RESET T', ['EST: 2 NC, latching', 'RESET: press and release'], 'proposed')
dev(s, B, 0, 178, 62, 'SR-M safety relay', ['two channels, 4 contacts', 'type not chosen'], 'proposed')
dev(s, B, 82, 178, 62, 'SR-T safety relay', ['channels: see Contacts page', 'type not chosen'], 'proposed')
dev(s, C, 0, 178, 62, 'Loop supply', ['24 V 1 A, Class 2, floating', 'always on; 1 A fuse'], 'proposed')
dev(s, C, 82, 178, 62, 'Two status optos', ['across coils K-S1a, K-S1b;', 'across coil K-T1'], 'proposed')
dev(s, D, 0, 218, 62, 'Hut 0: Arduino Mega 2560', ['two stop inputs, pins not chosen', 'board: pin test 67 of 68 pass'], 'proposed')
dev(s, D, 82, 218, 62, 'Raspberry Pi 5 (R.O.N.A.L.D.)', ['indication only; cannot reset', 'replacement ordered (host)'], 'bought')
lg(s, [(168, 22), (B-2, 22)]); s.t(200, 16, 'W80, W86a', 12, BL, 600, 'middle')
lg(s, [(168, 104), (B-2, 104)]); s.t(200, 98, 'W85, W86b', 12, BL, 600, 'middle')
lg(s, [(300, 62), (300, 80)]); s.t(306, 75, 'contacts 3, 4', 12, BL)
pw(s, [(C, 31), (B+178, 31)]); s.t(453, 25, 'W81', 12, INK, 600, 'middle')
pw(s, [(C+20, 62), (C+20, 72), (452, 72), (452, 120), (B+178, 120)])
lg(s, [(C+178, 113), (712, 113), (712, 31), (D-2, 31)]); s.t(716, 54, 'W87', 12, BL, 600)
lg(s, [(851, 62), (851, 80)]); s.t(857, 75, 'USB, isolator', 12, BL)
# row 3: 15 V track supplies
y1, y2 = 186, 252
dev(s, A, 160, 150, 56, '15 V supply 1', ['command station kit, 5 A'], 'bought')
dev(s, A, 226, 150, 56, '15 V supply 2', ['booster kit, 5 A'], 'bought')
dev(s, B, 160, 178, 122, 'K-T1, K-T2', ['force-guided relays', 'Omron G7SA-3A1B, 24 V', 'one pole in each 15 V', 'plus line, in series;', 'rest contacts: RESET T'], 'proposed')
dev(s, C, 160, 178, 56, 'EX-CSB1 command station', ['15 V in: barrel, J201'], 'bought')
dev(s, C, 226, 178, 56, 'EX-CSB1 booster', ['RailSync from command st.'], 'bought')
lg(s, [(C+178, 206), (C+188, 206), (C+188, 236), (C+180, 236)]); s.t(C+193, 225, 'RailSync', 12, BL)
pw(s, [(150, y1), (B, y1)]); pw(s, [(150, y2), (B, y2)])
s.t(191, y1-6, 'W82', 12, INK, 600, 'middle'); s.t(191, y2-6, 'W83', 12, INK, 600, 'middle')
coil(s, 191, y1, 'K-V1'); coil(s, 191, y2, 'K-V2')
pw(s, [(B+178, y1), (C, y1)]); pw(s, [(B+178, y2), (C, y2)])
s.t(462, y1+16, '15 V, 3.40 A', 12, INK, 400, 'middle'); s.t(462, y2+16, '15 V, 4.15 A', 12, INK, 400, 'middle')
lg(s, [(300, 144), (300, 158)]); s.t(306, 155, 'contacts 1, 2: coils', 12, BL)
tk(s, C+178, y1, 960); s.t(D+4, y1-9, 'station outputs, programming track', 12, INK)
tk(s, C+178, y2, 960); s.t(D+4, y2-9, 'loop and wellness outputs', 12, INK)
s.t(D+4, y1+18, 'full size: proposed split', 12, GR); s.t(D+4, y2+18, 'all track dead when K-T opens', 12, GR)
# row 4: machines
dev(s, A, 304, 168, 120, 'Six 24 V supplies', ['one per machine or hatch', 'Class 2, floating; fuse 4 A', 'machines; hatch fuse:', 'not known. Drawn for one', 'supply per machine; to be', 'revised for the 24 V main'], 'proposed')
dev(s, B, 304, 178, 90, 'K-S1a, K-S2a; K-S1b, K-S2b', ['G7SA-3A1B, two in series', 'a: fridge, loading lift,', 'hatch 1; b: unloader, wall', 'lift, hatch 2'], 'proposed')
dev(s, C, 304, 178, 62, 'Machine terminal blocks', ['fridge, lifts, unloader;', '100 uF 50 V + clamp < 38 V'], 'proposed')
dev(s, C, 372, 178, 62, 'Hatch 1, hatch 2', ['magnet through ES3 or ES4;', 'motorized: load not known'], 'proposed')
dev(s, D, 304, 218, 76, 'Station safety relays', ['ES1: SR loading lift, SR fridge', 'ES2a + ES2b: SR unloader, wall lift', 'ES3, ES4: SR1, SR2 (hatches)'], 'proposed')
dev(s, D, 388, 218, 46, 'K4a, K4b: G7SA-3A3B', ['rail contacts: hatch output; 3rd: SR-T'], 'proposed')
pw(s, [(168, 340), (B, 340)]); s.t(200, 334, 'W84', 12, INK, 600, 'middle')
pw(s, [(B+178, 335), (C, 335)]); s.t(453, 329, 'W17', 12, INK, 600, 'middle')
pw(s, [(B+178, 380), (452, 380), (452, 403), (C, 403)]); s.t(470, 396, 'W30', 12, INK, 600, 'middle')
lg(s, [(B+178, 48), (424, 48), (424, 292), (392, 292), (392, 302)]); s.t(430, 297, 'SR-M c1, c2: coils', 12, BL)
pw(s, [(D, 342), (C+178, 342)]); s.t(706, 336, 'c1, c2', 12, INK, 400, 'middle')
s.t(706, 356, 'J2, brake', 12, GR, 400, 'middle')
lg(s, [(851, 380), (851, 386)])
lg(s, [(948, 304), (948, 144)]); s.t(944, 296, 'c2, c3: Rev H, node, bus', 12, BL, 400, 'end')
h = s.html()

rows = [('W80', 'master buttons to SR-M and back', '24 V, 0.05 A', '4 x 0.33 mm2 (22 AWG)', '35 m (115 ft)'),
        ('W81', 'loop supply, 1 A fuse, SRs, coils', '24 V, 0.34 A', '0.82 mm2 (18 AWG)', '0.5 m (1 ft 8 in)'),
        ('W82, W83', '15 V, K-T, command st.; booster', '15 V, 3.40 A; 4.15 A', '1.3 mm2 (16 AWG)', '1 m (3 ft)'),
        ('W84; W17', 'supply to K-S2; K-S2 to machine', '24 V, 3.0 A', '1.3 mm2 (16 AWG)', '0.5 m; 4 to 8 m (13 to 26 ft)'),
        ('W30', 'hatch 24 V to ES3 or ES4 and back', '24 V; not known', 'two 2-core 0.82 mm2 (18 AWG)', '12 m, both ways'),
        ('W85', 'EST to SR-T', '24 V, 0.05 A', '4 x 0.33 mm2 (22 AWG)', '1 m (3 ft)'),
        ('W86a, b', 'RESET M to SR-M; RESET T to SR-T', '24 V, 0.05 A', 'each 2 x 0.33 mm2 (22 AWG)', '1 m (3 ft)'),
        ('W87', 'status optos to hut 0', '5 V, 0.5 mA', '3 x 0.20 mm2 (24 AWG)', '1 m (3 ft)'),
    ]
tbl = table(['Wire', 'From, to', 'Voltage, current', 'Conductor', 'Length'], rows, (62, 184, 104, 182, None))
leg = S(250, 150)
leg.t(0, 14, 'Legend', 12.5, INK, 600)
pw(leg, [(0, 32), (40, 32)]); leg.t(48, 36, 'power', 12)
lg(leg, [(0, 50), (40, 50)]); leg.t(48, 54, 'logic, coil drive', 12)
tk(leg, 0, 68, 40); leg.t(48, 72, 'track (DCC on both rails)', 12)
for i, k in enumerate(['built', 'bought', 'designed', 'proposed', 'unknown']):
    yy = 88 + (i % 3)*18; xx = 0 if i < 3 else 128
    leg.r(xx, yy-10, 18, 12, '#fff', SC[k], 1.6); leg.t(xx+24, yy, SW[k].split(',')[0].lower(), 12)
leg.t(0, 146, 'No stop path passes through the Pi.', 12, RD, 600)
body = h + f'<div class="row" style="margin-top:8px;gap:14px"><div style="flex:1">{tbl}</div><div style="width:222px">{leg.html()}</div></div>'
foot = ('Stop design of 25 December (proposed, paper only): relays Omron G7SA, other parts not chosen; no safety rating. '
        'Currents, lengths: estimates; 3.40 A and 4.15 A: test-oval sums needing the reduced trip settings (not flashed). '
        'Hatches motorized (host): load and fuse not known (hatch designer, coordinator); W30 sized for the hand-pulled hatch. '
        '24 V main with buck converters (host): ratings, models, place of K-S not known; machines too: host intent, not designed; stop, fusing, 0 V separation being explored (coordinator). Sources: stop, lift-hatch designs; fact sheet H.')
finish(__file__, land('Stop Chain: Hardware, Power and Logic', body, foot=foot))
