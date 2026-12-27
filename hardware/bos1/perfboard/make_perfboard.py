"""
BOS-1 order station on a 4 x 6 cm prototype board cut to 40 x 44 mm (14 x 15 holes), 5 V input,
all leads soldered straight to the board (no headers).
Layout: Zero centred on the 40 mm width; PN532 and 5 V in on the left, LED ring and Pi on the right.
Pi link: 3-wire serial cable (station TX GP7, RX GP8, GND) to a 3.3 V USB-to-serial adapter on the Pi.
The 5 V comes from a USB-C power outlet into J5. D2 (1N5819) keeps that 5 V and a computer USB
port apart on the Zero 5V pin.
Builds perfboard.kicad_pcb for rendering: parts on top, solder wiring as bottom copper.
Run with KiCad's Python.

Grid: column c (0-13, left to right), row r (0-12, top to bottom; cut through row 13), board 40 x 38.9 mm.
  x = 3.49 + 2.54 c,  y = 5.87 + 2.54 r  (mm, board origin top-left)
"""
import os

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
FPDIR = "footprints"
OX, OY = 100.0, 100.0
W, H = 40.0, 38.9            # cut through hole row 13 (rows 0-12 kept)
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
place("J1", "Connector_PinSocket_2.54mm", "PinSocket_1x09_P2.54mm_Vertical", gx(4), gy(0), 0, "Zero left: 5V GND 3V3 GP1-GP6")
place("J2", "Connector_PinSocket_2.54mm", "PinSocket_1x09_P2.54mm_Vertical", gx(10), gy(0), 0, "Zero right: TX RX GP13-GP7")
place("D1", "Diode_THT", "D_DO-41_SOD81_P7.62mm_Horizontal", gx(11), gy(11), 180, "1N4001")
place("D2", "Diode_THT", "D_DO-41_SOD81_P7.62mm_Horizontal", gx(3), gy(0), 180, "1N5819")
place("R1", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", gx(5), gy(9), 0, "330R")

# Soldered lead points (no headers): (label, column, row)
# Zero centred on the 40 mm width; PN532 and 5 V in on the left, LED ring and Pi serial on the right.
LEADS = [("GND", 2, 2), ("SCK", 2, 3), ("MISO", 2, 4), ("5V", 2, 5), ("MOSI", 2, 6), ("SS", 2, 7),
         ("+5V", 1, 9), ("GND", 1, 10),
         ("PI_GND", 12, 6), ("PI_RXD", 12, 7), ("PI_TXD", 12, 8),
         ("DIN", 12, 9), ("GND", 12, 10), ("5V", 12, 11)]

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
    for r in range(13):
        if (c, r) in used or (c, r) in ((0, 12), (13, 12)):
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
# top: the 4 x 6 cm board's own corner holes; bottom: drill out the end holes of row 12 to 2 mm
for x, y in ((2.0, 2.0), (W - 2.0, 2.0), (gx(0), gy(12)), (gx(13), gy(12))):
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
    "5V":    [[(0, 0), (0, 11), (8, 11)],
              [(2, 5), (0, 5)],
              [(1, 9), (0, 9)]],
    "Z5V":   [[(3, 0), (4, 0)]],
    "GND":   [[(2, 2), (3, 2), (3, 1), (4, 1)],
              [(4, 1), (7, 1), (7, 10)],
              [(1, 10), (12, 10)],
              [(12, 10), (13, 10), (13, 6), (12, 6)]],
    "SCK":   [[(2, 3), (4, 3)]],
    "MISO":  [[(2, 4), (4, 4)]],
    "MOSI":  [[(2, 6), (4, 6)]],
    "SS":    [[(2, 7), (4, 7)]],
    "GP6":   [[(4, 8), (4, 9), (5, 9)]],
    "DIN":   [[(8, 9), (12, 9)]],
    "LED5V": [[(11, 11), (12, 11)]],
    "RXD":   [[(10, 7), (12, 7)]],          # GP8, station RX <- adapter TX
    "TXD":   [[(10, 8), (12, 8)]],          # GP7, station TX -> adapter RX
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
            t.SetWidth(mm(0.9 if name in ("5V", "Z5V", "GND", "LED5V") else 0.6))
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


# Lead points: a silk ring round each hole a lead is soldered into
for lab, c, r in LEADS:
    ring = pcbnew.PCB_SHAPE(board)
    ring.SetShape(pcbnew.SHAPE_T_CIRCLE)
    ring.SetLayer(pcbnew.F_SilkS)
    ring.SetWidth(mm(0.25))
    ring.SetCenter(P(gx(c), gy(r)))
    ring.SetEnd(P(gx(c) + 1.25, gy(r)))
    board.Add(ring)
# Top labels (marker pen on a real board)
silk("USB", gx(7), 1.6, 1.0)
silk("ESP32-S3-ZERO", gx(7), gy(4.5), 1.0)
silk("PN532", 1.0, gy(4.5), 0.8, angle=90)
silk("5V IN", 1.0, gy(9.5), 0.7, angle=90)
silk("PI", 39.0, gy(7.0), 0.7, angle=90)
silk("LED", 39.0, gy(10.0), 0.7, angle=90)
silk("CUT", 20.0, 38.2, 0.7)
# Bottom labels: the solder side, read when wiring
for text, c, r in (("SCK", 3.0, 3.45), ("MISO", 3.0, 4.45), ("MOSI", 3.0, 6.45), ("SS", 3.0, 7.45),
                   ("5V", 0.5, 7.5), ("GND", 5.6, 10.45), ("DIN", 10.0, 9.45),
                   ("RX", 11.0, 6.45), ("TX", 11.0, 8.5)):
    silk(text, gx(c), gy(r), 0.8, pcbnew.B_SilkS)

out = os.path.join(HERE, "perfboard.kicad_pcb")
board.Save(out)
print("saved", out, "grid holes", n, "part holes", len(used))
