"""BOS-1 order station: pin-to-pin wiring diagram for the ESP32-S3-Zero (Letter landscape, 1 page).
Same connections as make_perfboard.py / BOS-1_wiring_sheet. Writes BOS-1_esp_wiring.html; PDF:
  msedge --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=BOS-1_esp_wiring.pdf BOS-1_esp_wiring.html"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
C5V, CGND, CSPI, CDAT, CPI, CLED5 = "#d0453a", "#4a4a4a", "#7b5cc9", "#d89a00", "#1b9a6a", "#e07b20"
J1 = ["5V", "GND", "3V3", "GP1", "GP2", "GP3", "GP4", "GP5", "GP6"]
J2 = ["TX", "RX", "GP13", "GP12", "GP11", "GP10", "GP9", "GP8", "GP7"]
ZX0, ZX1 = 430, 590
PY = lambda i: 160 + 30 * i
o = []
a = o.append


def line(pts, col, w=3):
    a(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" '
      'stroke-linejoin="round" stroke-linecap="round"/>')


def text(x, y, s, size=11, anchor="start", col="#111", bold=False, italic=False):
    a(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{col}"'
      f'{" font-weight=\"bold\"" if bold else ""}{" font-style=\"italic\"" if italic else ""}>{s}</text>')


def box(x0, y0, x1, y1, title, sub=""):
    a(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="6" fill="#f3f5f9" stroke="#333" stroke-width="1.5"/>')
    text((x0 + x1) / 2, y0 - 8, title, 12, "middle", bold=True)
    if sub:
        text((x0 + x1) / 2, y1 + 15, sub, 9.5, "middle", "#555", italic=True)


def pin(x, y, name, side):            # side: label inside the box to the left (-1) or right (+1) of the pin
    a(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#c9a43a" stroke="#6b5414"/>')
    text(x + side * 8, y + 4, name, 10.5, "start" if side > 0 else "end", "#1f3d7a", bold=True)


def gnd(x, y):
    a(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+10}" stroke="{CGND}" stroke-width="2"/>')
    for i, w in enumerate((12, 8, 4)):
        a(f'<line x1="{x-w}" y1="{y+10+4*i}" x2="{x+w}" y2="{y+10+4*i}" stroke="{CGND}" stroke-width="2"/>')


def diode(x, y, horiz, ref, label_side=1):
    """Diode symbol pointing right (horiz) or down; band = cathode."""
    if horiz:
        a(f'<rect x="{x-14}" y="{y-9}" width="28" height="18" fill="#fff" stroke="none"/>')
        a(f'<polygon points="{x-9},{y-8} {x-9},{y+8} {x+7},{y}" fill="#222"/><line x1="{x+8}" y1="{y-8}" x2="{x+8}" y2="{y+8}" stroke="#222" stroke-width="2.5"/>')
        text(x, y - 13 if label_side > 0 else y + 22, ref, 10, "middle", bold=True)
    else:
        a(f'<rect x="{x-9}" y="{y-14}" width="18" height="28" fill="#fff" stroke="none"/>')
        a(f'<polygon points="{x-8},{y-9} {x+8},{y-9} {x},{y+7}" fill="#222"/><line x1="{x-8}" y1="{y+8}" x2="{x+8}" y2="{y+8}" stroke="#222" stroke-width="2.5"/>')
        text(x - 14, y + 4, ref, 10, "end", bold=True)


def resistor(x, y, ref):
    a(f'<rect x="{x-18}" y="{y-6}" width="36" height="12" fill="#f1dcb8" stroke="#222" stroke-width="1.3"/>')
    text(x, y - 11, ref, 10, "middle", bold=True)


a('<svg viewBox="0 0 1000 640" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">')

# ---- 5 V net: supply + up the left side, across the top, D2 to Zero 5V, D1 down to LED ring 5V
line([(120, 560), (40, 560), (40, 100), (390, 100), (390, PY(0)), (ZX0, PY(0))], C5V)
line([(390, 100), (960, 100), (960, 540), (930, 540)], C5V)
line([(40, 300), (90, 300)], C5V)
a(f'<circle cx="40" cy="300" r="4" fill="{C5V}"/><circle cx="390" cy="100" r="4" fill="{C5V}"/>')
diode(390, 124, False, "D2 1N5819")
diode(960, 320, False, "")
text(960, 300, "D1 1N4001", 10, "middle", bold=True)
text(225, 92, "+5 V from the outlet supply", 10.5, "middle", C5V, bold=True)

# ---- PN532 (left)
box(90, 140, 220, 390, "PN532 RFID reader", "mode switches set to SPI")
for nm, y, col in (("GND", PY(1), CGND), ("SCK", PY(3), CSPI), ("MISO", PY(4), CSPI),
                   ("MOSI", PY(6), CSPI), ("SS (NSS)", PY(7), CSPI)):
    pin(220, y, nm, -1)
    line([(220, y), (ZX0, y)], col)
pin(90, 300, "VCC", 1)
a(f'<circle cx="300" cy="{PY(1)}" r="4" fill="{CGND}"/>')
gnd(300, PY(1))

# ---- Zero
a(f'<rect x="{ZX0-20}" y="{PY(0)-28}" width="{ZX1-ZX0+40}" height="{PY(8)-PY(0)+56}" rx="8" fill="#dfe8f7" stroke="#2f5fb3" stroke-width="2"/>')
a(f'<rect x="{(ZX0+ZX1)/2-28}" y="{PY(0)-40}" width="56" height="18" rx="4" fill="#c8ccd2" stroke="#666"/>')
text((ZX0 + ZX1) / 2, PY(0) - 27, "USB-C", 9, "middle")
text((ZX0 + ZX1) / 2, PY(4) - 6, "ESP32-S3-Zero", 13, "middle", "#2f5fb3", bold=True)
text((ZX0 + ZX1) / 2, PY(4) + 10, "top view, chip side up", 9.5, "middle", "#2f5fb3")
text(ZX0 - 4, PY(8) + 44, "J1 (left header)", 9.5, "start", "#333")
text(ZX1 + 4, PY(8) + 44, "J2 (right header)", 9.5, "end", "#333")
used = {"5V", "GND", "GP1", "GP2", "GP4", "GP5", "GP6", "GP7", "GP8"}
for i, n in enumerate(J1):
    pin(ZX0, PY(i), n, 1)
    if n not in used:
        text(ZX0 - 6, PY(i) + 4, "n/c", 9, "end", "#999", italic=True)
for i, n in enumerate(J2):
    pin(ZX1, PY(i), n, -1)
    if n not in used:
        text(ZX1 + 6, PY(i) + 4, "n/c", 9, "start", "#999", italic=True)

# ---- LED data: GP6 under the Zero, through R1, to the ring
line([(ZX0, PY(8)), (412, PY(8)), (412, 500), (820, 500)], CDAT)
resistor(690, 500, "R1 220 Ω")
text(530, 492, "LED data", 10, "middle", CDAT, bold=True)

# ---- Pi USB-serial adapter (right middle)
box(820, 300, 930, 440, "Pi USB-serial adapter")
pin(820, PY(7), "TXD", 1)
pin(820, PY(8), "RXD", 1)
pin(820, 420, "GND", 1)
line([(ZX1, PY(7)), (820, PY(7))], CPI)
line([(ZX1, PY(8)), (820, PY(8))], CPI)
text(705, PY(7) - 6, "GP8 = RX  ←  TXD", 10, "middle", CPI, bold=True)
text(705, PY(8) + 15, "GP7 = TX  →  RXD", 10, "middle", CPI, bold=True)
line([(820, 420), (790, 420)], CGND)
gnd(790, 420)

# ---- LED ring (right bottom)
box(820, 470, 930, 580, "WS2812 LED ring", "not fitted yet: leads left free")
pin(820, 500, "DIN", 1)
pin(930, 540, "5V", -1)
pin(820, 560, "GND", 1)
line([(820, 560), (790, 560)], CGND)
gnd(790, 560)

# ---- outlet supply (left bottom)
box(120, 530, 240, 595, "5 V outlet supply", "1 A or more")
pin(120, 560, "+5 V", 1)
pin(240, 575, "GND", -1)
line([(240, 575), (270, 575)], CGND)
gnd(270, 575)

text(500, 625, "All ground symbols are one net: on the board they are joined by the underside ground runs.",
     10, "middle", "#444", italic=True)
a("</svg>")
SVG = "\n".join(o)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><title>BOS-1 ESP Wiring</title>
<style>
@page {{ size: Letter landscape; margin: 0.4in 0.45in; }}
body {{ font-family: Arial, Helvetica, sans-serif; color: #111; font-size: 9.5pt; margin: 0; }}
h1 {{ font-size: 15pt; margin: 0 0 2px; }}
.sub {{ color: #555; font-size: 9pt; margin-bottom: 2px; }}
svg {{ width: 100%; height: auto; max-height: 5.5in; }}
.two {{ display: grid; grid-template-columns: 1.25fr 1fr; gap: 16px; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8.5pt; }}
th, td {{ border: 1px solid #aaa; padding: 1px 5px; text-align: left; }}
th {{ background: #e8edf6; }}
ul {{ margin: 0; padding-left: 16px; font-size: 8.8pt; }} li {{ margin: 1px 0; }}
</style></head><body>
<h1>BOS-1 Order Station: ESP32-S3-Zero Wiring</h1>
<div class="sub">Pin-to-pin view of the same circuit as the BOS-1 wiring sheet and solder-side sheet. Firmware: order_station\\firmware\\main.py.</div>
{SVG}
<div class="two">
<table>
<tr><th>Zero pin</th><th>Connects to</th><th>Through</th></tr>
<tr><td>5V</td><td>Outlet supply +5 V</td><td>D2 1N5819 (band toward the Zero)</td></tr>
<tr><td>GND</td><td>Common ground</td><td></td></tr>
<tr><td>GP1</td><td>PN532 SCK</td><td></td></tr>
<tr><td>GP2</td><td>PN532 MISO</td><td></td></tr>
<tr><td>GP4</td><td>PN532 MOSI</td><td></td></tr>
<tr><td>GP5</td><td>PN532 SS (NSS)</td><td></td></tr>
<tr><td>GP6</td><td>LED ring DIN</td><td>R1 220 &Omega;</td></tr>
<tr><td>GP8 (RX)</td><td>Pi adapter TXD</td><td></td></tr>
<tr><td>GP7 (TX)</td><td>Pi adapter RXD</td><td></td></tr>
<tr><td>3V3, GP3, GP9 to GP13, TX, RX</td><td>Not connected</td><td></td></tr>
</table>
<ul>
<li>The supply +5 V feeds the PN532 VCC directly, the LED ring through D1 (band toward the ring) and the Zero through D2. The Zero powers nothing.</li>
<li>Pi adapter: 3.3 V logic; leave its 5 V and 3.3 V pins unconnected.</li>
<li>LED ring not fitted yet: tape or heat-shrink the three free LED lead ends (DIN, 5V, GND) so they cannot touch each other. The firmware runs without the ring; it only loses the status light.</li>
<li>PN532: 6 wires (SPI). The 4-wire cable supplied with it is for I2C. IRQ and RSTO not connected. Wire by the printed pin labels.</li>
<li>Serial lines cross: Zero RX to adapter TXD, Zero TX to adapter RXD. 9600 baud.</li>
<li>Nothing connects to the Zero 3V3 pin.</li>
</ul>
</div>
</body></html>"""

out = os.path.join(HERE, "BOS-1_esp_wiring.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print(out)
