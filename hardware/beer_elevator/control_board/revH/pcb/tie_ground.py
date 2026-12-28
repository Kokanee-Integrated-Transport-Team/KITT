"""
Join every separate GND copper group to the main group with vias, and remove GND track stubs
that have an open end. Run with KiCad's Python after finish_carrier.py.
"""
import os

import numpy as np
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, "board.kicad_pcb")
T, M = pcbnew.ToMM, pcbnew.FromMM
L = [pcbnew.F_Cu, pcbnew.B_Cu]
VIA_D, VIA_DRILL, CLR = 0.6, 0.3, 0.17

board = pcbnew.LoadBoard(PCB)
gnd = board.FindNet("GND")
g = gnd.GetNetCode()
filler = pcbnew.ZONE_FILLER(board)

# 1) remove open-ended GND stubs (their pads already reach the GND pour)
board.BuildConnectivity()
conn = board.GetConnectivity()
stubs = [t for t in board.GetTracks()
         if t.GetClass() == "PCB_TRACK" and t.GetNetCode() == g and conn.TestTrackEndpointDangling(t, False)]
for t in stubs:
    board.Delete(t)
print("GND stubs removed:", len(stubs), flush=True)
filler.Fill(board.Zones())


# 2) copper of other nets, for via clearance checks
def foreign(layer):
    items = []
    for fp in board.GetFootprints():
        for pad in fp.Pads():
            if pad.IsOnLayer(layer):      # every pad, GND too: no via on a pad
                items.append(pad.GetEffectivePolygon(layer, pcbnew.ERROR_INSIDE))
            if pad.GetDrillSize().x > 0:
                c = pad.GetPosition()
                items.append(("hole", T(c.x), T(c.y), T(pad.GetDrillSize().x) / 2))
    for t in board.GetTracks():
        if t.GetNetCode() == g:
            if t.GetClass() == "PCB_VIA":
                c = t.GetPosition()
                items.append(("hole", T(c.x), T(c.y), VIA_DRILL / 2))
            continue
        if t.GetClass() == "PCB_VIA":
            c = t.GetPosition()
            items.append(("disk", T(c.x), T(c.y), T(t.GetWidth(layer)) / 2))
        elif t.GetLayer() == layer:
            s, e = t.GetStart(), t.GetEnd()
            items.append(("seg", T(s.x), T(s.y), T(e.x), T(e.y), T(t.GetWidth()) / 2))
    return items


def seg_dist(px, py, x0, y0, x1, y1):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0, min(1, ((px - x0) * dx + (py - y0) * dy) / L2))
    return ((px - x0 - t * dx) ** 2 + (py - y0 - t * dy) ** 2) ** 0.5


def fits(x, y, cache):
    for layer in L:
        for it in cache[layer]:
            if isinstance(it, tuple):
                if it[0] == "hole":
                    if ((x - it[1]) ** 2 + (y - it[2]) ** 2) ** 0.5 < it[3] + VIA_DRILL / 2 + 0.3:
                        return False
                elif it[0] == "disk":
                    if ((x - it[1]) ** 2 + (y - it[2]) ** 2) ** 0.5 < it[3] + VIA_D / 2 + CLR:
                        return False
                else:
                    if seg_dist(x, y, *it[1:5]) < it[5] + VIA_D / 2 + CLR:
                        return False
            else:
                p = pcbnew.VECTOR2I(M(x), M(y))
                if it.Contains(p) or it.COutline(0).SquaredDistance(p) ** 0.5 / 1e6 < VIA_D / 2 + CLR:
                    return False
    return True


def groups():
    polys = []
    for z in board.Zones():
        if z.GetNetCode() != g:
            continue
        for layer in L:
            if z.IsOnLayer(layer):
                fp = z.GetFilledPolysList(layer)
                for i in range(fp.OutlineCount()):
                    one = pcbnew.SHAPE_POLY_SET()
                    one.AddOutline(fp.Outline(i))
                    polys.append((layer, one))
    par = list(range(len(polys)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    ties = [t.GetPosition() for t in board.GetTracks() if t.GetClass() == "PCB_VIA" and t.GetNetCode() == g]
    ties += [p.GetPosition() for fp in board.GetFootprints() for p in fp.Pads()
             if p.GetNetCode() == g and p.GetDrillSize().x > 0]
    for pt in ties:
        hit = [k for k, (_, pp) in enumerate(polys) if pp.Contains(pt)]
        for k in hit[1:]:
            par[find(k)] = find(hit[0])
    grp = {}
    for k in range(len(polys)):
        grp.setdefault(find(k), []).append(k)
    return polys, sorted(grp.values(), key=lambda ks: -sum(polys[k][1].Area() for k in ks))


added = 0
for _round in range(6):
    polys, grps = groups()
    if len(grps) <= 1:
        break
    cache = {layer: foreign(layer) for layer in L}
    main = grps[0]
    progress = False
    for grp in grps[1:]:
        done = False
        for k in grp:
            layer, poly = polys[k]
            inner = pcbnew.SHAPE_POLY_SET(poly)
            inner.Deflate(M(VIA_D / 2 + 0.05), pcbnew.CORNER_STRATEGY_ROUND_ALL_CORNERS, M(0.01))
            if inner.OutlineCount() == 0:
                continue
            bb = inner.BBox()
            xs = np.arange(T(bb.GetX()), T(bb.GetX() + bb.GetWidth()), 0.2)
            ys = np.arange(T(bb.GetY()), T(bb.GetY() + bb.GetHeight()), 0.2)
            for y in ys:
                for x in xs:
                    p = pcbnew.VECTOR2I(M(float(x)), M(float(y)))
                    if not inner.Contains(p):
                        continue
                    # the other layer must have main-group GND copper here
                    if not any(polys[m][0] != layer and polys[m][1].Contains(p) for m in main):
                        continue
                    if fits(float(x), float(y), cache):
                        v = pcbnew.PCB_VIA(board)
                        v.SetPosition(p)
                        v.SetWidth(M(VIA_D))
                        v.SetDrill(M(VIA_DRILL))
                        v.SetNet(gnd)
                        board.Add(v)
                        added += 1
                        done = progress = True
                        break
                if done:
                    break
            if done:
                break
    filler.Fill(board.Zones())
    if not progress:
        break
polys, grps = groups()
print("GND tie vias added:", added, "; GND groups left:", len(grps),
      [round(sum(polys[k][1].Area() for k in ks) / 1e12, 1) for ks in grps])
board.Save(PCB)
