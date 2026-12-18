"""
BOS-1 order station on a 40 x 60 mm prototype board (14 x 20 holes, 2.54 mm grid).
Builds perfboard.kicad_pcb for rendering: parts on top, solder wiring as bottom copper.
Run with KiCad's Python.

Grid: column c (0-13, left to right), row r (0-19, top to bottom).
  x = 3.49 + 2.54 c,  y = 5.87 + 2.54 r  (mm, board origin top-left)
"""
import os

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
FPDIR = os.environ.get("KICAD10_FOOTPRINT_DIR", "footprints")
OX, OY = 100.0, 100.0
W, H = 40.0, 60.0
mm = pcbnew.FromMM


def gx(c):
    return 3.49 + 2.54 * c


def gy(r):
    return 5.87 + 2.54 * r


def P(x, y):
    return pcbnew.VECTOR2I(mm(OX + x), mm(OY + y))


board = pcbnew.BOARD()
board.SetCopperLayerCount(2)

for a, b in (((0, 0), (W, 0)), ((W, 0), (W, H)), ((W, H), (0, H)), ((0, H), (0, 0))):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.1))
    s.SetStart(P(*a))
    s.SetEnd(P(*b))
    board.Add(s)


def load(lib, name):
    d = os.path.join(HERE, lib + ".pretty") if lib == "beer" else os.path.join(FPDIR, lib + ".pretty")
    fp = pcbnew.FootprintLoad(d, name)
    if fp is None:
        raise SystemExit(f"missing {lib}:{name}")
    return fp


used = set()


def place(ref, lib, name, x, y, rot=0, value=""):
    fp = load(lib, name)
    fp.SetReference(ref)
    fp.SetValue(value or name)
    fp.SetPosition(P(x, y))
    fp.SetOrientationDegrees(rot)
    fp.Value().SetVisible(False)
    fp.Reference().SetVisible(False)
    board.Add(fp)
    for pad in fp.Pads():
        q = pad.GetPosition()
        c = round((pcbnew.ToMM(q.x) - OX - 3.49) / 2.54)
        r = round((pcbnew.ToMM(q.y) - OY - 5.87) / 2.54)
        used.add((c, r))
    return fp


# ---------------------------------------------------------------- parts
place("J1", "Connector_PinSocket_2.54mm", "PinSocket_1x09_P2.54mm_Vertical", gx(6), gy(0), 0, "Zero left: 5V GND 3V3 GP1-GP6")
place("J2", "Connector_PinSocket_2.54mm", "PinSocket_1x09_P2.54mm_Vertical", gx(12), gy(0), 0, "Zero right: TX RX GP13-GP7")
place("U1", "beer", "Pololu_D36V28Fx", gx(8) - 6.37, gy(19) - 19.03, 0, "D36V28F5")
place("J3", "Connector_PinHeader_2.54mm", "PinHeader_1x06_P2.54mm_Vertical", gx(2), gy(1), 0, "PN532: VCC GND SCK MISO MOSI SS")
place("J4", "Connector_PinHeader_2.54mm", "PinHeader_1x03_P2.54mm_Vertical", gx(1), gy(10), 0, "LED ring: 5V DIN GND")
place("J5", "Connector_PinHeader_2.54mm", "PinHeader_1x02_P2.54mm_Vertical", gx(1), gy(17), 180, "12V IN: + GND")
place("D1", "Diode_THT", "D_DO-41_SOD81_P10.16mm_Horizontal", gx(0), gy(5), 90, "1N4001")
place("R1", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", gx(2), gy(8), 0, "330R")

# ---------------------------------------------------------------- prototype-board holes
grid = pcbnew.FOOTPRINT(board)
grid.SetReference("PB1")
grid.SetValue("40x60 prototype board")
grid.Reference().SetVisible(False)
grid.Value().SetVisible(False)
grid.SetPosition(P(0, 0))
board.Add(grid)
n = 0
for c in range(14):
    for r in range(20):
        if (c, r) in used:
            continue
        pad = pcbnew.PAD(grid)
        pad.SetAttribute(pcbnew.PAD_ATTRIB_PTH)
        pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        pad.SetSize(pcbnew.VECTOR2I(mm(1.6), mm(1.6)))
        pad.SetDrillSize(pcbnew.VECTOR2I(mm(0.9), mm(0.9)))
        ls = pcbnew.LSET()
        for lid in (pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.F_Mask, pcbnew.B_Mask):
            ls.AddLayer(lid)
        pad.SetLayerSet(ls)
        pad.SetPosition(P(gx(c), gy(r)))
        pad.SetNumber("")
        grid.Add(pad)
        n += 1
for x, y in ((2.0, 2.0), (W - 2.0, 2.0), (2.0, H - 2.0), (W - 2.0, H - 2.0)):
    h = pcbnew.PAD(grid)
    h.SetAttribute(pcbnew.PAD_ATTRIB_NPTH)
    h.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    h.SetSize(pcbnew.VECTOR2I(mm(2.0), mm(2.0)))
    h.SetDrillSize(pcbnew.VECTOR2I(mm(2.0), mm(2.0)))
    ls = pcbnew.LSET()
    ls.AddLayer(pcbnew.F_Cu)
    ls.AddLayer(pcbnew.B_Cu)
    h.SetLayerSet(ls)
    h.SetPosition(P(x, y))
    grid.Add(h)

# ---------------------------------------------------------------- solder wiring (bottom side)
WIRES = {
    "5V":    [[(12, 19), (13, 19), (13, 9), (8, 9), (8, 0), (6, 0)],
              [(6, 0), (1, 0)],
              [(2, 1), (2, 0)],
              [(0, 1), (0, 0), (1, 0)]],
    "GND":   [[(10, 19), (10, 10), (7, 10), (7, 1), (6, 1)],
              [(2, 2), (3, 2), (3, 1), (6, 1)],
              [(1, 12), (1, 16), (10, 16)]],
    "12V":   [[(9, 19), (9, 17), (1, 17)]],
    "SCK":   [[(2, 3), (6, 3)]],
    "MISO":  [[(2, 4), (6, 4)]],
    "MOSI":  [[(2, 5), (4, 5), (4, 6), (6, 6)]],
    "SS":    [[(2, 6), (3, 6), (3, 7), (6, 7)]],
    "LED5V": [[(0, 5), (0, 10), (1, 10)]],
    "GP6":   [[(6, 8), (5, 8)]],
    "DIN":   [[(2, 8), (2, 11), (1, 11)]],
}
nets = {}
for name in WIRES:
    ni = pcbnew.NETINFO_ITEM(board, name)
    board.Add(ni)
    nets[name] = ni
for name, runs in WIRES.items():
    for run in runs:
        for (c0, r0), (c1, r1) in zip(run, run[1:]):
            t = pcbnew.PCB_TRACK(board)
            t.SetStart(P(gx(c0), gy(r0)))
            t.SetEnd(P(gx(c1), gy(r1)))
            t.SetWidth(mm(0.9 if name in ("5V", "GND", "12V") else 0.6))
            t.SetLayer(pcbnew.B_Cu)
            t.SetNet(nets[name])
            board.Add(t)
            m = pcbnew.PCB_SHAPE(board)          # bare solder line: no solder mask over it
            m.SetShape(pcbnew.SHAPE_T_SEGMENT)
            m.SetLayer(pcbnew.B_Mask)
            m.SetWidth(t.GetWidth())
            m.SetStart(t.GetStart())
            m.SetEnd(t.GetEnd())
            board.Add(m)


def silk(text, x, y, size=1.0, layer=pcbnew.F_SilkS, angle=0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
    t.SetTextThickness(mm(0.15))
    t.SetTextAngleDegrees(angle)
    if layer == pcbnew.B_SilkS:
        t.SetMirrored(True)
    t.SetPosition(P(x, y))
    board.Add(t)


# Top labels (marker pen on a real board)
silk("USB", gx(9), 1.6, 1.0)
silk("ESP32-S3-ZERO", gx(9), gy(4.5), 1.0)
silk("PN532", 1.0, gy(3.5), 0.8, angle=90)
silk("LED", 1.0, gy(11.0), 0.8, angle=90)
silk("12V", 1.0, gy(16.5), 0.8, angle=90)
# Bottom labels: the solder side, read when wiring
for text, c, r in (("5V", 13.6, 14), ("GND", 7.6, 11.6), ("12V", 5, 17.6), ("SCK", 4.0, 3.45), ("MISO", 4.0, 4.45),
                   ("DIN", 2.6, 12.4)):
    silk(text, gx(c), gy(r), 0.8, pcbnew.B_SilkS)

out = os.path.join(HERE, "perfboard.kicad_pcb")
board.Save(out)
print("saved", out, "grid holes", n, "part holes", len(used))
