"""After routing and ground ties: merge doubled vias (same net, holes closer than 0.5 mm edge to
edge), remove zero-length tracks and short open stubs, give pads named in SOLID a solid pour
connection, then refill the pours. KiCad Python."""
import math
import os

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, "board.kicad_pcb")
T = pcbnew.ToMM
SOLID = [("J10", "2")]          # the Zero's GND pin: full copper contact, no thermal spokes
b = pcbnew.LoadBoard(PCB)

vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]
kept, removed = [], 0
for v in vias:
    p = v.GetPosition()
    twin = None
    for k in kept:
        q = k.GetPosition()
        gap = math.hypot(T(p.x - q.x), T(p.y - q.y)) - T(v.GetDrill()) / 2 - T(k.GetDrill()) / 2
        if gap < 0.5 and v.GetNetCode() == k.GetNetCode():
            twin = k
            break
    if twin is None:
        kept.append(v)
        continue
    q = twin.GetPosition()
    for t in b.GetTracks():                 # tracks that ended on the removed via now end on its twin
        if t.GetClass() != "PCB_TRACK" or t.GetNetCode() != v.GetNetCode():
            continue
        if t.GetStart() == p:
            t.SetStart(q)
        if t.GetEnd() == p:
            t.SetEnd(q)
    b.Delete(v)
    removed += 1
print("doubled vias merged:", removed)
zero = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK" and t.GetStart() == t.GetEnd()]
for t in zero:
    b.Delete(t)

b.BuildConnectivity()
conn = b.GetConnectivity()
stubs = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK" and T(t.GetLength()) <= 0.2
         and conn.TestTrackEndpointDangling(t, False)]
for t in stubs:
    b.Delete(t)
print("zero-length tracks removed:", len(zero), "; short open stubs removed:", len(stubs))
for ref, num in SOLID:
    for pad in b.FindFootprintByReference(ref).Pads():
        if pad.GetNumber() == num:
            pad.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(PCB)
