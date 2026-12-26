"""Draws waiting-with-can.svg and .png, one simple picture.  Run: python -I waiting_draw.py
Can, car, track, shaft and heights to scale (sizes as in 23-elev-load_draw.py); switches schematic. Times: waiting_model.py and the allowances of the report."""
import io, os, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__))
INK, GR, BLUE, RED, ORG, LG, MG, GN = '#2f3034', '#6c6d6f', '#0000dd', '#c8102e', '#f0871a', '#f6f6f9', '#d9dade', '#1a7f37'
F = "D-DIN,Bahnschrift,'Segoe UI',sans-serif"
o = []
def T(x, y, s, fs=15, b=0, c=INK, a='start'): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}" stroke="#fff" stroke-width="3.5" stroke-linejoin="round" paint-order="stroke">{s}</text>')
def R(x, y, w, h, f='#fff', s=GR, sw=1.5, rx=0, e=''): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}" {e}/>')
def L(d, c=GR, w=1.5, e='', f='none'): o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {e}/>')
def C(x, y, r, f, s, w=2, e=''): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{s}" stroke-width="{w}" {e}/>')
K = 1.42; X = lambda mm: K*(mm - 95) + 14; Y = lambda mm: 236 - K*mm           # x: mm from the wall, y: mm above the rail
T(0, 25, 'A CAN WAITS BELOW THE TRACK', 26, 0, GR)
T(0, 50, 'Loading lift at A, the same at Creston. Decided: the can may wait, and the train may leave early. On paper, not built or tested.', 16)
T(0, 80, 'Cut Through the Lift, Seen Along the Track', 17, 1)
S0, S1 = X(248), X(358)
R(S0, Y(100), S1 - S0, Y(-205) - Y(100), LG, 'none', 0)
L(f'M{S1:.1f} {Y(100):.1f}V{Y(-205):.1f}M{S0:.1f} {Y(4):.1f}V{Y(-205):.1f}M{S0:.1f} {Y(100):.1f}V{Y(92):.1f}', GR, 3.5)
L(f'M{S0-10:.1f} {Y(-205):.1f}l22 -5l16 10l24 -10l18 10l24 -10l18 10l24 -5', GR, 1.3)
# shelf, two tracks, two trains
R(X(98), Y(-4), X(236) - X(98), 9*K, MG, GR, 1.2)
for cx, loaded in ((193, 1), (132, 0)):
    x = X(cx)
    for s in (-1, 1): R(x + s*8.8*K - 2, Y(0), 4, 5.5, RED if loaded else INK, 'none', 0); C(x + s*8.8*K, Y(5), 5.5, GR, GR, 0)
    if loaded:
        R(x - 18*K, Y(13), 36*K, 6*K, GR, GR, .5); C(x, Y(47), 33*K, '#fff', GR, 1.6, 'stroke-dasharray="6 5"'); T(x, Y(47) + 5, 'place of', 14, 0, GR, 'middle'); T(x, Y(47) + 21, 'the can', 14, 0, GR, 'middle')
    else: R(x - 18*K, Y(58), 36*K, 50*K, MG, GR, 1.4, 5); T(x, Y(33), 'other', 14, 0, INK, 'middle'); T(x, Y(33) + 16, 'train', 14, 0, INK, 'middle')
T(X(98), Y(-28), 'Trains pass on both tracks', 15, 1)
T(X(98), Y(-28) + 18, 'and stay clear of the can', 15)
# lines: rail, zone switch, waiting
xl = X(98)
L(f'M{S0+3:.1f} {Y(0):.1f}H{S1+10:.1f}', RED, 1.6, 'stroke-dasharray="7 5"')
L(f'M{S0+3:.1f} {Y(-100):.1f}H{S1+12:.1f}', RED, 2.6)
# waiting cart and can
cx = X(303); R(S0 + 7, Y(-150), S1 - S0 - 14, 7, INK, INK, 0); C(cx, Y(-150 + 33), 33*K, '#f6b73c', '#9a6206', 2); T(cx, Y(-117) + 5, 'can waits', 15, 1, INK, 'middle')
R(S0 + 7, Y(-150) - 14, 4, 14, INK, INK, 0); R(S1 - 11, Y(-150) - 14, 4, 14, INK, INK, 0)
# free height
ax = S0 + 22; L(f'M{ax:.1f} {Y(-2):.1f}V{Y(-82):.1f}', BLUE, 2.4, 'marker-start="url(#a)" marker-end="url(#a)"')
T(ax + 9, Y(-36), '84 mm (3.3 in)', 15, 1, BLUE); T(ax + 9, Y(-36) + 17, 'free above the can', 14)
# switches
def sw(y, c, f, n): R(S1 - 8, y - 8, 16, 16, f, c, 2.4, 2)
lx = S1 + 16
sw(Y(-100), RED, '#fde8ea', 1); sw(Y(-150), BLUE, '#e6e6ff', 2)
T(lx, Y(0) + 5, 'top of the rail', 15, 1, RED); T(lx, Y(0) + 23, 'heights: rail to cart floor', 14, 0, GR)
T(lx, Y(-100) - 14, 'Stop line, 2 switches, 100 mm (4 in)', 15, 1, RED)
T(lx, Y(-100) + 4, 'Motor off and brake on by wire,', 14); T(lx, Y(-100) + 21, 'unless the track is dead and', 14); T(lx, Y(-100) + 38, 'the car is at its mark', 14)
T(lx, Y(-150) + 6, 'New waiting switch, 150 mm (6 in)', 15, 1, BLUE); T(lx, Y(-150) + 23, 'Only here, or at the bottom,', 14); T(lx, Y(-150) + 40, 'may the track be switched on', 14)
T(X(98), Y(-150) - 12, 'Brake holds, motor is off', 15, 1); T(X(98), Y(-150) + 6, 'No power needed, no heat', 15); T(X(98), Y(-150) + 24, 'Tested with every can for 2 s', 15)
L(f'M{X(98)+172:.1f} {Y(-150)-17:.1f}H{S0-4:.1f}', GR, 1.2)
# right column: times
c0 = 645; k = 6.0
T(c0, 80, 'How Long the Train Stands, in Seconds (Est.)', 17, 1)
def bar(y, h1, h2, parts, tot, tc):
    T(c0, y, h1, 16, 1); T(c0, y + 18, h2, 14, 0, GR); x = c0
    for v, f in zip(parts, ('#fff', '#8f95a8', BLUE, ORG)):
        R(x, y + 27, v*k - 1.5, 26, f, INK if f == '#fff' else f, 1.2); 
        o.append(f'<text x="{x+v*k/2-.7:.1f}" y="{y+45.5}" font-size="15" font-weight="600" fill="{INK if f in ("#fff", ORG) else "#fff"}" text-anchor="middle">{v}</text>'); x += v*k
    T(x + 7, y + 47, tot, 20, 1, tc)
bar(110, 'Before', 'The cart starts at the bottom', (2, 17, 9, 19), '47 s', INK)
bar(188, 'Can waits, cart returns to the bottom', 'Until the new light beam is fitted and tested', (2, 4, 9, 19), '34 s', INK)
bar(266, 'Decided: the train leaves early', 'The empty cart stops at the waiting switch', (2, 4, 9, 5), '20 s, plan 23 s', BLUE)
yy = 345; x = c0
for f, t, w in (('#fff', 'check', 58), ('#8f95a8', 'cart up', 68), (BLUE, 'can onto car', 100), (ORG, 'cart down, tests', 80)):
    R(x, yy - 11, 12, 12, f, INK if f == '#fff' else f, 1); T(x + 17, yy, t, 14); x += w
# bottom boxes
T(c0, 385, 'Counted From the Order', 17, 1)
T(c0, 407, 'The times above start when the car is at its mark.', 15)
T(c0, 427, 'If the train already stands at A when the beer is', 15); T(c0, 446, 'ordered, the fridge and the whole way up count too:', 15)
T(c0, 469, 'approx. 44 s with the early departure', 15, 1); T(c0, 488, '(estimated, not in the simulations)', 14, 0, GR)
def box(x, w, t, c, items):
    R(x, 566, w, 124, LG, c, 1.8, 5); T(x + 13, 590, t, 17, 1); y = 615
    for a, b in items:
        o.append(f'<circle cx="{x+16}" cy="{y-5}" r="3" fill="{BLUE}"/><text x="{x+26}" y="{y}" font-size="15" fill="{INK}"><tspan font-weight="600">{a}</tspan> {b}</text>'); y += 22
box(1, 322, 'If Something Is Not Right', GR, [('Power fails:', 'brake holds the can'), ('Emergency stop:', 'the same, until a reset'), ('Wrong train:', 'the cart stays down'), ('Train is late:', 'the can waits, 10 min at most')])
box(333, 330, 'After 10 Minutes', GR, [('Can is at about', '7 °C (45 °F), estimated'), ('Cart goes down,', 'a person takes the can out'), ('Until then', 'the next order may have it'), ('It cannot go back', 'into the fridge by itself')])
box(673, 326, 'Before It May Run', BLUE, [('Emergency stop', 'built and tested'), ('Brake', 'chosen, 1 hour with a full can'), ('Guard', 'opens only with the cart down'), ('Upper opening', 'beam against a stuck can, hood')])
defs = f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker></defs>'
svg = f'<svg viewBox="0 0 1000 696" width="1000" height="696" xmlns="http://www.w3.org/2000/svg" font-family="{F}" fill="{INK}"><title>A CAN WAITS BELOW THE TRACK</title>{defs}<rect width="1000" height="696" fill="#fff"/>\n' + '\n'.join(o) + '\n</svg>\n'
io.open(os.path.join(D, 'waiting-with-can.svg'), 'w', encoding='utf-8', newline='\n').write(svg)
css = io.open(os.path.join(D, '..', 'report', 'draft', 'ff.css'), encoding='utf-8').read()
tmp = tempfile.mkdtemp(); h = os.path.join(tmp, 'p.html'); png = os.path.join(D, 'waiting-with-can.png')
io.open(h, 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}body{{margin:0}}</style>{svg}')
subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=2', '--window-size=1000,696', '--virtual-time-budget=9000', '--user-data-dir=' + os.path.join(tmp, 'u'), '--screenshot=' + png, 'file:///' + h.replace('\\', '/')], timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(os.path.getsize(png))
