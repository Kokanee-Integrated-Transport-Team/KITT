"""BOS-1 order station: external wiring drawn on the board layout (top view, parts side), Letter landscape, 1 page.
Board geometry, runs and lead holes as make_wiring_sheet.py. Writes BOS-1_esp_wiring_board.html; PDF:
  msedge --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=BOS-1_esp_wiring_board.pdf BOS-1_esp_wiring_board.html"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 40.0, 38.9
S = 11.0
ML, MT = 335, 70
VW, VH = ML + W * S + 335, MT + H * S + 75
gx = lambda c: 3.49 + 2.54 * c
gy = lambda r: 5.87 + 2.54 * r
X = lambda c: ML + gx(c) * S
Y = lambda r: MT + gy(r) * S

C5V, CGND, CSPI, CDAT, CPI, CLED5 = "#d0453a", "#4a4a4a", "#7b5cc9", "#d89a00", "#1b9a6a", "#e07b20"
RUNS = [
    (C5V, [(0, 0), (0, 11), (8, 11)]), (C5V, [(2, 5), (0, 5)]), (C5V, [(1, 9), (0, 9)]), (C5V, [(3, 0), (4, 0)]),
    (CGND, [(2, 2), (3, 2), (3, 1), (4, 1)]), (CGND, [(4, 1), (7, 1), (7, 10)]),
    (CGND, [(1, 10), (12, 10)]), (CGND, [(12, 10), (13, 10), (13, 6), (12, 6)]),
    (CSPI, [(2, 3), (4, 3)]), (CSPI, [(2, 4), (4, 4)]), (CSPI, [(2, 6), (4, 6)]), (CSPI, [(2, 7), (4, 7)]),
    (CDAT, [(4, 8), (4, 9), (5, 9)]), (CDAT, [(8, 9), (12, 9)]), (CLED5, [(11, 11), (12, 11)]),
    (CPI, [(10, 7), (12, 7)]), (CPI, [(10, 8), (12, 8)]),
]
J1 = ["5V", "GND", "3V3", "GP1", "GP2", "GP3", "GP4", "GP5", "GP6"]
J2 = ["TX", "RX", "GP13", "GP12", "GP11", "GP10", "GP9", "GP8", "GP7"]
# external devices: (title, side, x0, x1, [(lead hole, device pin, colour, Zero pin note)], fitted)
DEVICES = [
    ("PN532 RFID reader", -1, 70, 205, [((2, 2), "GND", CGND, "GND"), ((2, 3), "SCK", CSPI, "GP1"),
                                         ((2, 4), "MISO", CSPI, "GP2"), ((2, 5), "VCC", C5V, "5 V rail"),
                                         ((2, 6), "MOSI", CSPI, "GP4"), ((2, 7), "SS (NSS)", CSPI, "GP5")], True),
    ("5 V outlet supply", -1, 70, 205, [((1, 9), "+5 V", C5V, "5 V rail"), ((1, 10), "GND", CGND, "GND")], True),
    ("Pi USB-serial adapter", 1, VW - 205, VW - 70, [((12, 6), "GND", CGND, "GND"), ((12, 7), "TXD", CPI, "GP8 (RX)"),
                                                    ((12, 8), "RXD", CPI, "GP7 (TX)")], True),
    ("WS2812 LED ring", 1, VW - 205, VW - 70, [((12, 9), "DIN", CDAT, "GP6 via R1"), ((12, 10), "GND", CGND, "GND"),
                                              ((12, 11), "5V", CLED5, "5 V via D1")], False),
]

o = []
a = o.append
a(f'<svg viewBox="0 0 {VW:.0f} {VH:.0f}" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">')
a(f'<rect x="{ML}" y="{MT}" width="{W*S}" height="{H*S}" rx="4" fill="#eef4ea" stroke="#5d7a55" stroke-width="1.5"/>')
for c in range(14):
    a(f'<text x="{X(c):.1f}" y="{MT-6}" font-size="9" fill="#8a8a8a" text-anchor="middle">{c}</text>')
for c in range(14):
    for r in range(13):
        if (c, r) in ((0, 12), (13, 12)):
            continue
        a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{0.55*S:.1f}" fill="#fff" stroke="#b5bfb2" stroke-width="0.8"/>')
for x, y in ((2.0, 2.0), (W - 2.0, 2.0), (gx(0), gy(12)), (gx(13), gy(12))):
    a(f'<circle cx="{ML+x*S:.1f}" cy="{MT+y*S:.1f}" r="{1.0*S:.1f}" fill="#d9d9d9" stroke="#666" stroke-width="1"/>')
for col, run in RUNS:
    pts = " ".join(f"{X(c):.1f},{Y(r):.1f}" for c, r in run)
    a(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.6" stroke-dasharray="6,4" '
      'stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.75"/>')
# sockets, Zero outline
for col, names, side in ((4, J1, 1), (10, J2, -1)):
    a(f'<rect x="{X(col)-1.27*S:.1f}" y="{Y(0)-1.27*S:.1f}" width="{2.54*S:.1f}" height="{9*2.54*S:.1f}" '
      'fill="#2b2b2e" fill-opacity="0.82" rx="2"/>')
    for r, n in enumerate(names):
        a(f'<circle cx="{X(col):.1f}" cy="{Y(r):.1f}" r="3.2" fill="#c9a43a"/>')
        a(f'<text x="{X(col) + side*(1.27*S+4):.1f}" y="{Y(r)+3.5:.1f}" font-size="9.5" font-weight="bold" '
          f'fill="#1f3d7a" text-anchor="{"start" if side > 0 else "end"}">{n}</text>')
zx0, zx1, zy0, zy1 = X(7) - 9 * S, X(7) + 9 * S, Y(0) - 2.6 * S, Y(8) + 2.0 * S
a(f'<rect x="{zx0:.1f}" y="{zy0:.1f}" width="{zx1-zx0:.1f}" height="{zy1-zy0:.1f}" rx="5" fill="none" '
  'stroke="#2f5fb3" stroke-width="1.4" stroke-dasharray="2,3"/>')
a(f'<rect x="{X(7)-4.5*S:.1f}" y="{zy0-1.2*S:.1f}" width="{9*S:.1f}" height="{3.0*S:.1f}" rx="3" fill="#c8ccd2" stroke="#666"/>')
a(f'<text x="{X(7):.1f}" y="{zy0+0.75*S:.1f}" font-size="9" text-anchor="middle">USB-C</text>')
a(f'<text x="{X(7):.1f}" y="{Y(4.5)+4:.1f}" font-size="10" font-weight="bold" fill="#2f5fb3" text-anchor="middle">ESP32-S3-Zero</text>')
a(f'<text x="{X(7):.1f}" y="{Y(5.0)+4:.1f}" font-size="8" fill="#2f5fb3" text-anchor="middle">chip side up</text>')


def axial(c0, c1, r, body, label, band_right, dy):
    x0, x1, y = X(c0), X(c1), Y(r)
    a(f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="#9a9a9a" stroke-width="1.6"/>')
    bl, br = x0 + 0.24 * (x1 - x0), x1 - 0.24 * (x1 - x0)
    a(f'<rect x="{bl:.1f}" y="{y-1.3*S:.1f}" width="{br-bl:.1f}" height="{2.6*S:.1f}" rx="5" fill="{body}" '
      'fill-opacity="0.88" stroke="#222" stroke-width="0.8"/>')
    if band_right:
        a(f'<rect x="{br-0.88*S:.1f}" y="{y-1.3*S:.1f}" width="{0.88*S:.1f}" height="{2.6*S:.1f}" fill="#d8d8d8"/>')
    a(f'<text x="{(x0+x1)/2:.1f}" y="{y+dy:.1f}" font-size="9" font-weight="bold" text-anchor="middle">{label}</text>')


axial(0, 3, 0, "#2a2a2a", "D2", True, -1.7 * S)
axial(5, 8, 9, "#d9b27c", "R1", False, -1.6 * S)
axial(8, 11, 11, "#2a2a2a", "D1", True, 2.4 * S)

# external wires and device boxes, pins level with their lead holes
for title, side, x0, x1, pins, fitted in DEVICES:
    ys = [Y(r) for (c, r), *_ in pins]
    y0, y1 = min(ys) - 0.45 * 2.54 * S, max(ys) + 0.45 * 2.54 * S
    below = title in ("5 V outlet supply", "WS2812 LED ring")
    a(f'<rect x="{x0}" y="{y0:.1f}" width="{x1-x0}" height="{y1-y0:.1f}" rx="6" fill="{"#f3f5f9" if fitted else "#fff"}" '
      f'stroke="#333" stroke-width="1.5"{"" if fitted else " stroke-dasharray=\"6,4\""}/>')
    a(f'<text x="{(x0+x1)/2}" y="{(y1+15) if below else (y0-7):.1f}" font-size="11.5" font-weight="bold" text-anchor="middle">{title}</text>')
    if not fitted:
        a(f'<text x="{(x0+x1)/2}" y="{y1+29:.1f}" font-size="9.5" fill="#b03030" font-style="italic" text-anchor="middle">'
          'not arrived: insulate the 3 lead ends</text>')
    px = x1 if side < 0 else x0
    for (c, r), name, col, note in pins:
        y = Y(r)
        a(f'<line x1="{px}" y1="{y:.1f}" x2="{X(c):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="3.4" '
          f'stroke-linecap="round"{"" if fitted else " stroke-dasharray=\"8,5\""}/>')
        a(f'<circle cx="{X(c):.1f}" cy="{y:.1f}" r="{1.1*S:.1f}" fill="none" stroke="#111" stroke-width="1.6"/>')
        a(f'<circle cx="{px}" cy="{y:.1f}" r="3.5" fill="#c9a43a" stroke="#6b5414"/>')
        a(f'<text x="{px + side*7}" y="{y+4:.1f}" font-size="10.5" font-weight="bold" fill="#1f3d7a" '
          f'text-anchor="{"end" if side < 0 else "start"}">{name}</text>')
        nx = (px + (ML if side < 0 else ML + W * S)) / 2
        a(f'<text x="{nx:.1f}" y="{y-4:.1f}" font-size="8.5" fill="{col}" text-anchor="middle">{c},{r} &#8594; {note}</text>'
          if side < 0 else
          f'<text x="{nx:.1f}" y="{y-4:.1f}" font-size="8.5" fill="{col}" text-anchor="middle">{note} &#8592; {c},{r}</text>')
a(f'<text x="{ML+W*S/2:.1f}" y="{MT+H*S+16:.1f}" font-size="9.5" fill="#666" text-anchor="middle">Cut edge</text>')
a("</svg>")
SVG = "\n".join(o)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><title>BOS-1 Board Wiring</title>
<style>
@page {{ size: Letter landscape; margin: 0.4in 0.45in; }}
body {{ font-family: Arial, Helvetica, sans-serif; color: #111; font-size: 9.5pt; margin: 0; }}
h1 {{ font-size: 15pt; margin: 0 0 2px; }}
.sub {{ color: #555; font-size: 9pt; margin-bottom: 4px; }}
svg {{ width: 100%; height: auto; max-height: 6.2in; }}
ul {{ margin: 4px 0 0; padding-left: 16px; columns: 2; column-gap: 24px; font-size: 9pt; }} li {{ margin: 1px 0; break-inside: avoid; }}
</style></head><body>
<h1>BOS-1 Order Station: External Wiring on the Board</h1>
<div class="sub">Top view (parts side), USB-C end at the top, same as the BOS-1 wiring sheet. <b>Solid wires:</b> external leads, each
soldered in the black-ringed hole on its row. <b>Dashed on the board:</b> underside runs. Small text on each wire: hole (col,row) and the Zero pin it reaches.</div>
{SVG}
<ul>
<li>PN532: 6 wires (SPI), mode switches set to SPI. Wire by the labels printed on the PN532; its header order may differ from this drawing. IRQ and RSTO not connected.</li>
<li>Supply: 5 V, 1 A or more. +5 V in hole 1,9; GND in hole 1,10. Check polarity with a meter before connecting.</li>
<li>Pi adapter: 3.3 V logic. Its TXD goes to the board's TXD hole (12,7, Zero RX) and RXD to 12,8 (Zero TX). Leave its 5 V and 3.3 V pins unconnected.</li>
<li>LED ring not arrived: solder the three LED leads now if convenient, and tape or heat-shrink the free ends separately so they cannot touch. The firmware runs without the ring.</li>
<li>Before power: Zero out of its sockets, meter on continuity, 5 V hole (1,9) to GND hole (1,10) must not beep.</li>
</ul>
</body></html>"""

out = os.path.join(HERE, "BOS-1_esp_wiring_board.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print(out)
