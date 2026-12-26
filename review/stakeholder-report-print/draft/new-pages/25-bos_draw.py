"""Draws 25-bos.html, three pages on the order station.   Run: python -I 25-bos_draw.py
Picture: 25-bos_render.py (real part models of the order station; the words above the name plate are left out until the host confirms their spelling)."""
import math, os, runpy
K = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_kit.py')); Page, write = K['Page'], K['write']
INK, GR, LG, BL, RD = (K[k] for k in ('INK', 'GR', 'LG', 'BL', 'RD')); AM, GRN = '#f5a300', '#12a04a'

# ---- page 1: what it is
p = Page('BEER ORDER STATION: TAP A CARD, GET A BEER', ['A card reader on the wall. One tap is planned to order one can.'],
         ['One station (BOS-01) is planned, in the wellness room. Card reader and lights work on the bench; the case is not completed.', 'Drawn from the print files, electronics simplified.'])
X, Y, W, H = 20, 108, 900, 900*1120/2076; P = lambda u, v: (X + u*W, Y + v*H)
p.add(f'<image href="fig/bos-exploded.png" x="{X}" y="{Y}" width="{W}" height="{H:.1f}"/>')
def lab(x, y, u, v, h, sub, up=0):
    tx, ty = P(u, v); p.lead(x, y + (30 + 21*(len(sub) - 1) if up else -22), tx, ty); p.lab(x, y, h, sub, a='middle', z=20)
p.t(105, 396, 'Card', 20, INK, 600, 'middle')
lab(300, 188, .31, .34, 'Front plate', ['90 × 140 mm (3 1/2 × 5 1/2 in)'], 1)
lab(400, 614, .455, .775, 'Window', ['tap the card here'])
lab(520, 258, .49, .42, '24 lights', ['show the answer'], 1)
lab(592, 553, .585, .61, 'Card reader', ['reads the card number'])
lab(560, 128, .69, .165, 'Controller', ['small circuit board'], 1)
lab(792, 553, .80, .69, 'Back box', ['40 mm (1 1/2 in) deep'])
P1 = p

# ---- page 2: the lights
p = Page('WHAT DO THE LIGHTS SAY?', ['Green: the beer is on its way. Amber: it is in the queue. Red: refused, or no answer.'],
         ['Planned sequence. The lights work on the bench; the link to the main computer is not tested.'])
def ring(cx, cy, r, c, on):
    for k in range(24):
        a = math.radians(k*15 - 90); v = on(k); p.add(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="{r*.105:.1f}" fill="{c if v else "#e6e7ea"}"' + (f' opacity="{v:.2f}"' if v and v < 1 else '') + '/>')
spin = lambda k: max(0, 1 - (23 - k)/9) if k > 13 else 0
p.num(15, 136, 1); p.t(42, 143, 'Tap the card', 20, INK, 600); p.num(302, 136, 2); p.t(329, 143, 'Read the answer', 20, INK, 600)
p.p('M262 120V470', LG, 1.5)
for cx, c, on, h, sub in ((110, BL, spin, 'Blue, circling', ['the main computer', 'is asked']), (385, GRN, lambda k: 1, 'Green', ['the beer is', 'on its way']), (635, AM, spin, 'Amber, circling', ['the order waits', 'in the queue']), (885, RD, lambda k: 1, 'Red, two flashes', ['refused, or no', 'answer in 4 s'])):
    ring(cx, 268, 76, c, on); p.lab(cx, 400, h, sub, a='middle', z=21)
for y, h, l in ((548, 'Then', 'the wall lift at B brings the can down and the recipient takes it'), (590, 'Slow red pulse', 'the link to the main computer is lost; taps are ignored'), (632, 'Steady dim red', 'the card reader has a fault')):
    p.c(5, y - 6, 4, BL, BL, 0); p.t(20, y, f'**{h}:** {l}', 18)
P2 = p

# ---- page 3
p = Page('WHAT STOPS AN ORDER, AND WHAT IS STILL OPEN?', ['A tap only asks for a beer. It never starts a train by itself: an operator starts every run.'],
         ['Reader and lights were tested on a hand-assembled board. The behaviour on the left is programmed, not proven.'])
y = p.points(0, 118, 'What Stops an Order', [('Card refused, or no answer in 4 s', 'two red flashes'), ('Link to the main computer lost', 'taps are ignored'), ('No run started by an operator', 'no train moves')], dy=68)
p.points(0, y + 20, 'Privacy', [('Reads only the number of the card', 'the station keeps no name'), ('The number can be copied', 'it must not serve as a door key')], dy=68)
p.points(520, 118, 'Still Open', [('Program in the main computer', 'the part that receives a tap is not written'), ('Who may order', 'list of cards; one tap, one can to be confirmed'), ('Position', 'beside the wall lift or apart from it'), ('Data link: not tested', 'own cable, 5 m (16 ft) at most, or the shared lift cable'), ('Emergency stop beside the station', 'required, separate from this case')], RD, dy=72)
write('25-bos.html', [P1, P2, p])
