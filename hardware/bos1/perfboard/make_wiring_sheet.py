"""Printable wiring sheet for the BOS-1 prototype board (Letter, 2 pages).
Top view with the underside solder runs dashed, connection tables, parts, checks.
Writes BOS-1_wiring_sheet.html; print it to PDF with Edge (see bottom of file)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 40.0, 38.9
S = 11.0                       # px per mm
ML, MR, MT, MB = 175, 215, 60, 46
VW, VH = ML + W * S + MR, MT + H * S + MB
gx = lambda c: 3.49 + 2.54 * c
gy = lambda r: 5.87 + 2.54 * r
X = lambda c: ML + gx(c) * S
Y = lambda r: MT + gy(r) * S

C5V, CGND, CSPI, CDAT, CPI, CLED5 = "#d0453a", "#4a4a4a", "#7b5cc9", "#d89a00", "#1b9a6a", "#e07b20"
WIRES = [  # (colour, run) underside solder runs, same as make_perfboard.py
    (C5V, [(0, 0), (0, 11), (8, 11)]), (C5V, [(2, 5), (0, 5)]), (C5V, [(1, 9), (0, 9)]),
    (C5V, [(3, 0), (4, 0)]),
    (CGND, [(2, 2), (3, 2), (3, 1), (4, 1)]), (CGND, [(4, 1), (7, 1), (7, 10)]),
    (CGND, [(1, 10), (12, 10)]), (CGND, [(12, 10), (13, 10), (13, 6), (12, 6)]),
    (CSPI, [(2, 3), (4, 3)]), (CSPI, [(2, 4), (4, 4)]), (CSPI, [(2, 6), (4, 6)]), (CSPI, [(2, 7), (4, 7)]),
    (CDAT, [(4, 8), (4, 9), (5, 9)]), (CDAT, [(8, 9), (12, 9)]),
    (CLED5, [(11, 11), (12, 11)]),
    (CPI, [(10, 7), (12, 7)]), (CPI, [(10, 8), (12, 8)]),
]
LEFT = [((2, 2), "PN532 GND"), ((2, 3), "PN532 SCK"), ((2, 4), "PN532 MISO"), ((2, 5), "PN532 VCC (5 V)"),
        ((2, 6), "PN532 MOSI"), ((2, 7), "PN532 SS (NSS)"), ((1, 9), "Outlet supply +5 V"),
        ((1, 10), "Outlet supply GND")]
RIGHT = [((12, 6), "Pi adapter GND"), ((12, 7), "Pi adapter TXD"), ((12, 8), "Pi adapter RXD"),
         ((12, 9), "LED ring DIN"), ((12, 10), "LED ring GND"), ((12, 11), "LED ring 5V")]
J1 = ["5V", "GND", "3V3", "GP1", "GP2", "GP3", "GP4", "GP5", "GP6"]
J2 = ["TX", "RX", "GP13", "GP12", "GP11", "GP10", "GP9", "GP8", "GP7"]

o = []
a = o.append
a(f'<svg viewBox="0 0 {VW:.0f} {VH:.0f}" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">')
# board
a(f'<rect x="{ML}" y="{MT}" width="{W*S}" height="{H*S}" rx="4" fill="#eef4ea" stroke="#5d7a55" stroke-width="1.5"/>')
# column and row numbers
for c in range(14):
    a(f'<text x="{X(c):.1f}" y="{MT-6}" font-size="9" fill="#8a8a8a" text-anchor="middle">{c}</text>')
for r in range(13):
    a(f'<text x="{ML+W*S+7:.1f}" y="{Y(r)+3:.1f}" font-size="9" fill="#8a8a8a">{r}</text>')
# holes
for c in range(14):
    for r in range(13):
        if (c, r) in ((0, 12), (13, 12)):
            continue
        a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{0.55*S:.1f}" fill="#fff" stroke="#b5bfb2" stroke-width="0.8"/>')
for x, y in ((2.0, 2.0), (W - 2.0, 2.0), (gx(0), gy(12)), (gx(13), gy(12))):
    a(f'<circle cx="{ML+x*S:.1f}" cy="{MT+y*S:.1f}" r="{1.0*S:.1f}" fill="#d9d9d9" stroke="#666" stroke-width="1"/>')
a(f'<text x="{ML+W*S/2:.1f}" y="{MT+H*S+16:.1f}" font-size="10" fill="#666" text-anchor="middle">'
  'Cut edge (board cut through hole row 13). Bottom corner holes: drill out to 2 mm for the box screws.</text>')
# underside runs, dashed
for col, run in WIRES:
    pts = " ".join(f"{X(c):.1f},{Y(r):.1f}" for c, r in run)
    a(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.2" stroke-dasharray="7,4" '
      'stroke-linecap="round" stroke-linejoin="round"/>')
# sockets J1, J2 and pin names
for col, names, side in ((4, J1, 1), (10, J2, -1)):
    a(f'<rect x="{X(col)-1.27*S:.1f}" y="{Y(0)-1.27*S:.1f}" width="{2.54*S:.1f}" height="{9*2.54*S:.1f}" '
      'fill="#2b2b2e" fill-opacity="0.82" rx="2"/>')
    for r, n in enumerate(names):
        a(f'<circle cx="{X(col):.1f}" cy="{Y(r):.1f}" r="3.2" fill="#c9a43a"/>')
        tx = X(col) + side * (1.27 * S + 4)
        a(f'<text x="{tx:.1f}" y="{Y(r)+3.5:.1f}" font-size="10" font-weight="bold" fill="#1f3d7a" '
          f'text-anchor="{"start" if side > 0 else "end"}">{n}</text>')
a(f'<text x="{X(4):.1f}" y="{Y(8)+2.2*S:.1f}" font-size="9.5" fill="#333" text-anchor="middle">J1</text>')
a(f'<text x="{X(10):.1f}" y="{Y(8)+2.2*S:.1f}" font-size="9.5" fill="#333" text-anchor="middle">J2</text>')
# Zero outline (plugs into J1/J2) and USB-C
zx0, zx1 = X(7) - 9 * S, X(7) + 9 * S
zy0, zy1 = Y(0) - 2.6 * S, Y(8) + 2.0 * S
a(f'<rect x="{zx0:.1f}" y="{zy0:.1f}" width="{zx1-zx0:.1f}" height="{zy1-zy0:.1f}" rx="5" fill="none" '
  'stroke="#2f5fb3" stroke-width="1.4" stroke-dasharray="2,3"/>')
a(f'<rect x="{X(7)-4.5*S:.1f}" y="{zy0-1.2*S:.1f}" width="{9*S:.1f}" height="{3.0*S:.1f}" rx="3" '
  'fill="#c8ccd2" stroke="#666" stroke-width="1"/>')
a(f'<text x="{X(7):.1f}" y="{zy0+0.75*S:.1f}" font-size="9" fill="#222" text-anchor="middle">USB-C</text>')
a(f'<text x="{X(7):.1f}" y="{Y(4.5)+4:.1f}" font-size="9" fill="#2f5fb3" text-anchor="middle">ESP32-S3-Zero</text>')
a(f'<text x="{X(7):.1f}" y="{Y(5.0)+4:.1f}" font-size="8" fill="#2f5fb3" text-anchor="middle">chip side up</text>')


def axial(c0, c1, r, body, label, band_right, lab_dy):
    x0, x1, y = X(c0), X(c1), Y(r)
    a(f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="#9a9a9a" stroke-width="1.6"/>')
    bl, br = x0 + 0.24 * (x1 - x0), x1 - 0.24 * (x1 - x0)
    a(f'<rect x="{bl:.1f}" y="{y-1.3*S:.1f}" width="{br-bl:.1f}" height="{2.6*S:.1f}" rx="5" fill="{body}" '
      'fill-opacity="0.88" stroke="#222" stroke-width="0.8"/>')
    if band_right is not None:
        bx = br - 0.22 * S * 4 if band_right else bl
        a(f'<rect x="{bx:.1f}" y="{y-1.3*S:.1f}" width="{0.22*S*4:.1f}" height="{2.6*S:.1f}" fill="#d8d8d8"/>')
    for x in (x0, x1):
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#c9a43a"/>')
    a(f'<text x="{(x0+x1)/2:.1f}" y="{y+lab_dy:.1f}" font-size="9.5" font-weight="bold" fill="#222" '
      f'text-anchor="middle">{label}</text>')


axial(0, 3, 0, "#2a2a2a", "D2 1N5819", True, -1.7 * S)
axial(5, 8, 9, "#d9b27c", "R1 220 Ω", None, -1.6 * S)
axial(8, 11, 11, "#2a2a2a", "D1 1N4001", True, 2.4 * S)

# lead holes and external labels
for (c, r), lab in LEFT:
    a(f'<line x1="{X(c):.1f}" y1="{Y(r):.1f}" x2="{ML-10:.1f}" y2="{Y(r):.1f}" stroke="#111" stroke-width="1.1"/>')
    a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{1.1*S:.1f}" fill="none" stroke="#111" stroke-width="1.6"/>')
    a(f'<text x="{ML-14:.1f}" y="{Y(r)+4:.1f}" font-size="11" fill="#111" text-anchor="end">{lab}</text>')
for (c, r), lab in RIGHT:
    a(f'<line x1="{X(c):.1f}" y1="{Y(r):.1f}" x2="{ML+W*S+22:.1f}" y2="{Y(r):.1f}" stroke="#111" stroke-width="1.1"/>')
    a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{1.1*S:.1f}" fill="none" stroke="#111" stroke-width="1.6"/>')
    a(f'<text x="{ML+W*S+26:.1f}" y="{Y(r)+4:.1f}" font-size="11" fill="#111">{lab}</text>')
a(f'<text x="{ML-14:.1f}" y="{Y(1)+2:.1f}" font-size="10" fill="#666" text-anchor="end" font-style="italic">to PN532 reader</text>')
a(f'<text x="{ML+W*S+26:.1f}" y="{Y(5)+2:.1f}" font-size="10" fill="#666" font-style="italic">to Pi and LED ring</text>')
a("</svg>")
SVG = "\n".join(o)

LEG = [(C5V, "5 V rail (from the outlet supply)"), (CGND, "Ground"), (CSPI, "PN532 SPI: GP1, GP2, GP4, GP5"),
       (CDAT, "LED data: GP6, through R1"), (CLED5, "LED 5 V, after D1"), (CPI, "Pi serial: GP8 (RX), GP7 (TX)")]
legend = "".join(f'<div class="li"><svg width="34" height="10"><line x1="1" y1="5" x2="33" y2="5" stroke="{c}" '
                 f'stroke-width="3.2" stroke-dasharray="7,4"/></svg>{t}</div>' for c, t in LEG)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><title>BOS-1 Wiring Sheet</title>
<style>
@page {{ size: Letter; margin: 0.45in 0.5in; }}
body {{ font-family: Arial, Helvetica, sans-serif; color: #111; font-size: 10.5pt; margin: 0; }}
h1 {{ font-size: 16pt; margin: 0 0 2px; }}
h2 {{ font-size: 11.5pt; margin: 12px 0 5px; border-bottom: 1.5px solid #1f3d7a; padding-bottom: 2px; color: #1f3d7a; }}
.sub {{ color: #555; font-size: 9.5pt; margin-bottom: 6px; }}
.legend {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3px 14px; font-size: 9pt; margin: 4px 0 6px; }}
.li {{ display: flex; align-items: center; gap: 6px; }}
.key {{ font-size: 9pt; color: #333; margin: 2px 0 6px; }}
ol, ul {{ margin: 3px 0; padding-left: 20px; }} li {{ margin: 2px 0; }}
table {{ border-collapse: collapse; width: 100%; font-size: 9pt; }}
th, td {{ border: 1px solid #aaa; padding: 2px 5px; text-align: left; vertical-align: top; }}
th {{ background: #e8edf6; }}
.page {{ page-break-after: always; }}
.two {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
.imgs {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; text-align: center; font-size: 8.5pt; color: #444; }}
.imgs img {{ height: 2.15in; max-width: 100%; border: 1px solid #ccc; }}
.keep {{ break-inside: avoid; }}
.chk td:first-child {{ width: 14px; }}
</style></head><body>
<div class="page">
<h1>BOS-1 Order Station Board: Wiring</h1>
<div class="sub">Prototype board 40 x 38.9 mm (4 x 6 cm board cut through hole row 13). Firmware: order_station\\firmware\\main.py. Sheet date 2026-11-26.</div>
{SVG}
<div class="key"><b>View:</b> from the top (parts side), USB end at the top. <b>Solid:</b> parts and sockets on top of the board.
<b>Dashed:</b> bare solder runs on the underside, seen through the board. <b>Black rings:</b> holes where the external wires are soldered.
Hole positions are given as column, row (grey numbers).</div>
<div class="legend">{legend}</div>
<h2>Build notes</h2>
<ol>
<li><b>D1 and D2:</b> the band (cathode) goes to the right-hand end as drawn: D2 band next to J1, D1 band next to the LED 5V lead.</li>
<li><b>R1:</b> 220 &Omega; (330 &Omega; in the original design; either works). Not directional.</li>
<li><b>Underside runs:</b> make each dashed run with a solder trail or tinned wire between holes. No two runs cross. The ground run in column 7 passes an empty hole under R1 and does not touch R1's leads.</li>
<li><b>Power:</b> the outlet 5 V supply feeds the PN532, the LED ring (through D1) and the Zero (through D2) in parallel. The Zero does not power anything. Nothing connects to 3V3. Supply rating 1 A or more.</li>
<li><b>Zero:</b> header pins soldered to the Zero, long ends down into J1 and J2, chip side up, USB-C to the top.</li>
</ol>
</div>

<h2>External connections</h2>
<table>
<tr><th>Lead hole (col, row)</th><th>Wire to</th><th>Board net</th><th>Zero pin</th></tr>
<tr><td>2, 2</td><td>PN532 GND</td><td>Ground</td><td>GND</td></tr>
<tr><td>2, 3</td><td>PN532 SCK</td><td>SCK</td><td>GP1</td></tr>
<tr><td>2, 4</td><td>PN532 MISO</td><td>MISO</td><td>GP2</td></tr>
<tr><td>2, 5</td><td>PN532 VCC</td><td>5 V rail</td><td>None</td></tr>
<tr><td>2, 6</td><td>PN532 MOSI</td><td>MOSI</td><td>GP4</td></tr>
<tr><td>2, 7</td><td>PN532 SS (NSS)</td><td>SS</td><td>GP5</td></tr>
<tr><td>1, 9</td><td>Outlet supply +5 V</td><td>5 V rail</td><td>5V, through D2</td></tr>
<tr><td>1, 10</td><td>Outlet supply GND</td><td>Ground</td><td>GND</td></tr>
<tr><td>12, 6</td><td>Pi USB-serial adapter GND</td><td>Ground</td><td>GND</td></tr>
<tr><td>12, 7</td><td>Pi USB-serial adapter TXD</td><td>Station RX</td><td>GP8</td></tr>
<tr><td>12, 8</td><td>Pi USB-serial adapter RXD</td><td>Station TX</td><td>GP7</td></tr>
<tr><td>12, 9</td><td>LED ring DIN</td><td>LED data</td><td>GP6, through R1</td></tr>
<tr><td>12, 10</td><td>LED ring GND</td><td>Ground</td><td>GND</td></tr>
<tr><td>12, 11</td><td>LED ring 5V</td><td>LED 5 V</td><td>None (5 V rail through D1)</td></tr>
</table>

<div class="two">
<div>
<h2>Parts</h2>
<table>
<tr><th>Ref</th><th>Part</th></tr>
<tr><td>J1, J2</td><td>1 x 9 female socket, 2.54 mm (cut from strip)</td></tr>
<tr><td>U1</td><td>Waveshare ESP32-S3-Zero, header pins soldered</td></tr>
<tr><td>D1</td><td>1N4001</td></tr>
<tr><td>D2</td><td>1N5819</td></tr>
<tr><td>R1</td><td>220 &Omega;</td></tr>
<tr><td>Leads</td><td>Hookup wire, 22 to 24 AWG, 14 leads</td></tr>
<tr><td>Runs</td><td>Solder trails or tinned wire</td></tr>
</table>
</div>
<div>
<h2>PN532 and Pi adapter</h2>
<ul>
<li>PN532 uses <b>6 wires</b> (SPI). The 4-wire cable supplied with it is for I2C; add 2 wires or solder wire to the SPI header.</li>
<li>PN532 mode switches set to <b>SPI</b>. Common red V3 board: switch 1 OFF, switch 2 ON. Confirm against the table printed on the board.</li>
<li>PN532 IRQ and RSTO: not connected. Wire by the printed pin labels, not pin position.</li>
<li>Pi adapter: 3.3 V logic. Do not connect its 5 V or 3.3 V pin. 9600 baud, cable 5 m or less.</li>
</ul>
</div>
</div>

<h2>Checks before power</h2>
<table class="chk">
<tr><td>&#9744;</td><td>D1 and D2 bands on the right-hand end as drawn.</td></tr>
<tr><td>&#9744;</td><td>Continuity meter, Zero removed: 5 V rail to ground is open (no beep).</td></tr>
<tr><td>&#9744;</td><td>Each lead hole is open to the lead holes next to it, except the ground leads to each other.</td></tr>
<tr><td>&#9744;</td><td>Each SPI lead beeps to its J1 socket pin (GP1, GP2, GP4, GP5); DIN beeps to R1; RX/TX leads beep to J2 GP8/GP7.</td></tr>
<tr><td>&#9744;</td><td>Supply on, Zero removed: 5 V at the PN532 VCC lead; slightly under 5 V at J1 row 0 (after D2).</td></tr>
<tr><td>&#9744;</td><td>Supply off, fit the Zero chip side up with USB-C at the top, then power up.</td></tr>
</table>

<div class="keep"><h2>Reference renders</h2>
<div class="imgs">
<div><img src="perf_top.png"><br>Parts side</div>
<div><img src="perf_bottom.png"><br>Solder side, as seen with the board flipped over (mirror image of the top view)</div>
</div></div>
</body></html>"""

out = os.path.join(HERE, "BOS-1_wiring_sheet.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print(out)
# PDF: msedge --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=BOS-1_wiring_sheet.pdf BOS-1_wiring_sheet.html
