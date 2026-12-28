"""
After tie_ground.py: remove GND stitching vias that sit only in pour islands cut off from the main
ground pour (they tie two orphan islands together and make KiCad keep them), then refill. Every GND
pad is already joined by routed tracks, so the islands are not needed.
Run with KiCad's Python.
"""
import os

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, "board.kicad_pcb")
L = [pcbnew.F_Cu, pcbnew.B_Cu]
board = pcbnew.LoadBoard(PCB)
g = board.FindNet("GND").GetNetCode()
filler = pcbnew.ZONE_FILLER(board)
for z in board.Zones():
    if z.GetNetCode() == g:
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)


def main_polys():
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
                    polys.append(one)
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
        hit = [k for k, pp in enumerate(polys) if pp.Contains(pt)]
        for k in hit[1:]:
            par[find(k)] = find(hit[0])
    grp = {}
    for k in range(len(polys)):
        grp.setdefault(find(k), []).append(k)
    best = max(grp.values(), key=lambda ks: sum(polys[k].Area() for k in ks))
    return [polys[k] for k in best], len(grp)


removed = 0
for _ in range(4):
    filler.Fill(board.Zones())
    main, n = main_polys()
    ends = set()
    for t in board.GetTracks():
        if t.GetClass() != "PCB_VIA" and t.GetNetCode() == g:
            ends.add((t.GetStart().x, t.GetStart().y))
            ends.add((t.GetEnd().x, t.GetEnd().y))
    kill = []
    for t in board.GetTracks():
        if t.GetClass() == "PCB_VIA" and t.GetNetCode() == g:
            p = t.GetPosition()
            if (p.x, p.y) in ends:
                continue
            if not any(m.Contains(p) for m in main):
                kill.append(t)
    if not kill:
        break
    for t in kill:
        board.Delete(t)
    removed += len(kill)
filler.Fill(board.Zones())
main, n = main_polys()
print("orphan stitching vias removed:", removed, "; GND pour groups now:", n)
board.Save(PCB)
