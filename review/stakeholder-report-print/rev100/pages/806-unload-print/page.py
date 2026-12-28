import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import io, json
D = os.path.dirname(os.path.abspath(__file__))
# bed-1.png to bed-4.png and parts.json are made by bed.py from the designer's STL files and layout check
P = json.load(io.open(os.path.join(D, 'parts.json'), encoding='utf-8'))
import base64
from PIL import Image
def uri(n, crop=0):                               # embedded, so the picture survives the report build in another folder
    im = Image.open(os.path.join(D, n)).convert('RGB')
    if crop: im = im.crop((0, crop, im.width, im.height))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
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
# beds of the other print files, read from the designer's 3MF projects by bed2.py (bedx-*.png)
def mini(key, n, lab):
    return (f'<div style="width:72px;position:relative"><img src="{uri(f"bedx-{key}-{n}.png", 40)}" style="width:72px;height:53px;display:block;border:1px solid #d9dade;border-radius:3px">'
            f'<span class="nb" style="position:absolute;left:2px;top:2px">{lab}</span></div>')
def strip(key, n): return '<div class="row" style="gap:4px;margin:3px 0 1px">' + ''.join(mini(key, i + 1, str(i + 1)) for i in range(n)) + '</div>'
cap = lambda t: f'<div style="font-size:12px;line-height:1.25;margin-bottom:5px">{t}</div>'
others = ('<h2 style="margin-top:0">Other Print Files <span>beds from the designer&rsquo;s 3MF files</span></h2>'
          + strip('elec', 4) + cap('<b>Electronics v3</b>, grey PLA, 274.2 g, 6 h 32 min: 1 rack 26.1 g; 2 deck tray and 2 pegs 22.0 g; 3 room tower v3, 117 x 217 x 84, 185.8 g; 4 stop pod 40.3 g, sized for the withdrawn LA38 button')
          + strip('sens', 2) + cap('<b>Sensor brackets</b>, 91 g, 3 h 36 min: 1 grey ASA, 18 parts, 85 g; 2 white PLA, 2 lamps, 6 g')
          + strip('bos', 3) + cap('<b>Order station case rev 4</b>: 1 front plate, 51 g white and 43 g blue, 206 min; 2 reader carrier 19 g, 24 min; 3 back box, white, 83 g, 94 min')
          + cap('<b>Not sliced, no bed layout:</b> catch tray, option E (draft, about 171&nbsp;g); peg test piece (draft, about 39&nbsp;g). Gondola and hanger on hold.'))
css = '<style>.nb{display:inline-block;width:17px;height:17px;border-radius:50%;background:#0000dd;color:#fff;font-weight:600;font-size:11px;line-height:17px;text-align:center}</style>'
body = (css + beds + f'<div class="row" style="gap:18px;margin-top:8px"><div style="flex:1">{t1}</div><div style="width:308px">{others}</div></div>')
foot = ("Bambu X1 Carbon, bed 256 x 256 mm (10 x 10 in), grid 10 mm; no supports. Plates 1 to 3 placed as in the designer's layout check; the wall lift plate is arranged for this page; the other beds as saved in the designer's files. "
        "Sizes are bounding boxes of the STL files in print pose; weights and times are slicer estimates. Print files only: nothing printed. Electronics v3 replaces the room tower of the bench set. "
        "Sources: lift designer's bench set, wall lift v2, electronics v3, sensor bracket, catch tray and order station case files (draft, 19 to 26 December).")
finish(__file__, land('Unloader and Wall Lift: Printed Parts', body, lead=f'{st("designed")} Print layouts from the designer&rsquo;s print files; plates 1 to 3 are the whole bench test of lifting a can off a car: 13 pieces, 681 g, 15 h 06 min', foot=foot))
