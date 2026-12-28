import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# 3D view drawn by l3d.py in this folder (python -I l3d.py writes l3d.png). Host proposal of 27 December: an L-shaped
# second test layout in addition to the oval, on bench work, outside the boardroom. Sizes are not set by any source.
D = os.path.dirname(os.path.abspath(__file__)); PNG = os.path.join(D, 'l3d.png')
if not os.path.exists(PNG): import runpy; runpy.run_path(os.path.join(D, 'l3d.py'))['build'](PNG)
im = Image.open(PNG).convert('RGB'); im = im.crop((420, 0, im.width - 170, im.height - 60)); W = 440; H = round(W * im.height / im.width)
b = _io.BytesIO(); im.resize((W * 2, H * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
s = S(W, H); s.r(0, 0, W, H, '#f3f3f5', 'none', 0, 6)
s.add(f'<image x="0" y="0" width="{W}" height="{H}" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>')

N = lambda n: f'<b class="bl">{n}</b>'
key = [(N(1), '<b>Bench work</b>, L-shaped, open frame on legs; does not fit in the boardroom; room not chosen'),
       (N(2), '<b>Loop</b> with 610 mm (24 in) curves, the radius used wherever space allows'),
       (N(3), '<b>Turning track</b>: a reversing section, both rails cut at both ends, fed by its own output that changes polarity'),
       (N(4), '<b>Passing siding</b>, 61 mm track spacing'),
       (N(5), '<b>Loading siding</b> with a stand-in for the loading lift at A'),
       (N(6), '<b>Wall hatch mock-up</b> across the track, panel shown open'),
       (N(7), '<b>Unloader and wall lift</b> stand-ins beyond the wall, as at B'),
       (N(8), '<b>Programming track</b>, on its own')]
keyt = table(None, key, (18, None))
notes = ul(['<b>All</b> ' + st('proposed') + ': nothing drawn here is sized. Bench, track and siding lengths are to be set from the measured trains.',
            '<b>In addition to the oval,</b> which stays as it is (stage 1). Earlier plan for stage 2: a second 1.22 x 2.44 m (4 x 8 ft) sheet end to end with a wye.',
            '<b>Parts list</b> follows when the plan is set.'])
top = f'<div class="row" style="gap:16px"><div style="width:{W}px">{s.html()}</div><div style="flex:1">{keyt}{notes}</div></div>'

rows = [('Turning', 'none: no reversing section', 'turning track, own output', 'turning at the wye and the triangle; polarity must change within 5 ms: bench test outstanding'),
        ('Two trains', 'one loco under command', 'passing siding', 'beer priority over other trains needs two trains moving'),
        ('Loading, unloading', 'spot on B4, no machine', 'stand-ins at A and at B', 'stopping at the mark, barrier arms, lift interlocks'),
        ('Wall hatch', 'none', 'mock-up across the track', 'track dead 1.5 s before the panel moves; rail passage open'),
        ('Curves', '560 mm (22 in), minimum', '610 mm (24 in), normal', 'full-length cars: curve clearance testing pending'),
        ('Track power', 'stop on the 120 V side', 'stop relays on the 15 V outputs; 24 V main supply, buck converters', 'stop design and 24 V supply proven before the shelves')]
tbl = table(['Test', 'Oval (designed)', 'L layout (proposed)', 'Why it matters'], rows, (112, 170, 250, None))
c = S(960, 64); c.t(2, 15, 'Proposed test order on the L', 12.5, INK, 600)
chain(c, 22, 40, [(0, 170, ['Bench and track', 'built, measured']), (190, 190, ['Turning track', 'polarity change on the bench'], BL), (400, 180, ['Two trains', 'dispatcher, dry run first']),
      (600, 190, ['Loading, unloading', 'stops at the mark, interlocks']), (810, 150, ['Hatch mock-up', 'panel and track'])])
body = top + '<h2 style="margin-top:6px">What the L Tests That the Oval Cannot</h2>' + tbl + c.html().replace('<svg ', '<svg style="margin-top:4px" ', 1)
foot = ('Host proposal of 27 December: a second, L-shaped test layout in addition to the existing table, on bench work, not in the boardroom. Turning track, loading and unloading places and hatch mock-up as in the earlier expansion proposal of 25 December. '
        '5 ms and the reversing output: turning design (proposed). 1.5 s and the rail passage: wall hatch design (open). Radii: host decision of 27 December. Oval: test oval system definition (draft) and the plan on main.')
finish(__file__, land('Proposed Second Test Layout: L-Shaped', body, foot=foot))
