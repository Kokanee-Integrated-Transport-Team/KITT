"""
Build beer_elevator_ctrl.kicad_pcb from the SKiDL netlist using KiCad's own pcbnew module.

Run with KiCad's Python (not the system Python):
  "C:/Users/riley/AppData/Local/Programs/KiCad/10.0/bin/python.exe" gen_pcb.py

Parts in placement.PLACEMENT go where listed. Every other part is placed next to the
part it connects to (first free spot on a spiral search), avoiding courtyards,
mounting holes and the antenna keep-out. Output is a starting placement for review,
not a routed board.
"""
import math
import os
import re
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
FPDIR = r"C:/Users/riley/AppData/Local/Programs/KiCad/10.0/share/kicad/footprints"
NETLIST = os.path.join(HERE, "board.net")
OUT = os.path.join(HERE, "board_placed.kicad_pcb")

W, H = 100.0, 40.0
OX, OY = 100.0, 100.0           # board top-left in KiCad page coordinates, mm
GAP = 0.3                       # courtyard-to-courtyard clearance, mm
POWER = {"GND", "+3V3", "V24", "V24F", "VIN", "VM", "+5V", "ZERO_5V", "Z5A", "VISO", "GND_ISO"}

sys.path.insert(0, HERE)
from placement import HOLES, KEEPOUT, PLACEMENT, COPPER_KEEPOUT, UNDER_ZERO, TALL_PREFIXES, ISO_RECT  # noqa: E402
try:
    from placement import ANCHOR_NETS  # net name -> (x, y): fixed anchor for parts on it
except ImportError:
    ANCHOR_NETS = {}


def mm(v):
    return pcbnew.FromMM(v)


def pt(x, y):
    return pcbnew.VECTOR2I(mm(OX + x), mm(OY + y))


# ---------------------------------------------------------------- netlist parse
def tokenize(s):
    return re.findall(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()]+', s)


def parse(tokens):
    stack, cur = [], []
    for t in tokens:
        if t == "(":
            stack.append(cur)
            cur = []
        elif t == ")":
            done = cur
            cur = stack.pop()
            cur.append(done)
        else:
            cur.append(t[1:-1] if t.startswith('"') else t)
    return cur[0]


def find(node, key):
    return [c for c in node if isinstance(c, list) and c and c[0] == key]


def val(node, key):
    f = find(node, key)
    return f[0][1] if f and len(f[0]) > 1 else ""


tree = parse(tokenize(open(NETLIST, encoding="utf-8").read()))
comps = [(val(c, "ref"), val(c, "value"), val(c, "footprint")) for c in find(find(tree, "components")[0], "comp")]
pad_net = {}
for n in find(find(tree, "nets")[0], "net"):
    name = val(n, "name")
    for node in find(n, "node"):
        pad_net[(val(node, "ref"), val(node, "pin"))] = name

# ---------------------------------------------------------------- board
board = pcbnew.BOARD()
board.SetCopperLayerCount(2)
nets = {}
for name in sorted(set(pad_net.values())):
    ni = pcbnew.NETINFO_ITEM(board, name)
    board.Add(ni)
    nets[name] = ni


def edge(shape, **kw):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(shape)
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.1))
    if shape == pcbnew.SHAPE_T_SEGMENT:
        s.SetStart(pt(*kw["a"]))
        s.SetEnd(pt(*kw["b"]))
    else:
        s.SetCenter(pt(*kw["c"]))
        s.SetStart(pt(*kw["s"]))
        s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(90, pcbnew.DEGREES_T), True)
    board.Add(s)


r = 2.0
for a, b in (((r, 0), (W - r, 0)), ((W, r), (W, H - r)), ((W - r, H), (r, H)), ((0, H - r), (0, r))):
    edge(pcbnew.SHAPE_T_SEGMENT, a=a, b=b)
for c, s in (((W - r, r), (W - r, 0)), ((W - r, H - r), (W, H - r)), ((r, H - r), (r, H)), ((r, r), (0, r))):
    edge(pcbnew.SHAPE_T_ARC, c=c, s=s)


def load(fpid):
    lib, name = fpid.split(":", 1)
    libdir = os.path.join(HERE, lib + ".pretty") if lib == "beer" else os.path.join(FPDIR, lib + ".pretty")
    fp = pcbnew.FootprintLoad(libdir, name)
    if fp is None:
        raise SystemExit(f"footprint not found: {fpid}")
    return fp


def rect(fp):
    """Footprint keep area in board-local mm: courtyard, or module body for U2."""
    fp.BuildCourtyardCaches()
    cy = fp.GetCourtyard(pcbnew.F_CrtYd)
    bb = cy.BBox() if cy.OutlineCount() else fp.GetBoundingBox(False)
    return (pcbnew.ToMM(bb.GetX()) - OX, pcbnew.ToMM(bb.GetY()) - OY,
            pcbnew.ToMM(bb.GetX() + bb.GetWidth()) - OX, pcbnew.ToMM(bb.GetY() + bb.GetHeight()) - OY)


def overlaps(a, b, gap=GAP):
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


fps = {}
for ref, value, fpid in comps:
    fp = load(fpid)
    fp.SetReference(ref)
    fp.SetValue(value)
    board.Add(fp)
    for pad in fp.Pads():
        net = pad_net.get((ref, pad.GetNumber()))
        if net:
            pad.SetNet(nets[net])
    fps[ref] = fp

for fp in fps.values():
    for pad in list(fp.Pads()):
        if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH and pcbnew.ToMM(pad.GetDrillSize().x) < 0.3:
            fp.Remove(pad)

occupied = []
for (hx, hy) in HOLES:
    occupied.append((hx - 3.2, hy - 3.2, hx + 3.2, hy + 3.2))
occupied += KEEPOUT

for i, (hx, hy) in enumerate(HOLES, start=1):
    fps[f"H{i}"].SetPosition(pt(hx, hy))

placed = set(f"H{i}" for i in range(1, len(HOLES) + 1))
for ref, (x, y, rot, side) in PLACEMENT.items():
    fp = fps[ref]
    fp.SetPosition(pt(x, y))
    fp.SetOrientationDegrees(rot)
    occupied.append(rect(fp))
    placed.add(ref)


def anchor(ref):
    """Position of the nearest connected pad on an already placed part (signal nets first)."""
    fp = fps[ref]
    mine = {p.GetNetname() for p in fp.Pads() if p.GetNetname()}
    for name, pt in ANCHOR_NETS.items():          # first listed net wins
        if name in mine:
            return pt
    for pool in (mine - POWER, mine):
        pts = []
        for other in placed:
            if other.startswith("H"):
                continue
            for p in fps[other].Pads():
                if p.GetNetname() in pool:
                    q = p.GetPosition()
                    pts.append((pcbnew.ToMM(q.x) - OX, pcbnew.ToMM(q.y) - OY))
        if pts:
            return pts[0] if len(pts) == 1 else (sum(a for a, _ in pts) / len(pts), sum(b for _, b in pts) / len(pts))
    return None


def try_place(ref, cx, cy):
    fp = fps[ref]
    for radius in [i * 0.5 for i in range(0, 120)]:
        steps = max(1, int(2 * math.pi * radius / 0.5))
        for k in range(steps):
            ang = 2 * math.pi * k / steps
            x, y = cx + radius * math.cos(ang), cy + radius * math.sin(ang)
            for rot in (0, 90):
                fp.SetOrientationDegrees(rot)
                fp.SetPosition(pt(x, y))
                rc = rect(fp)
                if rc[0] < 0.6 or rc[1] < 0.6 or rc[2] > W - 0.6 or rc[3] > H - 0.6:
                    continue
                if any(overlaps(rc, o) for o in occupied):
                    continue
                if TALL_PREFIXES and ref.startswith(TALL_PREFIXES) and overlaps(rc, UNDER_ZERO, 0.0):
                    continue
                occupied.append(rc)
                return True
    return False


def area(ref):
    a = rect(fps[ref])
    return (a[2] - a[0]) * (a[3] - a[1])


# Place remaining parts: those with a placed neighbour first, larger parts first.
remaining = [r for r in fps if r not in placed]
failed = []
while remaining:
    ready = [r for r in remaining if anchor(r) is not None] or remaining
    ready.sort(key=area, reverse=True)
    ref = ready[0]
    a = anchor(ref) or (W / 2, H / 2)
    if not try_place(ref, *a):
        fps[ref].SetPosition(pt(W + 10, 5 + 3 * len(failed)))
        failed.append(ref)
    placed.add(ref)
    remaining.remove(ref)

# Reference text: keep on silk for connectors, switches, LEDs and test points (useful when
# wiring and testing); move the rest to the fab layer so it does not clutter the silkscreen.
KEEP_SILK = ("J",)
for ref, fp in fps.items():
    if not ref.startswith(KEEP_SILK):
        fp.Reference().SetLayer(pcbnew.F_Fab)
    fp.Value().SetVisible(False)



# Connector labels on the top silkscreen (and the pin legend on the bottom silkscreen).
LABELS = {"J21": ("IN1 BTM", "IN1 SIG GND"), "J22": ("IN2 BEER", "IN2 SIG GND"), "J23": ("IN3 TOP", "IN3 SIG GND"),
          "J24": ("IN4 TRAIN", "IN4 V SIG GND"), "J25": ("IN5", "IN5 SIG GND"), "J26": ("IN6 RST", "IN6 SIG GND"),
          "J8": ("LED1", "LED1 5V D G"), "J9": ("LED2", "LED2 5V D G"),
          "J6": ("STOP", "STOP BTN"), "J7": ("FAN 5V", "FAN + - (GP9)"), "J5": ("SERIAL", "V G TX RX"),
          "J3": ("MOTOR", "B1 B2 A1 A2"), "J2": ("MTR SW", "MOTOR SW"), "J1": ("24V + -", "24V + -")}


def silk(text, x, y, size, layer, angle=0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
    t.SetTextThickness(mm(0.15))
    t.SetTextAngleDegrees(angle)
    if layer == pcbnew.B_SilkS:
        t.SetMirrored(True)
    t.SetPosition(pt(x, y))
    board.Add(t)


for ref, (short, full) in LABELS.items():
    fp = fps[ref]
    xs = [pcbnew.ToMM(p_.GetPosition().x) - OX for p_ in fp.Pads()]
    ys = [pcbnew.ToMM(p_.GetPosition().y) - OY for p_ in fp.Pads()]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    if ref == "J1":
        silk(short, 84.3, 27.0, 0.9, pcbnew.F_SilkS)
        silk(full, 84.3, 27.0, 0.9, pcbnew.B_SilkS)
    elif cy < H / 2:
        silk(short, cx, 8.4, 0.85, pcbnew.F_SilkS)
        silk(full, cx, 8.4, 0.8, pcbnew.B_SilkS)
    elif ref == "J7":
        silk(short, cx, 32.6, 0.8, pcbnew.F_SilkS)
        silk(full, cx, 32.6, 0.8, pcbnew.B_SilkS)
    else:
        silk(short, cx, 31.9, 0.85, pcbnew.F_SilkS)
        silk(full, cx, 31.9, 0.8, pcbnew.B_SilkS)
    fp.Reference().SetVisible(False)

for text, x, y, ang, size in (("USB", 1.3, 20.0, 90, 0.9), ("TMC2209", 53.9, 21.6, 0, 1.0),
                              ("DIR", 45.0, 17.4, 0, 0.8), ("EN", 62.8, 17.4, 0, 0.8), ("VM", 62.6, 25.9, 0, 0.8)):
    silk(text, x, y, size, pcbnew.F_SilkS, ang)
silk("BEER ELEVATOR REV H", 53.9, 18.0, 1.0, pcbnew.B_SilkS)
silk("SQUARE PAD = PIN 1", 53.9, 19.8, 0.8, pcbnew.B_SilkS)
# equipment tag box (D-225: NODE-nn, number given at inventory)
_box = pcbnew.PCB_SHAPE(board)
_box.SetShape(pcbnew.SHAPE_T_RECT)
_box.SetLayer(pcbnew.B_SilkS)
_box.SetWidth(mm(0.15))
_box.SetStart(pt(46.5, 21.2))
_box.SetEnd(pt(61.3, 25.6))
board.Add(_box)
silk("TAG  NODE-__", 53.9, 23.4, 1.0, pcbnew.B_SilkS)
# D-242 / D-267: USB is data only; the board powers the Zero
silk("PI USB: DATA ONLY", 12.4, 18.6, 0.8, pcbnew.B_SilkS)
silk("ISOLATOR OR", 12.4, 20.0, 0.8, pcbnew.B_SilkS)
silk("VBUS-CUT CABLE", 12.4, 21.4, 0.8, pcbnew.B_SilkS)
silk("JP1: CUT = ZERO RUNS FROM USB ONLY", 66.0, 30.4, 0.8, pcbnew.B_SilkS)
silk("JP1", 69.0, 30.4, 0.8, pcbnew.F_SilkS)
silk("JP3 1-2: GP9=FAN", 35.0, 25.6, 0.8, pcbnew.B_SilkS)
silk("JP3 2-3: GP9=IN5", 35.0, 27.0, 0.8, pcbnew.B_SilkS)
for _r in ("U2", "U1", "U3", "U4", "L1", "JP1", "JP2", "JP3", "Q1", "D3", "D1", "D2", "C1"):
    fps[_r].Reference().SetLayer(pcbnew.F_Fab)


def rule_area(rect_, tracks, fills):
    ka = pcbnew.ZONE(board)
    ka.SetIsRuleArea(True)
    ka.SetDoNotAllowTracks(tracks)
    ka.SetDoNotAllowVias(tracks)
    ka.SetDoNotAllowZoneFills(fills)
    ka.SetDoNotAllowPads(False)
    ka.SetDoNotAllowFootprints(False)
    ls = pcbnew.LSET()
    ls.AddLayer(pcbnew.F_Cu)
    ls.AddLayer(pcbnew.B_Cu)
    ka.SetLayerSet(ls)
    o = ka.Outline()
    o.NewOutline()
    x0, y0, x1, y1 = rect_
    for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        o.Append(mm(OX + x), mm(OY + y))
    board.Add(ka)


rule_area(COPPER_KEEPOUT, True, True)          # under the antenna end of the Zero
rule_area(ISO_RECT, False, True)               # isolated side: no ground pour

board.Save(OUT)
print(f"saved {OUT}")
print(f"{len(fps)} footprints; could not fit {len(failed)}: {' '.join(failed)}")
