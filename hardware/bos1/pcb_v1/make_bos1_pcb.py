"""BOS-1 station board v1 (KiCad 10). Run with KiCad's Python:

    "%LOCALAPPDATA%/Programs/KiCad/10.0/bin/python.exe" make_bos1_pcb.py

Writes bos1_station_v1.kicad_pcb. Parts and nets are in bos1_parts.py.

Circuit
- ESP32-S3-Zero in two 1x9 sockets. Its own USB-C goes to the Pi (power + data).
- JP1 power select: jumper on USB (pins 2-3) = the Pi powers everything through the Zero's 5V pin.
  Jumper on EXT (pins 1-2) = the board USB-C (J6, power only, 5.1k CC pull-downs) powers the
  reader, LED ring and buzzer; the Pi then powers only the Zero. The two supplies never meet.
- F1 0.75 A PTC on the 5 V rail. C1 470 uF bulk for the LED ring.
- U1 74AHCT1G125 shifts LED data GP6 from 3.3 V to 5 V, R1 330R series, R2 10k pull-down.
- J3 PN532 (SCK GP1, MISO GP2, MOSI GP4, SS GP5, 5V, GND), same pins as the perfboard.
- J5 Pi serial backup (TX GP7, RX GP8, GND).
- BZ1 passive buzzer on GP12 through Q1 MMBT3904, R5 1k, R6 10k, D1 flyback.
"""
import os
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bos1_parts import PARTS, FPLIB, W, H  # noqa: E402

mm = pcbnew.FromMM
OX, OY = 100.0, 100.0


def P(x, y):
    return pcbnew.VECTOR2I(mm(OX + x), mm(OY + y))


board = pcbnew.BOARD()
board.SetCopperLayerCount(2)
ds = board.GetDesignSettings()
ds.m_TrackMinWidth = mm(0.2)
ds.m_ViasMinSize = mm(0.6)
ds.m_MinThroughDrill = mm(0.3)
ds.m_CopperEdgeClearance = mm(0.3)
ds.SetCopperEdgeClearance(mm(0.3)) if hasattr(ds, "SetCopperEdgeClearance") else None
nc = ds.m_NetSettings.GetDefaultNetclass() if hasattr(ds.m_NetSettings, "GetDefaultNetclass") else None
if nc is not None:
    nc.SetClearance(mm(0.2))
    nc.SetTrackWidth(mm(0.25))
    nc.SetViaDiameter(mm(0.6))
    nc.SetViaDrill(mm(0.3))

# outline with 1 mm corner radius
R = 1.0
segs = [((R, 0), (W - R, 0)), ((W, R), (W, H - R)), ((W - R, H), (R, H)), ((0, H - R), (0, R))]
for a, b in segs:
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.1))
    s.SetStart(P(*a))
    s.SetEnd(P(*b))
    board.Add(s)
for cx, cy, sx, sy in ((R, R, R, 0), (W - R, R, W, R), (W - R, H - R, W - R, H), (R, H - R, 0, H - R)):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_ARC)
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.1))
    s.SetCenter(P(cx, cy))
    s.SetStart(P(sx, sy))
    s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(-90, pcbnew.DEGREES_T), True)
    board.Add(s)

nets = {}


def net(name):
    if name not in nets:
        n = pcbnew.NETINFO_ITEM(board, name)
        board.Add(n)
        nets[name] = n
    return nets[name]


fps = {}
for ref, (lib, name, x, y, rot, val, pnets) in PARTS.items():
    fp = pcbnew.FootprintLoad(f"{FPLIB}/{lib}.pretty", name)
    if fp is None:
        raise SystemExit(f"missing footprint {lib}:{name}")
    fp.SetReference(ref)
    fp.SetValue(val)
    fp.SetPosition(P(x, y))
    fp.SetOrientationDegrees(rot)
    fp.Value().SetVisible(False)
    fp.Reference().SetVisible(False)
    for pad in fp.Pads():
        num = pad.GetNumber()
        key = int(num) if num.isdigit() else num
        if key in pnets:
            pad.SetNet(net(pnets[key]))
    board.Add(fp)
    fps[ref] = fp

# ---------------------------------------------------------------- tracks
F, B = pcbnew.F_Cu, pcbnew.B_Cu
SIG, PWR, NARROW = 0.25, 0.6, 0.3


def track(netname, pts, layer=F, w=SIG):
    for a, b in zip(pts, pts[1:]):
        t = pcbnew.PCB_TRACK(board)
        t.SetStart(P(*a))
        t.SetEnd(P(*b))
        t.SetLayer(layer)
        t.SetWidth(mm(w))
        t.SetNet(net(netname))
        board.Add(t)


def via(netname, x, y):
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(P(x, y))
    v.SetDrill(mm(0.3))
    v.SetWidth(mm(0.6))
    v.SetNet(net(netname))
    board.Add(v)


# PN532 (J3) to the Zero's left column
track("SCK", [(4, 31.38), (9, 31.38), (14, 36.38), (23.38, 36.38)])
track("MISO", [(4, 28.88), (11, 28.88), (15.96, 33.84), (23.38, 33.84)])
track("MOSI", [(4, 26.38), (13, 26.38), (15.38, 28.76), (23.38, 28.76)])
track("SS", [(4, 23.88), (15, 23.88), (17.34, 26.22), (23.38, 26.22)])

# LED data: GP6 -> R2 pull-down, U1 buffer -> R1 -> J4 DIN
track("GP6", [(23.38, 23.68), (23.38, 20.0), (24.57, 20.0)])
track("GP6", [(23.38, 20.0), (23.38, 18.0), (20.5, 18.0), (20.5, 14.64)])
track("LEDY", [(21.45, 12.36), (21.45, 10.52)])
track("DIN", [(21.45, 8.88), (21.45, 8.4), (19.5, 6.45), (19.5, 4.0)])

# Pi serial backup
track("TXD", [(38.62, 23.68), (45.0, 23.72)])
track("RXD", [(38.62, 26.22), (45.0, 26.22)])

# buzzer driver
track("GP12", [(38.62, 36.38), (37.2, 36.38), (36.02, 35.2), (36.02, 34.6)])
track("BASE", [(34.37, 34.6), (32.56, 36.41), (32.56, 37.55)])
track("BASE", [(31.23, 36.0), (32.15, 36.0), (32.56, 36.41)])
track("BZN", [(34.44, 38.5), (35.29, 37.65), (42.5, 37.65), (43.7, 38.85), (43.7, 39.5)], w=0.25)
track("BZN", [(34.44, 38.5), (34.44, 41.0), (33.2, 42.25), (32.65, 42.4)])

# USB-C power input J6
track("CC1", [(5.7, 39.52), (5.7, 37.7), (5.0, 37.0), (5.0, 36.73)])
track("CC2", [(6.7, 39.52), (6.7, 37.7), (7.6, 36.8), (7.6, 36.73)])
track("GND", [(5.0, 35.08), (7.6, 35.08)], w=0.4)
via("GND", 6.3, 34.3)
track("GND", [(6.3, 35.08), (6.3, 34.3)], w=0.4)
track("GND", [(3.45, 39.52), (1.88, 39.6)], w=0.4)
track("GND", [(8.95, 39.52), (10.52, 39.6)], w=0.4)
track("VEXT", [(4.68, 39.52), (4.68, 38.15)], w=0.4)
track("VEXT", [(7.72, 39.52), (7.72, 38.15)], w=0.4)
via("VEXT", 4.68, 38.15)
via("VEXT", 7.72, 38.15)
track("VEXT", [(4.68, 38.15), (12.9, 38.15), (14.0, 39.25), (14.0, 43.5)], layer=B, w=0.5)

# power select and fuse
track("VZ", [(23.38, 44.0), (19.08, 44.0), (19.08, 43.5)], w=PWR)
track("RAIL", [(16.54, 43.5), (16.54, 41.0), (16.1, 40.4), (16.1, 39.5)], w=PWR)
track("+5V", [(18.9, 39.5), (19.6, 40.2), (20.4, 40.2)], w=PWR)
via("+5V", 20.4, 40.2)

# +5V trunk on the bottom: to J3 VCC, up to J4 and U1, across to the buzzer and D1
track("+5V", [(20.4, 40.2), (20.4, 21.38), (4.0, 21.38)], layer=B, w=PWR)
track("+5V", [(20.4, 21.38), (20.4, 9.0), (17.0, 5.6), (17.0, 4.0)], layer=B, w=PWR)
track("+5V", [(20.4, 40.2), (21.2, 41.0), (21.2, 42.73), (27.9, 42.73)], layer=B, w=NARROW)
track("+5V", [(27.9, 42.73), (49.6, 42.73), (51.3, 41.03), (51.3, 39.5)], layer=B, w=NARROW)
via("+5V", 27.9, 42.73)
track("+5V", [(27.9, 42.73), (29.35, 42.4)], w=NARROW)
# top-side +5V at the LED connector, C1, C2 and U1
track("+5V", [(17.0, 4.0), (16.0, 5.0), (11.25, 5.0)], w=PWR)
track("+5V", [(17.0, 4.0), (17.0, 8.6), (17.88, 9.5), (17.88, 12.36), (19.55, 12.36)], w=0.4)

# ground vias next to SMD ground pads
for x, y, px, py in ((19.55, 16.4, 19.55, 14.64), (21.45, 16.4, 21.45, 14.64), (16.32, 14.0, 16.32, 12.36),
                     (27.4, 20.0, 26.23, 20.0), (28.4, 36.0, 29.57, 36.0), (31.2, 39.45, 32.56, 39.45),
                     (4.75, 7.6, 4.75, 5.0)):
    via("GND", x, y)
    track("GND", [(px, py), (x, y)], w=0.4)
# stitching
for x, y in ((1.6, 12.0), (12.0, 18.0), (30.0, 6.0), (44.0, 6.0), (51.5, 12.0), (51.5, 24.0),
             (30.0, 30.0), (33.0, 26.0), (10.0, 12.0), (40.0, 17.0), (11.5, 32.4)):
    via("GND", x, y)

# ---------------------------------------------------------------- ground pours, both sides
for layer in (F, B):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer)
    z.SetNet(net("GND"))
    z.SetLocalClearance(mm(0.3))
    z.SetMinThickness(mm(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(mm(0.4))
    z.SetThermalReliefSpokeWidth(mm(0.4))
    ol = z.Outline()
    ol.NewOutline()
    for x, y in ((0.4, 0.4), (W - 0.4, 0.4), (W - 0.4, H - 0.4), (0.4, H - 0.4)):
        ol.Append(mm(OX + x), mm(OY + y))
    board.Add(z)

# ---------------------------------------------------------------- silkscreen


def silk(text, x, y, size=0.9, layer=pcbnew.F_SilkS, angle=0, just=0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetPosition(P(x, y))
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
    t.SetTextThickness(mm(0.15))
    if angle:
        t.SetTextAngleDegrees(angle)
    if just < 0:
        t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    elif just > 0:
        t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT)
    if layer == pcbnew.B_SilkS:
        t.SetMirrored(True)
    board.Add(t)


silk("BOS-1 station v1", 40.5, 3.0, 1.2)
silk("2026-12", 40.5, 5.0, 0.8)
silk("PN532", 4.0, 14.2, 0.9)
for i, lab in enumerate(("SCK", "MISO", "MOSI", "SS", "5V", "GND")):
    silk(lab, 8.4, 31.38 - 2.5 * i - 0.6, 0.8, just=-1)
silk("LED RING", 19.5, 9.0, 0.8, just=0) if False else None
for x, lab in ((17.0, "5V"), (19.5, "DIN"), (22.0, "GND")):
    silk(lab, x + (1.6 if lab == "GND" else 0), 8.8, 0.8)
silk("LED RING", 26.0, 4.0, 0.8, just=-1)
silk("PI SERIAL", 45.4, 19.5, 0.8)
for y, lab in ((28.72, "GND"), (26.22, "RX in"), (23.72, "TX out")):
    silk(lab, 49.3, y, 0.8, just=-1)
silk("EXT", 14.0, 41.4, 0.8)
silk("USB", 19.08, 41.4, 0.8)
silk("5V IN", 6.2, 37.6, 0.0001) if False else None
silk("USB-C TO PI", 31.0, 45.2, 0.8)
silk("ESP32-S3-ZERO", 31.0, 31.5, 0.9)
silk("BUZZER", 47.5, 32.3, 0.8)
silk("GP12", 47.5, 46.0 - 0.6, 0.0001) if False else None

# ---------------------------------------------------------------- fill and save
pcbnew.ZONE_FILLER(board).Fill(board.Zones())
out = os.path.join(HERE, "bos1_station_v1.kicad_pcb")
board.Save(out)
print("saved", out)
