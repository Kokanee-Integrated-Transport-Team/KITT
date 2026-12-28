import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

LAMP = {'g': '#19b24a', 'y': '#f0b400', 'r': '#e0202e'}
PL = '#e8742a'
import base64, io as _io
from PIL import Image
# 3D cut-away pictures: crops of wiring.png, the signal wiring sheet of 25 December (WebGL drawing of the mast CAD draft).
SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'drafts', 'host-questions-2026-12-25', 'signal-parts', 'wiring.png'))
def crop(box, w):
    im = Image.open(SRC).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
um, hm = crop((66, 246, 858, 1600), 290)
uf, hf = crop((886, 172, 2140, 870), 490)
m = S(300, hm + 22)
m.r(0, 22, 296, hm, '#f3f3f5', 'none', 0, 6); m.add(f'<image x="0" y="22" width="296" height="{hm}" href="{um}"/>')
m.t(0, 14, 'Entry mast from behind, cut open', 12.5, INK, 600)
s = S(640, hf)
s.add(f'<image x="0" y="0" width="500" height="{hf}" href="{uf}"/>')
s.tt(512, 20, ['30 AWG:', '0.05 mm²,', 'in the mast', '', '28 AWG:', '0.08 mm²,', 'flat cable,', '1.27 mm', 'pitch'], 12, GR, dy=14, head=0)
s.tt(512, 170, ['Foot 22 x 16', 'x 15 mm;', 'board 12.4 x', '18.4 mm, six', '470 ohm', 'at 2.54 mm'], 12, GR, dy=14, head=0)
c = S(640, 170)
# ---------------- conductor order
C0 = 22
c.t(0, C0-8, 'Flat cable to the hut, conductor 1 to 10', 13.5, INK, 600)
N = [('+5 V', '', PL), ('green', 'main', LAMP['g']), ('+5 V', '', PL), ('green', 'siding', LAMP['g']), ('+5 V', '', PL), ('yellow', 'siding', LAMP['y']),
     ('yellow', 'main', LAMP['y']), ('+5 V', '', PL), ('red', 'main', LAMP['r']), ('red', 'siding', LAMP['r'])]
for i, (a, b, col) in enumerate(N):
    x = i*62; c.r(x, C0, 58, 16, col, 'none', 0, 4); c.t(x+29, C0+30, a, 12, INK, 600 if a == 'green' else 400, 'middle'); c.t(x+29, C0+44, b, 12, GR, 400, 'middle')
c.t(0, C0+62, 'Entry mast: upper set "main", lower set "siding". Main and siding masts, 5 conductors: +5 V, green, +5 V, yellow, red.', 12, GR)
c.t(0, C0+77, 'Each green lies between two +5 V conductors, so a crushed neighbour gives +5 V, not 0 V. Subject to testing.', 12, INK)

# ---------------- one lamp circuit
R0 = 144
c.t(0, R0-22, 'One lamp, hut to hut', 13.5, INK, 600)
steps = [('lamp +5 V', 'after K-KA'), ('+5 V wire', 'cable, mast'), ('LED', '5 mm'), ('470 ohm', 'foot board'), ('lamp wire', 'mast, cable'), ('TBD output', 'on: 0 V'), ('hut 0 V', 'pin 9 GND')]
for i, (a, b) in enumerate(steps):
    x = i*91; c.r(x, R0-12, 84, 34, '#fff', BL if i in (5,) else GR, 1.2); c.t(x+42, R0+2, a, 12, INK, 600, 'middle', 0); c.t(x+42, R0+16, b, 12, GR, 400, 'middle', 0)
    if i: c.ar(x-6, R0+5, x-1, R0+5, INK, 1.4)

rows = [('Lamp conductor open', 'that light dark: shows less than ordered', 'no lamp current measured'),
        ('One +5 V conductor open', 'the other +5 V conductors still feed the mast', 'not sensed'),
        ('Green bridged to the +5 V beside it', 'green stays dark: it has no path to 0 V', 'not needed'),
        ('+5 V bridged to 0 V', 'lamp fuse trips: all signals, block lights P, 2 to 4 dark', 'dark signal is 439'),
        ('<span class="rd">Lamp conductor touches 0 V</span>', '<span class="rd">that lamp lights, a green included</span>', '<span class="rd">not covered: nothing notices</span>'),
        ('LED burnt out', 'that light dark; CROR 27(b) applies only if a green or yellow still shows; wholly dark is 439', 'not covered: no current measured')]
tb = table(['Cable fault', 'Lamp shows', 'Detected'], rows, (182, 268, None)).replace('<table>', '<table style="font-size:11.6px;line-height:1.15">', 1)
body = f'<div class="row" style="gap:20px"><div>{m.html()}</div><div style="width:640px">{s.html()}{c.html()}{tb}</div></div>'
foot = ('Currents at 470 ohm, calculated with typical forward voltages: red 6.3 mA, yellow 5.5 mA, green 3.8 mA (green voltage not verified); values set on the bench per colour; LED model not selected. '
        'No plug at the foot: wires go to the hut. ' + st('designed') + ' draft CAD, not printed; wiring ' + st('proposed') + '. '
        'Sources: mast CAD draft of 25 December; signal wiring sheet of 25 December; pin-by-pin hut check; check of the signal paper; host decisions of 25 December.')
finish(__file__, land('Signal Wiring: Mast to Hut', body, foot=foot))
