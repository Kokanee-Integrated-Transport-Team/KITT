import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# New page (host marks of 27 December: "SHOW THE 3DP BED", "DO THIS FOR ANY OF OUR 3DP DAIGRAMS"; broken pictures on sample pages 153 and 154).
# Exploded view and print bed: sheet/build_cover.py from sheet/reader_cover.scad (copy of the draft .scad, unchanged); every size computed there.
# Cable route: crop of the reader installation sheet of 25 December (rfid2.png), heading cut off.
H = os.path.dirname(os.path.abspath(__file__))
COV = os.path.join(H, 'sheet', 'cover.png')
RF2 = os.path.normpath(os.path.join(H, '..', '..', '..', '..', 'drafts', 'host-questions-2026-12-25', 'signal-parts', 'rfid2.png'))
def crop(src, box, w):
    im = Image.open(src).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
img = lambda u, w, h: f'<img src="{u}" width="{w}" height="{h}" style="display:block;border-radius:4px">'
u1, h1 = crop(COV, (62, 170, 1088, 1006), 322)
u2, h2 = crop(COV, (1116, 170, 2140, 1006), 322)
u3, h3 = crop(RF2, (1112, 244, 2136, 694), 540)
N = lambda n: f'<span style="display:inline-block;width:17px;height:17px;border-radius:50%;background:#0000dd;color:#fff;font-weight:600;font-size:11px;line-height:17px;text-align:center">{n}</span>'
parts = table(['', 'Part', 'Qty', 'Size, mm (in)', 'On the bed'],
              [(N(1), 'Tray', '1', '46.9 x 44.6 x 5.5 (1.85 x 1.76 x 0.22)', 'floor down'),
               (N(2), 'Lid', '1', '46.9 x 44.6 x 2.6 (1.85 x 1.76 x 0.10); plate 1.0', 'plate down, tabs up')], (20, 30, 28, 136, None))
side = ('<h2 style="margin-top:0">Parts list, per reader</h2>' + parts + ul([
    '<b>15 sets</b> for the 15 readers ' + st('bought') + '; plate drawn with 3 sets, 100 x 146 mm, 6 mm between parts as in the .scad. Printer and bed size not chosen.',
    '<b>Material:</b> plain PETG or PLA. No carbon- or metal-filled filament and no screws: metal weakens the reading.',
    '<b>Closed box 6.5 mm (0.26 in) high.</b> Board size from the maker\'s guide, not verified: measure one board, then change the board line of the .scad.']))
why = ('<h2 style="margin-top:0">Why the cover and the route matter</h2>' + ul([
    '<b>Insulation:</b> the reader is wired straight to the controller with no isolation; the cover keeps rails, loose track conductors and screws off the board.',
    '<b>Read distance:</b> the cover puts the antenna 1.5 to 3 mm deeper (estimate). Bench step: read a tag through cork, tie and rail at 21.5 mm with metal behind it.',
    '<b>Pocket:</b> 7 mm deep in the shelf, below the cork (proposed); depth not confirmed: detection designer with the track-support designer.',
    '<b>Cable below the shelf</b> ' + st('proposed') + ': one 8 mm hole, clips along the underside, up into the hut; 50 mm from track feeders, crossing them at right angles. Above the shelf only where it cannot be drilled.',
    '<b>Repair:</b> cable from below, on a step; the reader from above, with the track lifted.']))
row1 = (f'<div class="row" style="gap:14px"><div style="flex:none">{img(u1, 322, h1)}</div><div style="flex:none">{img(u2, 322, h2)}</div>'
        f'<div style="flex:1;font-size:12.2px;line-height:1.22">{side}</div></div>')
row2 = (f'<div class="row" style="gap:16px;margin-top:8px"><div style="flex:none"><div style="font-weight:600;margin:0 0 3px">Cable route: below the shelf, up into the hut</div>{img(u3, 540, h3)}</div>'
        f'<div style="flex:1;font-size:12.2px;line-height:1.22">{why}</div></div>')
foot = ('Sizes computed from reader_cover.scad (draft, nothing printed): board 42.7 x 40.4 x 4.0 mm, 0.5 mm gap, wall 1.6 mm, floor 1.0 mm, lid 1.0 mm, cable notch 8 mm, lid clicks in. '
        'Sources: reader cover .scad and reader installation sheet of 25 December (proposed); test oval draft of 24 December (bench step 13); reader order record.')
finish(__file__, land('Tag Reader Cover: Print Bed and Parts', row1 + row2, foot=foot))
