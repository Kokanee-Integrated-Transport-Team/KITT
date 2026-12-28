import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# Pictures: brewery.png, drawn by build_brewery.py in this folder from the enclosure model files (sizes in sources.md).
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brewery.png')
def crop(box, w):
    im = Image.open(SRC).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=88)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" style="display:block;width:{w}px;height:{h}px">'
a = crop((0, 0, 1124, 748), 476)
beds = crop((0, 768, 1920, 1164), 960)
B = lambda n: f'<b class="bl">{n}</b>'
rows = [(B(1), 'Walls: front, rear, east, west upper', '4', '402 x 230; 287 x 230; 287 x 130; 3 thick<br>(15.8 x 9.1; 11.3 x 9.1; 11.3 x 5.1)', 'split not set'),
        (B(2), 'West power panel, removable', '2', '263 x 96 x 3 (10.4 x 3.8), in all', 'split not set'),
        (B(3), 'Roof lids, lift off', '2', '203 x 211 x 12 (8.0 x 8.3 x 0.5)', '0.9 mm over margin'),
        (B(4), 'Rear roof strip, fixed', '1', '405 x 80 x 3 (15.9 x 3.1)', 'split not set'),
        (B(5), 'Tower', '1', '115 x 115 x 55 (4.5 x 4.5 x 2.2)', 'trim down, bed 4'),
        (B(6), 'Tower cap', '1', '117 x 117 x 11 (4.6 x 4.6 x 0.4)', 'lip up'),
        (B(7), 'Light panel with bezel', '1', '124 x 124 x 7 (4.9 x 4.9 x 0.3)', 'face down'),
        (B(8), 'LED retainer plate', '1', '2 thick; outline not set', 'flat'),
        (B(9), 'Cooling-tower casing', '1', '152 x 54 x 22 (6.0 x 2.1 x 0.9)', 'open side down'),
        (B(10), 'Fan stacks', '3', '52 dia. x 18 (2.0 x 0.7)', 'foot down'),
        (B(11), 'Finger guards', '3', '52 dia. x 1.6 (2.0 x 0.06)', 'flat'),
        (B(12), 'PC fan grilles; filter frame', '2; 1', '88 x 88 x 3 (3.5 x 3.5); 80 x 80 x 3', 'flat'),
        (B(13), 'Annex: walls, east panel, roof', '1 set', '92 x 172 x 115 (3.6 x 6.8 x 4.5)', 'split not set'),
        (B(14), 'Cable downspouts', '4', '16 x 12 or 22 x 15, 220 (8.7) long', 'longer than bed'),
        (B(15), 'Deck tiles', '4', '198 x 140 x 4 (7.8 x 5.5 x 0.2)', 'beds 5 to 8'),
        (B(16), 'Base and floor plate', '1 set', '406 x 291 (16.0 x 11.5) plus annex', 'split not set'),
        (B(17), 'Board sleds', 'each', 'size not set', 'not set')]
tbl = table(['', 'Part', 'Qty', 'Size, mm (in)', 'Print'], rows, (16, 150, 30, 196, None))
tbl = '<style>.t5 table td,.t5 table th{font-size:11.4px!important;line-height:1.15!important;padding:1.6px 5px 1.6px 0!important;white-space:nowrap}</style><div class="t5">' + tbl + '</div>'
lead = ('<b>Proposed: on top of the fridge</b> (host, 27 December). Footprint 494 x 287 mm (19.4 x 11.3 in) with the annex: twice the width of the fridge cold box as designed '
        '(about 246 wide x 285 deep, 1,268 mm high with its first cooling unit). Size and contents for the fridge top: not set. ' + st('proposed'))
body = (f'<div class="row" style="gap:14px"><div style="width:476px">{a}</div><div style="flex:1">{tbl}</div></div>'
        f'<div style="margin-top:8px">{beds}</div>')
foot = ('Inside: Pi 5, hut 0 Mega, command station, USB hubs, supplies, power bar; power storey to 100 mm, electronics 100 to 230 mm. To be redrawn for the 24 V main supply with buck converters '
        '(ratings, models not known). Bed 220 x 220 mm, 5 mm margin: 210 mm usable. Roof lids 210.9 mm deep: 0.9 mm over the margin; they fit the 220 mm bed only without it. Bed layout not drawn for parts 1, 2, 4, 8, 13, 14, 16, 17: split lines or outlines not designed; coordinator. Poses other than the panel proposed. Sources: enclosure model and README, branch feature/control-enclosure; lift designer.')
finish(__file__, land('Control Enclosure: Columbia Brewery', body, lead=lead, foot=foot))
