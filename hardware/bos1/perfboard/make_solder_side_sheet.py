"""Printable solder-side (back) sheet for the BOS-1 prototype board, Letter, 1 page.
Board flipped over left to right, USB end still at the top. Mirror image of the top view in make_wiring_sheet.py.
Writes BOS-1_solder_side.html; PDF: msedge --headless --disable-gpu --no-pdf-header-footer
  --print-to-pdf=BOS-1_solder_side.pdf BOS-1_solder_side.html"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 40.0, 38.9
gx = lambda c: 3.49 + 2.54 * c
gy = lambda r: 5.87 + 2.54 * r

C5V, CGND, CSPI, CDAT, CPI, CLED5 = "#d0453a", "#4a4a4a", "#7b5cc9", "#d89a00", "#1b9a6a", "#e07b20"
# (step no, colour, run, description) same runs as make_perfboard.py
RUNS = [
    (1, C5V, [(0, 0), (0, 11), (8, 11)], "5 V rail: D2 anode, down column 0, across to D1 anode"),
    (2, C5V, [(2, 5), (0, 5)], "PN532 VCC lead to the 5 V rail"),
    (3, C5V, [(1, 9), (0, 9)], "Supply +5 V lead to the 5 V rail"),
    (4, C5V, [(3, 0), (4, 0)], "D2 cathode to J1 5V"),
    (5, CGND, [(2, 2), (3, 2), (3, 1), (4, 1)], "PN532 GND lead to J1 GND"),
    (6, CGND, [(4, 1), (7, 1), (7, 10)], "J1 GND across, then down column 7 to the ground bus"),
    (7, CGND, [(1, 10), (12, 10)], "Ground bus, row 10: supply GND to LED GND"),
    (8, CGND, [(12, 10), (13, 10), (13, 6), (12, 6)], "Ground up column 13 to Pi GND"),
    (9, CSPI, [(2, 3), (4, 3)], "SCK lead to J1 GP1"),
    (10, CSPI, [(2, 4), (4, 4)], "MISO lead to J1 GP2"),
    (11, CSPI, [(2, 6), (4, 6)], "MOSI lead to J1 GP4"),
    (12, CSPI, [(2, 7), (4, 7)], "SS lead to J1 GP5"),
    (13, CDAT, [(4, 8), (4, 9), (5, 9)], "J1 GP6 to R1"),
    (14, CDAT, [(8, 9), (12, 9)], "R1 to LED DIN lead"),
    (15, CLED5, [(11, 11), (12, 11)], "D1 cathode to LED 5V lead"),
    (16, CPI, [(10, 7), (12, 7)], "J2 GP8 (RX) to Pi TXD lead"),
    (17, CPI, [(10, 8), (12, 8)], "J2 GP7 (TX) to Pi RXD lead"),
]
LEADS = {(2, 2): "PN532 GND", (2, 3): "PN532 SCK", (2, 4): "PN532 MISO", (2, 5): "PN532 VCC",
         (2, 6): "PN532 MOSI", (2, 7): "PN532 SS", (1, 9): "Supply +5 V", (1, 10): "Supply GND",
         (12, 6): "Pi GND", (12, 7): "Pi TXD", (12, 8): "Pi RXD", (12, 9): "LED DIN", (12, 10): "LED GND",
         (12, 11): "LED 5V"}
J1 = ["5V", "GND", "3V3", "GP1", "GP2", "GP3", "GP4", "GP5", "GP6"]
J2 = ["TX", "RX", "GP13", "GP12", "GP11", "GP10", "GP9", "GP8", "GP7"]
PARTS = [((0, 0), (3, 0), "D2"), ((5, 9), (8, 9), "R1"), ((8, 11), (11, 11), "D1")]
TAGS = {1: (0, 3.5), 3: (0.5, 8.45), 6: (7, 4.5), 7: (9.5, 10), 8: (13, 9.5), 15: (11.5, 11.55)}     # run number tag positions (col, row)


def board_svg(S, ML, MR, MT, MB, labels=True, size_mm=False):
    X = lambda c: ML + (W - gx(c)) * S          # mirrored: board flipped left to right
    Y = lambda r: MT + gy(r) * S
    VW, VH = ML + W * S + MR, MT + H * S + MB
    o = []
    a = o.append
    dims = f'width="{VW/S:.2f}mm" height="{VH/S:.2f}mm" ' if size_mm else ""
    a(f'<svg {dims}viewBox="0 0 {VW:.1f} {VH:.1f}" xmlns="http://www.w3.org/2000/svg" '
      'font-family="Arial, Helvetica, sans-serif">')
    a(f'<rect x="{ML}" y="{MT}" width="{W*S:.1f}" height="{H*S:.1f}" rx="{0.4*S:.1f}" '
      f'fill="{"#f4efe4" if labels else "none"}" stroke="#555" stroke-width="{1.5 if labels else 1}"/>')
    if labels:
        for c in range(14):
            a(f'<text x="{X(c):.1f}" y="{MT-6}" font-size="9" fill="#8a8a8a" text-anchor="middle">{c}</text>')
        for r in range(13):
            a(f'<text x="{ML+1.3*S:.1f}" y="{Y(r)+3:.1f}" font-size="8" fill="#8a8a8a" text-anchor="middle">{r}</text>')
    for c in range(14):
        for r in range(13):
            if (c, r) in ((0, 12), (13, 12)):
                continue
            a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{0.75*S:.2f}" fill="{"#e6c88a" if labels else "none"}" '
              f'stroke="#a88a4a" stroke-width="{0.6 if labels else 0.5}"/>')
            if labels:
                a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{0.3*S:.2f}" fill="#fff" stroke="#999" stroke-width="0.3"/>')
    for x, y in ((2.0, 2.0), (W - 2.0, 2.0), (gx(0), gy(12)), (gx(13), gy(12))):
        a(f'<circle cx="{ML+(W-x)*S:.1f}" cy="{MT+y*S:.1f}" r="{1.0*S:.1f}" fill="#ddd" stroke="#666" stroke-width="0.6"/>')
    if labels:   # top-side parts seen through the board
        for col, names in ((4, J1), (10, J2)):
            a(f'<rect x="{X(col)-1.27*S:.1f}" y="{Y(0)-1.27*S:.1f}" width="{2.54*S:.1f}" height="{9*2.54*S:.1f}" '
              'fill="none" stroke="#2b2b2e" stroke-width="1" stroke-dasharray="3,3" rx="2"/>')
            for r, n in enumerate(names):
                if col == 4:     # J1 is on the right half now; names to its left (inboard, clear of the PN532 runs)
                    tx, anc = X(col) - (1.27 * S + 3), "end"
                else:
                    tx, anc = X(col) + (1.27 * S + 3), "start"
                a(f'<text x="{tx:.1f}" y="{Y(r)+3.3:.1f}" font-size="8.5" font-weight="bold" fill="#1f3d7a" '
                  f'text-anchor="{anc}">{n}</text>')
            a(f'<text x="{X(col):.1f}" y="{Y(-0.85):.1f}" font-size="10" font-weight="bold" fill="#333" '
              f'text-anchor="middle">{"J1" if col == 4 else "J2"}</text>')
        for (c0, r0), (c1, _), ref in PARTS:
            x0, x1, y = X(c0), X(c1), Y(r0)
            a(f'<rect x="{min(x0,x1)+0.6*S:.1f}" y="{y-1.1*S:.1f}" width="{abs(x1-x0)-1.2*S:.1f}" height="{2.2*S:.1f}" '
              'fill="none" stroke="#777" stroke-width="0.9" stroke-dasharray="3,3" rx="4"/>')
            dy = -1.5 * S if ref != "D1" else 2.4 * S
            a(f'<text x="{(x0+x1)/2:.1f}" y="{y+dy:.1f}" font-size="9" fill="#555" text-anchor="middle">{ref}</text>')
    sw = 0.9 * S if labels else 0.8 * S
    for n, col, run, _ in RUNS:
        pts = " ".join(f"{X(c):.1f},{Y(r):.1f}" for c, r in run)
        a(f'<polyline points="{pts}" fill="none" stroke="{col if labels else "#000"}" stroke-width="{sw:.2f}" '
          'stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.9"/>')
    pads = {(4, r) for r in range(9)} | {(10, r) for r in range(9)} | set(LEADS)
    for p0, p1, _ in PARTS:
        pads |= {p0, p1}
    for c, r in pads:
        a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{0.55*S:.2f}" fill="{"#c9a43a" if labels else "#000"}" '
          'stroke="#6b5414" stroke-width="0.5"/>')
    if labels:
        for n, col, run, _ in RUNS:
            if n in TAGS:
                mx, my = X(TAGS[n][0]), Y(TAGS[n][1])
            else:
                (c0, r0), (c1, r1) = run[0], run[1]
                mx, my = (X(c0) + X(c1)) / 2, (Y(r0) + Y(r1)) / 2
            a(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="8" fill="#fff" stroke="{col}" stroke-width="1.6"/>')
            a(f'<text x="{mx:.1f}" y="{my+3.4:.1f}" font-size="9.5" font-weight="bold" fill="#111" '
              f'text-anchor="middle">{n}</text>')
        for (c, r), lab in LEADS.items():
            right = c <= 2          # PN532 and supply leads are on the right after the flip
            xe = ML + W * S + 14 if right else ML - 22
            a(f'<line x1="{X(c):.1f}" y1="{Y(r):.1f}" x2="{xe:.1f}" y2="{Y(r):.1f}" stroke="#111" stroke-width="1"/>')
            a(f'<circle cx="{X(c):.1f}" cy="{Y(r):.1f}" r="{1.05*S:.1f}" fill="none" stroke="#111" stroke-width="1.6"/>')
            a(f'<text x="{xe + (4 if right else -4):.1f}" y="{Y(r)+4:.1f}" font-size="11" fill="#111" '
              f'text-anchor="{"start" if right else "end"}">{lab}</text>')
        a(f'<text x="{ML+W*S/2:.1f}" y="{MT-20:.1f}" font-size="11" fill="#333" text-anchor="middle" '
          'font-weight="bold">USB-C END (top of board)</text>')
        a(f'<text x="{ML+W*S/2:.1f}" y="{MT+H*S+18:.1f}" font-size="10" fill="#666" text-anchor="middle">Cut edge</text>')
    a("</svg>")
    return "\n".join(o)


BIG = board_svg(10.5, 120, 120, 40, 26)
ACTUAL = board_svg(10.0, 0, 0, 0, 0, labels=False, size_mm=True)
rows = "".join(f'<tr><td><span class="sw" style="background:{c}"></span>{n}</td><td>'
               + " &rarr; ".join(f"{cc},{rr}" for cc, rr in run) + f"</td><td>{d}</td><td>&#9744;</td></tr>"
               for n, c, run, d in RUNS)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><title>BOS-1 Solder Side</title>
<style>
@page {{ size: Letter; margin: 0.4in 0.45in; }}
body {{ font-family: Arial, Helvetica, sans-serif; color: #111; font-size: 9.5pt; margin: 0; }}
h1 {{ font-size: 15pt; margin: 0 0 2px; }}
h2 {{ font-size: 11pt; margin: 8px 0 4px; border-bottom: 1.5px solid #1f3d7a; padding-bottom: 2px; color: #1f3d7a; }}
.sub {{ color: #555; font-size: 9pt; margin-bottom: 4px; }}
.big {{ text-align: center; }}
.big svg {{ width: 74%; height: auto; }}
.row {{ display: grid; grid-template-columns: 1.6in 1fr; gap: 14px; align-items: start; }}
.actual {{ text-align: center; font-size: 8pt; color: #444; padding-top: 22px; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8.3pt; }}
th, td {{ border: 1px solid #aaa; padding: 1px 5px; text-align: left; }}
th {{ background: #e8edf6; }}
td:last-child {{ width: 12px; text-align: center; }}
.sw {{ display: inline-block; width: 10px; height: 10px; margin-right: 5px; vertical-align: -1px; border-radius: 2px; }}
ol {{ margin: 2px 0; padding-left: 18px; }} li {{ margin: 1px 0; }}
</style></head><body>
<h1>BOS-1 Order Station Board: Solder Side</h1>
<div class="sub">Board flipped over left to right; the USB-C end stays at the top. This is the mirror image of the wiring sheet
top view, so the PN532 leads are now on the <b>right</b> and J1 is on the right half. Hole numbers (column, row) match the
wiring sheet. <b>Solid lines:</b> bare runs. <b>Gold pads:</b> solder these. <b>Black rings:</b> external lead holes.
<b>Dashed outlines:</b> parts on the other side.</div>
<div class="big">{BIG}</div>
<div class="row">
<div class="actual">{ACTUAL}<br>Actual size, 40 x 38.9 mm.<br>Print at 100% (no "fit to page")<br>and check with a ruler.</div>
<div>
<h2>Run order (tick each as done)</h2>
<table><tr><th>Run</th><th>Holes (col,row)</th><th>Connects</th><th>&#10003;</th></tr>{rows}</table>
</div></div>
<h2>Method</h2>
<ol>
<li>Solder the top-side parts first (J1, J2, D1, D2, R1). Leave the diode and resistor legs long, bend them flat along their own run, solder, then trim: the leg becomes that run.</li>
<li>All other runs: bare tinned solid wire (22 AWG, or legs clipped from the parts) laid flat on the pads, bent at corners with pliers, soldered at every pad it crosses, then trimmed.</li>
<li>Runs 3, 4 and 15 join neighbouring pads and can be a solder bridge. Use wire for anything longer.</li>
<li>External leads last: strip 3 mm, push through from the parts side, solder, trim flush.</li>
<li>Run 6 (column 7) passes the hole between the R1 legs at row 9; keep it on its own pads only. No runs cross.</li>
<li>Finish with "Checks before power" on the wiring sheet.</li>
</ol>
</body></html>"""

out = os.path.join(HERE, "BOS-1_solder_side.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)
print(out)
