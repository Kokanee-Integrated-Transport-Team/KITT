import io, json, os
from kit import *
from train import *
from circ import C
NUM = json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numbers.json')))
def s4a():
    s = C(960, 352); k = .385; X = lambda m: 480 + m*k; y = 62
    s.l(X(-1240), y, X(-1100), y, GN, 5); s.l(X(-1100), y, X(1100), y, RD, 5); s.l(X(1100), y, X(1240), y, GN, 5)
    for q in (-1, 1):
        s.l(X(q*1100), y - 12, X(q*1100), y + 12, INK, 1.8); s.l(X(q*480), y - 26, X(q*480), y + 12, RD, 4); s.l(X(q*900), y - 28, X(q*900), y + 28, BL, 2); s.r(X(q*900) - 5, y - 36, 10, 9, BL); s.r(X(q*900) - 5, y + 28, 10, 9, '#dfe1fb', BL, 1.2)
        s.t(X(q*480), y - 32, 'arm', 12.5, RD, 600, 'middle'); s.t(X(q*900), y - 42, 'guard beam, 24 V', 12.5, BL, 600, 'middle')
    s.r(X(-122), y - 30, 244*k, 60, 'url(#ha)', INK, 1.2); s.t(X(0), y - 36, 'unloader', 12.5, INK, 600, 'middle')
    s.r(X(-112), y - 9, 225*k, 18, STEEL, INK, 1); s.c(X(0), y, 9, AM, AMD); s.r(X(114), y - 9, 241*k, 18, '#8e9199', INK, 1)
    s.r(X(-829 - 420), y - 10, 418*k, 20, '#8e9199', INK, 1); s.t(X(-1030), y + 4.5, 'freight train', 12.5, '#fff', 600, 'middle', 0); s.t(X(1100), y - 18, 'rail cut', 12.5, INK, 400, 'middle'); s.t(X(-1100), y - 18, 'rail cut', 12.5, INK, 400, 'middle')
    for a, b, t in ((-1100, -900, '200'), (-900, -480, '420 mm (17 in)'), (-480, 0, '480 mm (19 in)'), (0, 480, '480'), (480, 900, '420'), (900, 1100, '200')): s.dim(X(a), y + 52, X(b), y + 52, t, None, y + 66)
    s.t(X(-1240), y + 26, 'track on', 12.5, GN, 600) ; s.t(X(1240), y + 26, 'track on', 12.5, GN, 600, 'end'); s.t(X(690), y + 24, 'track off', 12.5, RD, 600, 'middle')
    s.l(0, 142, 960, 142, LG, 1); s.t(0, 160, 'The wiring, drawn while the unloader works and the freight train has cut the left beam', 13.5, INK, 600)
    # two guard relays
    y1 = 200; s.head(y1, 'Guard relays', '24 V, 15 mA each'); s.wire(140, y1, 176, y1, 1); s.r(176, y1 - 11, 132, 22, '#fff', BL, 1.4, 2); s.t(242, y1 + 4.5, 'left beam: dark', 12.5, BL, 600, 'middle', 0); s.wire(308, y1, 356, y1, 0); s.coil(380, y1, 0, 'K-GB1'); s.t(412, y1 + 4, 'let go', 12.5, RD, 600)
    s.wire(520, y1, 556, y1, 1); s.r(556, y1 - 11, 132, 22, '#fff', BL, 1.4, 2); s.t(622, y1 + 4.5, 'right beam: light', 12.5, BL, 600, 'middle', 0); s.wire(688, y1, 736, y1, 1); s.coil(760, y1, 1, 'K-GB2'); s.t(792, y1 + 4, 'pulled in', 12.5, GN, 600)
    for y0, n, gr in ((256, 'Channel 1', 'K-GR1'), (312, 'Channel 2', 'K-GR2')):
        s.head(y0, n, '24 V, 0.05 A'); s.run(y0, 140, [(200, 1, 'stops, hatches', 'other contacts')], 290)
        s.wire(290, y0, 290, y0 + 24, 1); s.run(y0, 290, [(350, 0, 'K-GB1', ''), (440, 1, 'K-GB2', '')], 560)
        s.run(y0 + 24, 290, [(395, 0, '', '')], 560); s.r(383.5, y0 + 10, 21, 3, '#fff'); s.t(414, y0 + 20, gr + ': B released', 12.5, INK, 600); s.wire(560, y0, 560, y0 + 24, 0)
        s.run(y0, 560, [(630, 1, 'track stop', '')], 716, 0)
    s.r(716, 240, 66, 92, BG, INK, 1.6, 4); s.tt(749, 278, ['SR-T', 'safety', 'relay'], 12.5, a='middle', dy=15)
    s.wire(782, 262, 822, 262, 0); s.coil(846, 262, 0, 'K-T1'); s.wire(782, 310, 822, 310, 0); s.coil(846, 310, 0, 'K-T2'); s.tt(882, 272, ['open the', '15 V of', 'all track'], 12.5, RD, dy=15, head=0)
    t = table(['', 'What acts on what', 'After', 'Train has moved'], [
        ('1', 'The train has passed a red signal or its record was wrong. Its front cuts the light, 200 mm inside the cut', '0', '0'),
        ('2', 'The light barrier switches off; the spring of K-GB1 opens one contact in each channel. K-GR1 and K-GR2 would bridge the gap, but they pull in only when both arms are up, the plates are open and release is given', '20 ms', '2 mm'),
        ('3', 'Safety relay SR-T sees both channels open and lets K-T1 and K-T2 go: both 15 V track supplies are cut', '50 ms', '5 mm'),
        ('4', 'Command station and booster empty their capacitors, allowed 0.1 s. Every train on the layout stops', '150 ms', '15 mm'),
        ('5', 'The locomotives run on by about 50 mm. The front rests 350 mm (14 in) before the arm', 'about 1 s', '70 mm')], (18, None, 64, 104), num=(2,))
    b = f'''<div class="row" style="gap:26px;margin-top:7px"><div style="flex:1">{ul(['<b>Why not track off alone:</b> it stops a locomotive. Cars pushed ahead roll in: the front of 20 cars would come 5 m further.', '<b>In normal service nothing trips:</b> a train that may pass has B released, and a beer train at its mark ends 0.55 m inside one beam and 0.79 m inside the other.'])}</div>
<div style="flex:1">{ul(['<b>Broken wire, dead lamp, dirt:</b> reads dark. With B released nothing happens; else all track goes off.', '<b>After a trip</b> an operator looks and presses RESET T. The price: one wrong train stops the whole layout.'])}</div></div>'''
    return page('How Do the Guard Beams at B Stop Any Train?', 'A light beam crosses the track 900 mm (35 in) before the unloader on each side. A train in it, while B is not released, switches off all track by relays alone.', s.html() + '<div style="height:3px"></div>' + t + b,
        DET + '<span class="gn">Green: has voltage.</span> Grey: dead. B lies on the main track, so every long train passes it; at A they use the second track. K-GB: relay that follows the beam. K-GR: relay for “B released”. Times: allowances. Recommended, see Decisions Required.')
def s4b():
    B = NUM['B']; s = S(960, 186); P = lambda d: 252 + (900 - d)*.58
    s.t(0, 13, 'Where the front comes to rest at B with guard beams, 40,000 runs per bar', 13.5, INK, 600)
    for d, n, c in ((900, 'guard beam', BL), (480, 'arm', RD), (122, 'unloader', INK)): s.l(P(d), 38, P(d), 166, c, 1.6); s.t(P(d) + 5, 34, n, 12.5, c, 600)
    s.r(P(122), 40, 24, 126, 'url(#ha)')
    for d in (800, 600, 400, 200): s.l(P(d), 42, P(d), 166, LG, .9); s.t(P(d), 180, str(d), 12.5, INK, 400, 'middle')
    s.t(242, 180, 'mm before the unloader centre', 12.5, GR, 400, 'end')
    s.tt(812, 14, ['worst run', 'to the arm'], 12.5, GR, 'end', dy=14, head=0); s.tt(954, 14, ['without guard beams,', 'worst run'], 12.5, GR, 'end', dy=14, head=0)
    for i, (key, n, al) in enumerate((('loco', 'beer train, locomotive in front', '100 mm before the arm'), ('car', 'beer train, car in front', '145 mm past the arm'), ('freight', 'freight, both locomotives in front', '90 mm past the arm'), ('ends', 'freight, a locomotive at each end', 'may not stop'), ('six', 'freight, 6 cars in front', 'through the unloader'), ('twenty', 'freight, 20 cars in front', 'through the unloader'))):
        y = 52 + i*20.5; w, p1, mid, p99, best = B[key][1]; s.t(242, y + 4, n, 12.5, INK, 400, 'end'); s.l(P(480 + best), y, P(480 + w), y, GN, 2); s.r(P(480 + p99), y - 5, P(480 + p1) - P(480 + p99), 10, '#cfe6d6', GN, 1.2); s.l(P(480 + mid), y - 7, P(480 + mid), y + 7, INK, 2)
        s.t(812, y + 4, f'{ {"loco": 105, "car": 90, "freight": 90, "ends": 90, "six": 80, "twenty": 55}[key]} mm', 12.5, INK, 600, 'end'); s.t(954, y + 4, al, 12.5, INK if i == 0 else RD, 400, 'end')
    q = S(470, 98); T = lambda ms: 62 + ms*1.5; q.t(0, 13, 'From dark beam to dead track, ms', 13.5, INK, 600)
    x = 0
    for w, n, c, f in ((10, '10', BL, '#fff'), (10, '10', INK, '#fff'), (20, '20', BL, '#fff'), (10, '10', INK, '#fff'), (100, 'capacitors, up to 100', LG, INK)): q.r(T(x), 26, w*1.5, 20, c, '#fff', .8); q.t(T(x + w/2), 41, n, 12, f, 600 if w < 50 else 400, 'middle', 0); x += w
    q.l(T(250), 20, T(250), 54, RD, 3); q.t(T(200), 41, '150', 13, INK, 600, 'middle'); q.t(T(250) + 4, 13, '250 allowed', 12.5, RD, 600, 'end')
    q.t(0, 41, 'all track', 12.5); q.tt(0, 64, ['10 light barrier (required), 10 relay K-GB (data sheet), 20 safety relay SR-T', '(allowed), 10 relays K-T (data sheet), 100 capacitors (allowed). At 103 mm/s', 'the train moves 15 mm in this time. The simulation uses 150 to 250 ms.'], 12.5, head=0, dy=15)
    st = table(['Guard beams', 'B released', 'Channels', 'All track', 'When'], [('both light', 'no', 'closed by K-GB', '<span class="gn">on</span>', 'beer train being unloaded'), ('one dark', 'yes', 'closed by K-GR', '<span class="gn">on</span>', 'a train passes B'), ('one dark', 'no', 'open', '<span class="rd">off</span>', 'a train where none may be'), ('both light', 'yes', 'closed twice', '<span class="gn">on</span>', 'B empty, waiting for a train')], (84, 66, 100, 56, None))
    fl = table(['Fault', 'Effect', 'Found by'], [
        ('Beam stuck “light”, K-GB or K-GR welded', 'the other channel still cuts', 'each train must change the guard input before the arm beam, each release the relay inputs; else B stays closed'),
        ('Dirt or a cut wire while B is not released', 'all track off, a false stop', 'the guard input; clean, then RESET T'),
        ('Arm or plate switch stuck closed on both release lines', '<span class="rd">defeats track off and guard beam together</span>', 'each switch is watched at every visit'),
        ('B restarts, or an arm is knocked, under a passing train', 'all track off; no RESET T while the beam is dark', 'a hold button with two contacts is needed at B; <span class="rd">not drawn yet</span>'),
        ('Lit passenger car joins live and dead rail', 'track off alone fails, the guard beam still cuts', 'condition: each lit car collects from one truck only; bench test')], (306, 262, None))
    pt = table(['Part or cable', 'Type and rating'], [
        ('2 light barriers', '24 V, 50 mA or more, on while light, 10 ms or less, 10 mm above rail; <span class="rd">not chosen</span>'), ('K-GB1, K-GB2', 'Omron G7SA-3A1B, 24 V coil, 15 mA, socket P7SA-10'), ('K-GR1, K-GR2', 'G7SA-3A1B, 12 V, 30 mA, on the release lines (174 mA, fuse 0.25 A)'),
        ('Channels to SR-T', '2 leads of 2 x 0.33 mm² (22 AWG), 24 V, 0.05 A, 4 to 8 m (13 to 26 ft)'), ('Supply; each beam', '2 x 0.33 mm², 0.15 A; 4 x 0.20 mm² (24 AWG), 60 mA, 1 m')], (112, None))
    b = f'''{s.html()}<div class="row" style="gap:22px;margin-top:5px">{q.html()}<div style="flex:1">{st}</div></div><div style="margin-top:6px">{fl}</div>
<div class="row" style="gap:22px;margin-top:8px"><div style="width:540px">{pt}</div><div style="flex:1"><h2>What the bench has to prove</h2>{ul(['Every train from each side, whatever leads, 20 times each: track dead within 0.25 s, front 30 mm (1.2 in) or more before the arm.', 'Each wire cut, one beam held light, one relay bridged: dark or fault at the next train.', '<b>Speed:</b> at 154 mm/s 6 to 9 % of the runs bend the arm; the worst ends 20 mm before the unloader.'])}</div></div>'''
    return page('How Do the Guard Beams at B Stop Any Train? In Detail', 'From dark beam to dead track 150 ms are calculated and 250 ms allowed. In the worst of 40,000 runs 55 mm (2 in) are left before the arm.', b,
        'Speed 103 mm/s ±30 %, braking 30 to 300 mm/s², both sides alike. Line: all runs, box: 98 %, black mark: middle. 20 cars close 21 couplers, 1 to 3 mm each: 40 mm further. “May not stop”: the rear locomotive pushes the dead front one on in 17 % of the draws.')
