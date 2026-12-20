"""Set every silkscreen text to at least 0.8 mm high and 0.15 mm line width (PCBWay minimum). KiCad Python."""
import os

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, "board.kicad_pcb")
b = pcbnew.LoadBoard(PCB)
SILK = (pcbnew.F_SilkS, pcbnew.B_SilkS)
MINH, MINW = pcbnew.FromMM(0.8), pcbnew.FromMM(0.15)
n = 0
items = [d for d in b.GetDrawings() if d.GetClass() == "PCB_TEXT"]
for f in b.GetFootprints():
    items += [f.Reference(), f.Value()] + [g for g in f.GraphicalItems() if g.GetClass() == "PCB_TEXT"]
for t in items:
    if t.GetLayer() not in SILK or not t.IsVisible():
        continue
    s = t.GetTextSize()
    if s.x < MINH or s.y < MINH or t.GetTextThickness() < MINW:
        t.SetTextSize(pcbnew.VECTOR2I(max(s.x, MINH), max(s.y, MINH)))
        t.SetTextThickness(max(t.GetTextThickness(), MINW))
        n += 1
b.Save(PCB)
print("silk texts adjusted:", n)
