import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# Hut pictures: crops of hut.png of the host-question sheets of 25 December (the sheet behind sample pages 127 and 128).
# Badge numbers in the open view are that sheet's own; the key below is rewritten from the fact sheet (sources.md).
SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'drafts', 'host-questions-2026-12-25', 'signal-parts', 'hut.png'))
def crop(box, w):
    im = Image.open(SRC).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
u1, h1 = crop((64, 228, 720, 612), 384)
u2, h2 = crop((758, 232, 1466, 608), 484)        # down to the sheet's own label '15 plugs below, in a slot of the shelf'
H = max(h1, h2) + 22
s = S(960, H)
s.r(0, 20, 384, H - 20, '#f3f3f5', 'none', 0, 6); s.r(404, 20, 556, H - 20, '#f3f3f5', 'none', 0, 6)
s.add(f'<image x="0" y="{H - h1}" width="384" height="{h1}" href="{u1}"/>')
s.add(f'<image x="440" y="{H - h2}" width="484" height="{h2}" href="{u2}"/>')
k = 384 / 656
s.r(30, H - h1 + 108 * k, 132 * k, 40 * k, '#f3f3f5', 'none', 0)       # cover the sheet's own '61 mm free' label
s.t(0, 13, 'Closed, beside the single track', 12.5, INK, 600); s.t(404, 13, 'Open, long wall removed; numbers keyed below', 12.5, INK, 600)
s.t(12, H - h1 + 132 * k, 'space of the second track', 12, RD, 600)
B = lambda n: f'<b class="bl">{n}</b>'
rows = [(B(1), 'Controller', 'Arduino Mega 2560 (Keyestudio KS0002), KS0006 shield', st('designed') + ' approved', 'runs every check and move; one per turnout'),
        (B(2), 'Keep-alive relay, timer', 'K-KA Omron G2R-2; TI CD74HC123E, about 100 ms', st('designed'), 'opens servo, lamp and frog feeds when D7 stops'),
        (B(3), 'Undervoltage monitor', 'TI TL7705ACP, trips at 4.46 to 4.64 V', st('designed'), 'opens K-KA before the 4.3 V brown-out'),
        (B(4), 'Servo relay', 'K-SV Omron G2R-2, coil from D6', st('designed'), 'servo powered only during a move'),
        (B(5), 'Three 5 V supplies', 'Murata OKI-78SR-5/1.5, 5 V 1.5 A each', st('designed'), 'logic, accessory, readers kept apart'),
        (B(6), 'Two lamp drivers', 'Toshiba TBD62083APG, 8 sink outputs each', st('designed'), 'input pulled down: floating pin = lamp dark'),
        (B(7), 'Two DCC inputs', '6N137, 2 x 510 ohm, tap fuse (part open)', st('designed'), '15 V track side reaches 5 V side by light only'),
        (B(8), 'CAN interface', 'MCP2515, ISO1042, RECOM R1SX-0505', st('designed'), 'reports to R.O.N.A.L.D.; isolated from the cable'),
        (B(9), 'Six resettable fuses', '1.1, 0.75, 3 x 0.5, 0.25 A; parts not selected', st('unknown'), 'one per 5 V feed that leaves the hut'),
        (B(10), 'Clock, street-lamp driver', 'Adafruit DS3231 (TC-01 only); driver not chosen', st('bought') + ' clock', 'street lamps only; no safety role'),
        (B(11), 'Frog relays', 'K-RT, K-FE: Omron G2R-1-E DC5, SPDT, 16 A', st('designed'), 'frog polarity; frog on or off')]
tbl = table(['', 'Part', 'Model', 'Status', 'What it does'], rows, (22, 152, 300, 150, None))
notes = ul(['<b>Relays:</b> the G2R-1-E and G2R-2 do not fit the P2RF screw sockets on the parts list; mounting not designed.',
            '<b>Board:</b> one 100 x 160 mm perfboard is drawn; the hardware check found it does not fit the hut. Split not designed.',
            '<b>Plugs:</b> 16 needed, 15 drawn; the 10 mm shelf slot is too narrow to grip them.', '<b>Printed parts:</b> 8 per hut, laid out for printing on Turnout Hut: Printed Parts.'])
body = s.html() + f'<div style="margin-top:8px">{tbl}</div><div style="margin-top:6px">{notes}</div>'
finish(__file__, land('Turnout Hut: Inside', body,
    foot='Hut 48 x 236 x 97 mm, a two-storey signal tower, where the second track of a turnout would be: 61 mm to the next track centre, 32 mm kept clear. Not constructed; fit not verified. Part models from the test-oval system draft (marked do not build).<br>Sources: host-question sheets of 25 December (pictures); host decisions of 24 and 25 December; test-oval system draft; part sheets; purchase record.'))
