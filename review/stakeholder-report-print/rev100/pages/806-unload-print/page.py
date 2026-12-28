import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import io, json
D = os.path.dirname(os.path.abspath(__file__))
# bed-1.png to bed-4.png and parts.json are made by bed.py from the designer's STL files and layout check
P = json.load(io.open(os.path.join(D, 'parts.json'), encoding='utf-8'))
import base64
from PIL import Image
def uri(n):                                       # embedded, so the picture survives the report build in another folder
    b = io.BytesIO(); Image.open(os.path.join(D, n)).convert('RGB').save(b, 'JPEG', quality=88)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

CAP = [('Plate 1, PLA', '169 g, 3 h 53 min'), ('Plate 2, PLA', '300 g, 6 h 45 min'), ('Plate 3, PLA', '212 g, 4 h 28 min'), ('Wall lift v2, grey ASA', '110.0 g, 3 h 49 min')]
fig = ''.join(f'<div style="width:232px"><img src="{uri(f'bed-{i + 1}.png')}" style="width:232px;height:186px;display:block;border:1px solid #d9dade;border-radius:3px">'
              f'<div style="margin-top:2px"><b>{a}</b> <span style="color:#6c6d6f">{b}</span></div></div>' for i, (a, b) in enumerate(CAP))
beds = f'<div class="row" style="gap:10px;margin-top:2px">{fig}</div>'

NAME = {'bench_ramp': 'Bench ramp: fences, stop, beam 2 posts', 'carriage_w': 'Wall carriage with the long rack', 'tie_bar': 'Tie bar and wire route',
        'pinion_p2': 'Pinion, 14 teeth, module 1.5', 'tower': 'Room tower: deck, motor seat, rod blocks', 'wall_stand': 'Wall stand: rod posts, switch pedestals',
        'room_stand': 'Room stand with switch pedestals', 'carriage_r': 'Room carriage with the short rack', 'room_plate': 'Room plate', 'wall_plate': 'Wall plate',
        'outline_gauge': 'Train outline gauge', 'setting_gauge': 'Setting gauge', 'top_mount': 'Top end mount with catch nose',
        'bottom_mount': 'Bottom end mount with motor seat', 'motor_cover': 'Motor cover'}
def mm(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def inch(v): return f'{v / 25.4:.1f}'
rows, seen = [], {}
for p in P:
    if p['part'] in seen: seen[p['part']][2] += 1; continue
    r = [f'<span class="nb">{p["n"]}</span>', NAME[p['part']], 1, f'{mm(p["x"])} x {mm(p["y"])} x {mm(p["z"])} ({inch(p["x"])} x {inch(p["y"])} x {inch(p["z"])})', p['printed'].replace('As used, edge up', 'as used, edge up').lower()]
    seen[p['part']] = r; rows.append(r)
t1 = table(['', 'Part', 'Qty', 'Size, mm (in), as printed', 'Print orientation'], rows, (24, 222, 30, 196, None))
other = [('Electronics v3: room tower v3, rack, deck tray, pegs', 'tower v3 117 x 217 x 84, 185.8 g'), ('Stop pod', '48.8 x 48.8 x 60.4, 40.3 g'),
         ('Sensor brackets and lamps, C-beam', '91 g; size not set'), ('Catch tray, option E (draft, not sliced)', '205 x 166 x 85, about 171 g'),
         ('Peg test piece, 2 parts', 'about 39 g; size not set'), ('Gondola and hanger (on hold)', 'size not set'), ('Order station case rev 4, 3 parts', 'face about 90 x 140')]
t2 = table(['Other printed parts at B', 'Size, mm; weight'], other, (196, None))
css = '<style>.nb{display:inline-block;width:17px;height:17px;border-radius:50%;background:#0000dd;color:#fff;font-weight:600;font-size:11px;line-height:17px;text-align:center}</style>'
body = (css + beds + f'<div class="row" style="gap:18px;margin-top:8px"><div style="flex:1">{t1}</div><div style="width:300px">{t2}'
        + ul(['<b>Why:</b> plates 1 to 3 are every printed part of the bench test of lifting a can off a car: 13 pieces, 681 g, 15 h 06 min on one printer.',
              '<b>Not drawn in this revision:</b> bed layouts of the other sets.']) + '</div></div>')
foot = ("Bambu X1 Carbon, bed 256 x 256 mm (10 x 10 in), grid 10 mm; no supports. Plates 1 to 3 placed as in the designer's layout check; the wall lift plate is arranged for this page (the designer's file has its own layout). "
        "Sizes are bounding boxes of the STL files in print pose; weights and times are slicer estimates. Print files only: nothing printed. Electronics v3 replaces the room tower of the bench set. "
        "Sources: lift designer's bench set, wall lift v2, electronics v3, catch tray and order station case files (draft, 23 to 26 December).")
finish(__file__, land('Unloader and Wall Lift: Printed Parts', body, lead=f'{st("designed")} Print layouts for the unloader bench set and the wall lift, from the designer&rsquo;s print files', foot=foot))
