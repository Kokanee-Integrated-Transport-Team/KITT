import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# Print layout and parts list of the turnout hut. Picture: hutprint.png, drawn by build_hutprint.py in this folder from the hut's
# 3D model of 25 December (hut_part.html, tower.js). Sizes are the model's; the split into parts is proposed here. Facts: sources.md.
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hutprint.png')
def crop(box, w):
    im = Image.open(SRC).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=88)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
u1, h1 = crop((10, 170, 870, 900), 420)
u2, h2 = crop((930, 20, 2150, 940), 470)
H = max(h1, h2) + 20
s = S(960, H)
s.t(0, 13, 'Parts taken apart, as the hut stands beside the track', 12.5, INK, 600); s.t(470, 13, 'Print layout, 10 mm (0.4 in) grid', 12.5, INK, 600); s.t(696, 13, 'printer and bed size not known', 12, GR)
s.add(f'<image x="0" y="20" width="420" height="{h1}" href="{u1}"/>'); s.add(f'<image x="470" y="20" width="470" height="{h2}" href="{u2}"/>')
B = lambda n: f'<b class="bl">{n}</b>'
rows = [(B(1), 'Floor', '1', '236 x 48 x 2 (9.3 x 1.9 x 0.1)', 'flat', 'plug openings not designed: 16 plugs below it; the 10 mm shelf slot is too narrow to grip them'),
        (B(2), 'Long wall, track side: windows, doors, vents', '1', '236 x 90 x 2 (9.3 x 3.5 x 0.1)', 'flat, outside face up', 'relief up to 1.5 mm stands up from the bed, no support'),
        (B(3), 'Long wall, back', '1', '236 x 90 x 2 (9.3 x 3.5 x 0.1)', 'flat', 'service opening for the hut not designed'),
        (B(4), 'End wall, one with windows', '2', '44 or 46 x 90 x 2 (1.7 or 1.8 x 3.5 x 0.1)', 'flat, outside face up', 'width not known, joints not designed: hut designer'),
        (B(5), 'Roof with slate deck', '1', '238 x 50 x 5 (9.4 x 2.0 x 0.2)', 'flat, deck up', 'model 237.6 x 49.6 mm; the trim overhangs the walls by 0.8 mm'),
        (B(6), 'Chimney', '2', '14 x 12 x 5 (0.6 x 0.5 x 0.2)', 'upright', 'decoration only'),
        ('', 'Board supports, controller mount, wall joints', '', 'size not set', '', 'not designed: no part to print yet')]
tbl = table(['', 'Part', 'Qty', 'Size, mm (in)', 'Orientation (proposed)', 'Note'], rows, (22, 262, 32, 196, 150, None))
notes = ul(['<b>Bed:</b> parts 1, 2, 3 and 5 are 236 to 238 mm (9.4 in) long, so the bed must take 238 mm in one direction, or those parts are split. Printer not chosen. ' + st('unknown'),
            '<b>Sizes:</b> measured from the 3D model; the 2 mm walls are drawing values, not a strength or fit check. Outside 48 x 236 x 97 mm, beside the single track. ' + st('proposed')])
body = s.html() + f'<div style="margin-top:6px">{tbl}</div><div style="margin-top:6px">{notes}</div>'
finish(__file__, land('Turnout Hut: Printed Parts', body,
    foot='8 printed parts per hut, one hut per turnout. Split into parts and print orientation proposed on this page; material, joints and fixings not designed. Not printed, not tested; fit beside the track not verified.<br>Sources: host-question sheets of 25 December (hut 3D model); host decisions of 24 and 25 December; test-oval system draft (marked do not build).'))
