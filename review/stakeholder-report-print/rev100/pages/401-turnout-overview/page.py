import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# 3D view of one turnout from the host-question sheets of 25 December (overview.png, the sheet behind sample page 124),
# cropped here; the numbers in the picture are that sheet's own. Every fact in the key is re-checked: sources.md.
SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'drafts', 'host-questions-2026-12-25', 'signal-parts', 'overview.png'))
def crop(box, w):
    im = Image.open(SRC).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
url, h = crop((64, 236, 2122, 1012), 960)
s = S(960, h)
s.r(0, 0, 960, h, '#f3f3f5', 'none', 0, 6)
s.add(f'<image x="0" y="0" width="960" height="{h}" href="{url}"/>')
s.tt(946, 22, ['One turnout with its hut, sensors and signals', 'proposed arrangement, numbers keyed below'], 13, INK, 'end', dy=16)
B = lambda n: f'<b class="bl">{n}</b>'
left = [(B(1), '<b>Turnout hut</b>, 48 x 236 x 97 mm, beside the single track', st('proposed')),
        (B(2), '<b>Servo</b> Adeept AD002, glued on, steel wire to tie bar', st('bought') + ' not connected'),
        (B(3), '<b>Two microswitches</b> SW-N, SW-R; bracket not designed', st('bought') + ' not fitted'),
        (B(4), '<b>Three IR beams</b>, TSAL6200 and TSSP4038, 38 kHz', st('designed')),
        (B(5), '<b>Frog</b>, Peco Electrofrog, fed through K-RT and K-FE', st('bought') + ' laid'),
        (B(6), '<b>Entry signal</b>, two heads, 6 lamps', st('designed')),
        (B(7), '<b>Main signal</b>, one head, 3 lamps', st('designed'))]
right = [(B(8), '<b>Siding signal</b>, one head, 3 lamps', st('designed')),
         (B(9), '<b>Block light</b>; lights 2 to 5 switched by the hut', st('designed')),
         (B(10), '<b>BD20 occupancy detector</b>, up to 2 per hut; oval: 6 on 4 huts', st('bought') + ' 4 in hand'),
         (B(11), '<b>RFID reader</b> PN532 under the track, 3 per hut; first 10 due 5 January 2027, delivery not recorded', st('bought') + ' 15 ordered'),
         (B(12), '<b>Street lamps</b>: type, supply and driver', st('unknown')),
         (B(13), '<b>Cable slots</b> in the shelf; cables run below to the hut', st('proposed')),
         ('', 'Wiring: see Turnout to Hut: Wiring. Frog feed in both routes: see Turnout and Frog Polarity', '')]
W = (24, 300, None)
c = S(960, 58); c.t(0, 12, 'One move, in order', 12.5, INK, 600)
X = [(0, 112, ['EX-RAIL on CSB1', 'sends it once']), (124, 108, ['track rails', 'DCC accessory']), (244, 112, ['turnout hut', 'checks, then moves'], BL), (368, 108, ['servo', 'moves the points']), (488, 116, ['two microswitches', 'prove the end']), (616, 108, ['CAN state frame', 'to R.O.N.A.L.D.']), (736, 104, ['R.O.N.A.L.D. sets', 'the lined latch']), (852, 108, ['EX-RAIL lets', 'the train go'])]
chain(c, 20, 38, X)
body = s.html() + c.html().replace('<svg ', '<svg style="margin-top:8px" ', 1) + f'<div class="row" style="margin-top:8px;gap:24px"><div style="flex:1">{table(None, left, W)}</div><div style="flex:1">{table(None, right, W)}</div></div>'
finish(__file__, land('Turnout: Parts at the Track', body,
    foot='On the test oval today: four Peco turnouts laid (T1 to T4) and four servos fitted, wires not connected. Every other item is on paper. Place of the hut against the tie bar is a sketch, not decided.<br>Sources: host-question sheets of 25 December (picture); host decisions of 22 to 25 December; test-oval system draft (marked do not build); purchase record.'))
