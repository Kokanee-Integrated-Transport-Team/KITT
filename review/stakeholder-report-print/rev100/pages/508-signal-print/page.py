import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io, json
from PIL import Image
# Print beds: print.png, drawn by build_print.py in this folder from STL files exported with OpenSCAD from the mast and block light CAD drafts.
D = os.path.dirname(os.path.abspath(__file__)); SZ = json.load(open(os.path.join(D, 'sizes.json')))
def crop(box, w):
    im = Image.open(os.path.join(D, 'print.png')).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
W = 462
u1, h1 = crop((44, 120, 1078, 830), W); u2, h2 = crop((1124, 180, 2158, 790), W)
s = S(960, max(h1, h2) + 20)
s.add(f'<image x="0" y="20" width="{W}" height="{h1}" href="{u1}"/>'); s.add(f'<image x="{960 - W}" y="20" width="{W}" height="{h2}" href="{u2}"/>')
s.t(0, 13, 'Signal masts of one turnout: 16 parts on 150 x 110 mm (5.91 x 4.33 in)', 12.5, INK, 600)
s.t(960 - W, 13, 'One block light fixture: 6 parts on 120 x 70 mm (4.72 x 2.76 in)', 12.5, INK, 600)

def mm(n, extra=''):
    a = SZ[n]; return ' x '.join(f'{x:g}' for x in a) + extra + '<br><span style="color:#6c6d6f">(' + ' x '.join(f'{x / 25.4:.2f}' for x in a) + ' in)</span>'
B = lambda n: f'<b class="bl">{n}</b>'
T = lambda h: h.replace('<table>', '<table style="font-size:11.6px;line-height:1.15">', 1)
ra = [(B(1), 'Housing, two sets (entry)', '1', mm('housing2'), 'back down, hoods up'),
      (B(2), 'Housing, one set (main, siding)', '2', mm('housing1'), 'back down, hoods up'),
      (B(3), 'Back covers', '3', mm('cover2', ' or 26.8 long'), 'flat'),
      (B(4), 'Mast tube, 2.6 mm bore', '3', mm('mast_high', '; low: 22.5 tall'), 'upright, 5 mm brim'),
      (B(5), 'Base plate, M3 screws', '3', mm('base'), 'flat, lip up'),
      (B(6), 'Foot, holds resistors', '3', mm('foot'), 'upside down'),
      (B(7), 'A plate, main mast', '1', mm('a_plate'), 'face down')]
rb = [(B(1), 'Head, six 5 mm lights', '1', mm('bl_head'), 'back down, lights up'),
      (B(2), 'Back cover', '1', mm('bl_cover'), 'flat'),
      (B(3), 'Sign: block, line, mile', '1', mm('bl_sign'), 'flat'),
      (B(4), 'Equipment case (the foot)', '1', mm('bl_case'), 'upside down'),
      (B(5), 'Base plate, as the signals', '1', mm('base'), 'flat, lip up'),
      (B(6), 'Mast tube, low or high', '1', mm('mast_low', '; high: 52.5 tall'), 'upright, 5 mm brim')]
cw = (16, 168, 26, 146, None)
ta = T(table(['', 'Part', 'Qty', 'Size, mm (in), print pose', 'Print orientation'], ra, cw))
tb = T(table(['', 'Part', 'Qty', 'Size, mm (in), print pose', 'Print orientation'], rb, cw))
body = s.html() + f'<div class="row" style="gap:36px;margin-top:4px"><div style="width:{W}px">{ta}</div><div style="width:{W}px">{tb}</div></div>'
foot = ('One bed is one print job; a damaged part is reprinted by its number. Sizes: bounding boxes of the exported CAD parts in print pose; bed layouts drawn for this page. Block light mast: low on the test table, high on the shelf at 2.3 m. '
        'Not printed: 5 mm LEDs (model ' + st('unknown') + '; the CAD uses a common size, to be measured on one LED first), resistor boards, flat cable. Both drafts ' + st('designed') + ': not printed, not test-fitted. '
        'Number of block light fixtures not decided.<br>'
        'Sources: mast CAD draft and block light CAD draft of 25 December (part list and print poses in their headers); signal parts sheet of 25 December (16 parts on 150 x 110 mm); host decisions of 25 December.')
finish(__file__, land('Signals and Block Lights: Printed Parts', body, foot=foot))
