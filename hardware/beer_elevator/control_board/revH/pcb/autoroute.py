"""
Grid autorouter for the beer elevator CARRIER board (2 layers, GND pours top and bottom) (no Java / Freerouting needed).

Run with KiCad's Python, starting from the placed (unrouted) board:
  "C:/Users/riley/AppData/Local/Programs/KiCad/10.0/bin/python.exe" autoroute.py

Stack-up
  F.Cu   parts + routing (cost x1.4, keeps most traces off the top)
  In1.Cu solid GND plane (every GND pad reaches it through a via or a THT pad)
  In2.Cu routing (cost x1.2), then GND fill
  B.Cu   routing, then GND fill
Method
  - 0.1 mm grid; clearance held at 0.2 mm on the grid (board rule 0.15 mm), so grid
    rounding cannot cause violations.
  - GND fan-out first: large GND pads get vias inside the pad; small GND pads get a short
    stub to a via, to a THT GND pad, or to an already fanned-out GND pad.
  - Then nets one at a time with A* (8 directions, through vias between any layers):
    power and motor nets first, then +3V3, then signals by length.
  - Wide nets neck down to 0.25 mm within 1.2 mm of their own pads, so they can leave
    fine-pitch pins, and run at full width elsewhere.
"""
import heapq
import math
import os
import shutil
import time

import numpy as np
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "board_placed.kicad_pcb")
PCB = os.path.join(HERE, "board.kicad_pcb")

OX, OY = 100.0, 100.0
W, H = 100.0, 40.0
P = 0.1
NX, NY = int(W / P), int(H / P)
LAYERS = [pcbnew.F_Cu, pcbnew.B_Cu]
NL = len(LAYERS)
LCOST = [1.2, 1.0]
CLR = 0.20
SIG_W = 0.20
NECK_W = 0.20
NECK_R = 12
VIA_D, VIA_DRILL = 0.6, 0.3
BIG_VIA = (1.0, 0.5)      # power and motor nets (about 2.5 A each)
NECKS = {"Power": 0.5, "Motor": 0.4}   # narrowest width allowed next to a net's own pads
VIA_COST = 250
WIDTHS = {"Power": (1.2, 0.8, 0.6), "Motor": (0.6, 0.4), "Rail": (0.4, 0.3, 0.2)}
POWER = {"V24", "V24F", "VIN", "VM", "+5V", "SW"}
ISO_NETS = {"VISO", "GND_ISO", "ISO_TXO", "ISO_RXI"}
KEEPOUT_X = 10.0
FINE_PITCH = set()   # nets on these parts route first
HOLE_R = 1.6
mm = pcbnew.FromMM


def cceil(v):
    """ceil() that ignores floating-point noise: 0.3 / 0.1 must give 3, not 4."""
    return int(math.ceil(v - 1e-9))


def to_cell(xmm, ymm):
    return int(round((xmm - OX) / P)), int(round((ymm - OY) / P))


def disk(r):
    return [(dy, dx) for dy in range(-r, r + 1) for dx in range(-r, r + 1) if dx * dx + dy * dy <= r * r]


def shift_or(dst, src, dy, dx):
    ny, nx = src.shape
    ys0, ys1 = max(0, -dy), min(ny, ny - dy)
    xs0, xs1 = max(0, -dx), min(nx, nx - dx)
    dst[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx] |= src[ys0:ys1, xs0:xs1]


def dilate(mask, r):
    if r <= 0:
        return mask.copy()
    out = mask.copy()
    for dy, dx in disk(r):
        shift_or(out, mask, dy, dx)
    return out


def erode(mask, r):
    return ~dilate(~mask, r) if r > 0 else mask.copy()


shutil.copyfile(SRC, PCB)
board = pcbnew.LoadBoard(PCB)
ds = board.GetDesignSettings()
ds.m_MinClearance = mm(0.13)
ds.m_TrackMinWidth = mm(0.15)
ds.m_ViasMinSize = mm(0.5)
ds.m_MinThroughDrill = mm(0.3)
ds.m_CopperEdgeClearance = mm(0.3)
_ns = ds.m_NetSettings
_dnc = _ns.GetDefaultNetclass()
_dnc.SetClearance(mm(0.13))
_dnc.SetTrackWidth(mm(0.2))
_dnc.SetViaDiameter(mm(0.6))
_dnc.SetViaDrill(mm(0.3))
# The source board (from gen_pcb.py) has no tracks or zones, so nothing is removed here.

net_name, net_code = {}, {}
for name, ni in board.GetNetInfo().NetsByName().items():
    name = str(name)
    if name:
        net_name[ni.GetNetCode()] = name
        net_code[name] = ni.GetNetCode()
GND = net_code["GND"]
fps = {f.GetReference(): f for f in board.GetFootprints()}
motor_nets = set()
for ref in ("J3",):
    motor_nets |= {p.GetNetname() for p in fps[ref].Pads() if p.GetNetname() not in ("GND", "")}


def net_class(name):
    if name in POWER:
        return "Power"
    if name in motor_nets:
        return "Motor"
    if name in ("+3V3", "VISO", "GND_ISO", "ZERO_5V", "Z5A", "VSENS", "FAN_N"):
        return "Rail"
    return "Default"


def via_size(code):
    return BIG_VIA if net_class(net_name.get(code, "")) in ("Power", "Motor") else (VIA_D, VIA_DRILL)


def neck_w(code):
    return NECKS.get(net_class(net_name.get(code, "")), NECK_W)


cu = np.zeros((NL, NY, NX), dtype=np.int32)
pads_by_net = {}


def mark_rect(layer_idx, x0, y0, x1, y1, owner):
    cx0, cy0 = int(cceil((x0 - OX) / P - 1e-6)), int(cceil((y0 - OY) / P - 1e-6))
    cx1, cy1 = int(math.floor((x1 - OX) / P + 1e-6)), int(math.floor((y1 - OY) / P + 1e-6))
    cx0, cy0, cx1, cy1 = max(cx0, 0), max(cy0, 0), min(cx1, NX - 1), min(cy1, NY - 1)
    for l in layer_idx:
        region = cu[l, cy0:cy1 + 1, cx0:cx1 + 1]
        other = (region != 0) & (region != owner)
        region[region == 0] = owner
        region[other] = -1


for fp in board.GetFootprints():
    for pad in fp.Pads():
        npth = pad.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH
        lidx = list(range(NL)) if npth else [i for i, lid in enumerate(LAYERS) if pad.IsOnLayer(lid)]
        if not lidx:
            continue
        bb = pad.GetBoundingBox()
        x0, y0 = pcbnew.ToMM(bb.GetX()), pcbnew.ToMM(bb.GetY())
        x1, y1 = x0 + pcbnew.ToMM(bb.GetWidth()), y0 + pcbnew.ToMM(bb.GetHeight())
        code = pad.GetNetCode()
        owner = code if (code > 0 and not npth) else -1
        mark_rect(lidx, x0, y0, x1, y1, owner)
        if owner > 0:
            c = pad.GetPosition()
            pads_by_net.setdefault(code, []).append({
                "ref": fp.GetReference(), "pad": pad.GetNumber(), "layers": lidx,
                "cell": to_cell(pcbnew.ToMM(c.x), pcbnew.ToMM(c.y)),
                "box": (x0, y0, x1, y1), "smd": pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD,
                "area": (x1 - x0) * (y1 - y0),
            })

PAD_COPPER = cu[0].copy()          # F.Cu pad copper only, for the near-pad penalty
RD = int(cceil((CLR + SIG_W / 2) / P))
dil = np.zeros((NL, NY, NX), dtype=np.int32)
# No via may sit on or touch a pad (PCBWay: solder drains down a via in a pad).
PAD_ALL = (cu[0] != 0) | (cu[1] != 0)
VIA_PAD_GAP = float(os.environ.get("VIA_PAD_GAP", "0.1"))   # mm, via ring edge to pad edge
_PADBLK = {}


def pad_block(vd):
    if vd not in _PADBLK:
        _PADBLK[vd] = dilate(PAD_ALL, int(cceil((vd / 2 + VIA_PAD_GAP) / P)))
    return _PADBLK[vd]


CUR_REC = None      # list collecting the copper of the net being committed (for rip-up)


def add_copper(l, mask, owner):
    ys, xs = np.nonzero(mask)
    if len(ys) == 0:
        return
    y0, y1 = max(ys.min() - RD - 1, 0), min(ys.max() + RD + 2, NY)
    x0, x1 = max(xs.min() - RD - 1, 0), min(xs.max() + RD + 2, NX)
    sub = mask[y0:y1, x0:x1]
    if CUR_REC is not None:
        CUR_REC.append((l, y0, x0, sub.copy()))
    apply_sub(l, y0, x0, sub, owner)


def apply_sub(l, y0, x0, sub, owner):
    y1, x1 = y0 + sub.shape[0], x0 + sub.shape[1]
    cs = cu[l, y0:y1, x0:x1]
    cs[sub & (cs == 0)] = owner
    d = dilate(sub, RD)
    dd = dil[l, y0:y1, x0:x1]
    free = d & (dd == 0)
    clash = d & (dd != 0) & (dd != owner)
    dd[free] = owner
    dd[clash] = -2



for l in range(NL):
    for owner in np.unique(cu[l]):
        if owner != 0:
            add_copper(l, cu[l] == owner, -2 if owner == -1 else int(owner))

edge = np.zeros((NY, NX), dtype=bool)
e = int(cceil((0.3 + SIG_W / 2) / P))
edge[:e, :] = edge[-e:, :] = True
edge[:, :e] = edge[:, -e:] = True
import sys
sys.path.insert(0, HERE)
from placement import COPPER_KEEPOUT as _KO, ISO_RECT as _ISO, ISO_IN_X as _ISOX
iso_mask = np.zeros((NY, NX), dtype=bool)
iso_mask[int(_ISO[1] / P):, int(_ISO[0] / P):int(_ISO[2] / P) + 1] = True
iso_in = erode(iso_mask, 3)
iso_in[:, :int(_ISOX / P)] = False
iso_out = ~dilate(iso_mask, 3)
edge[int(_KO[1] / P) - RD:int(_KO[3] / P) + RD, int(_KO[0] / P) - RD:int(_KO[2] / P) + RD] = True    # under the Zero antenna end
yy, xx = np.mgrid[0:NY, 0:NX]
for f in board.GetFootprints():
    if f.GetReference().startswith("H"):
        hx, hy = to_cell(pcbnew.ToMM(f.GetPosition().x), pcbnew.ToMM(f.GetPosition().y))
        edge |= (xx - hx) ** 2 + (yy - hy) ** 2 <= ((HOLE_R + CLR + SIG_W / 2) / P) ** 2
for l in range(NL):
    dil[l][edge] = -2

if os.environ.get("DUMP_EARLY"):
    print("early dil (180,700):", int(dil[0, 180, 700]), "cu", int(cu[0, 180, 702]))
    raise SystemExit
tracks, vias = [], []
DIRS = [(1, 0, 10), (-1, 0, 10), (0, 1, 10), (0, -1, 10), (1, 1, 14), (1, -1, 14), (-1, 1, 14), (-1, -1, 14)]
PLANE = NX * NY


class Maps(list):
    """Per-layer passable maps, plus .strict: cells where the full track width fits."""

    def __init__(self):
        super().__init__()
        self.strict = []


def maps_for(code, width, d_src=None, c_src=None):
    d_src = dil if d_src is None else d_src
    c_src = cu if c_src is None else c_src
    extra = max(0, int(cceil((width / 2 - SIG_W / 2) / P)))
    nextra = max(0, int(cceil((neck_w(code) / 2 - SIG_W / 2) / P)))
    full, neck = Maps(), []
    region = iso_in if net_name.get(code) in ISO_NETS else iso_out
    for l in range(NL):
        base = ((d_src[l] == 0) | (d_src[l] == code)) & ~edge & region
        own = c_src[l] == code
        wide = erode(base, extra)
        full.strict.append(wide)          # where the full width really fits
        full.append(wide | own)           # searchable (own copper always usable)
        neck.append((erode(base, nextra) & dilate(own, NECK_R)) | own)
    via_r = int(cceil((via_size(code)[0] / 2 - SIG_W / 2) / P))
    via_ok = np.ones((NY, NX), dtype=bool)
    for l in range(NL):
        via_ok &= erode(((d_src[l] == 0) | (d_src[l] == code)) & ~edge & region, via_r)
    via_ok &= ~pad_block(via_size(code)[0])
    return full, neck, via_ok


PAD_ANY = None
NEAR_R = 5          # 0.5 mm
NEAR_COST = 12      # extra cost per step on F.Cu within 0.5 mm of another net's pad


def near_foreign(code):
    global PAD_ANY
    if PAD_ANY is None:
        PAD_ANY = dilate(PAD_COPPER != 0, NEAR_R)
    own = dilate(PAD_COPPER == code, NEAR_R)
    return bytearray((PAD_ANY & ~own).astype(np.uint8).tobytes())


PEN_COST = 80       # rip-up search: cost per cell that crosses another net's copper


def astar(sources, targets, full, neck, via_ok, max_nodes=3_000_000, code=None, pen=None):
    pa = [bytearray((full[l] | neck[l]).astype(np.uint8).tobytes()) for l in range(NL)]
    pb = [bytearray(pen[l].astype(np.uint8).tobytes()) for l in range(NL)] if pen is not None else None
    nf = near_foreign(code) if code is not None else None
    vo = bytearray(via_ok.astype(np.uint8).tobytes())
    tset = set(targets)
    tcells = list({((t % PLANE) % NX, (t % PLANE) // NX) for t in targets})
    if len(tcells) > 64:
        tcells = tcells[::max(1, len(tcells) // 64)]

    def h(x, y):
        best = 1 << 30
        for tx, ty in tcells:
            dx, dy = abs(x - tx), abs(y - ty)
            v = 10 * (dx + dy) - 6 * min(dx, dy)
            if v < best:
                best = v
        return best

    g, parent, heap = {}, {}, []
    for s in sources:
        if s in g:
            continue
        g[s] = 0
        parent[s] = -1
        r = s % PLANE
        heapq.heappush(heap, (h(r % NX, r // NX), 0, s))
    n = 0
    while heap:
        f, gc, cur = heapq.heappop(heap)
        if gc > g.get(cur, 1 << 30):
            continue
        if cur in tset:
            path = []
            while cur != -1:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]
        n += 1
        if n > max_nodes:
            return None
        l, r = divmod(cur, PLANE)
        y, x = divmod(r, NX)
        layer = pa[l]
        mult = LCOST[l]
        for dx, dy, c in DIRS:
            nx_, ny_ = x + dx, y + dy
            if not (0 <= nx_ < NX and 0 <= ny_ < NY):
                continue
            ni = ny_ * NX + nx_
            if not layer[ni]:
                continue
            if dx and dy and not (layer[y * NX + nx_] and layer[ny_ * NX + x]):
                continue
            nxt = l * PLANE + ni
            ng = gc + c * mult
            if nf is not None and l == 0 and nf[ni]:
                ng += NEAR_COST
            if pb is not None and pb[l][ni]:
                ng += PEN_COST
            if ng < g.get(nxt, 1 << 30):
                g[nxt] = ng
                parent[nxt] = cur
                heapq.heappush(heap, (ng + h(nx_, ny_), ng, nxt))
        if vo[r]:
            for l2 in range(NL):
                if l2 != l and pa[l2][r]:
                    other = l2 * PLANE + r
                    ng = gc + VIA_COST
                    if ng < g.get(other, 1 << 30):
                        g[other] = ng
                        parent[other] = cur
                        heapq.heappush(heap, (ng + h(x, y), ng, other))
    return None


def add_via(code, x, y):
    vias.append((code, x, y))
    vm = np.zeros((NY, NX), dtype=bool)
    vm[y, x] = True
    vm = dilate(vm, int(cceil(via_size(code)[0] / 2 / P)))
    for l in range(NL):
        add_copper(l, vm, code)


def emit_run(code, run):
    l, w = run[0][0], run[0][3]
    corners = [run[0]]
    for i in range(1, len(run) - 1):
        d1 = (run[i][1] - run[i - 1][1], run[i][2] - run[i - 1][2])
        d2 = (run[i + 1][1] - run[i][1], run[i + 1][2] - run[i][2])
        if d1 != d2:
            corners.append(run[i])
    corners.append(run[-1])
    for a, b in zip(corners, corners[1:]):
        tracks.append((code, l, a[1], a[2], b[1], b[2], w))


def commit(code, path, width, full):
    pts = []
    for idx in path:
        l, r = divmod(idx, PLANE)
        x, y = r % NX, r // NX
        strict = getattr(full, "strict", full)
        pts.append((l, x, y, width if strict[l][y, x] else min(width, neck_w(code))))
    masks = {}
    for l, x, y, w in pts:
        masks.setdefault((l, w), np.zeros((NY, NX), dtype=bool))[y, x] = True
    # Each step between two cells on the same layer is drawn at the NARROWER of the two
    # cell widths, so a wide trace never pokes into a neck-down zone. Consecutive steps
    # in the same direction and width are merged into one track segment.
    new_vias = []
    seg = None                     # [layer, x0, y0, x1, y1, dx, dy, w]
    for a, b in zip(pts, pts[1:]):
        if a[0] != b[0]:
            new_vias.append((b[1], b[2]))
            if seg:
                tracks.append((code, seg[0], seg[1], seg[2], seg[3], seg[4], seg[7]))
                seg = None
            continue
        dx, dy, w = b[1] - a[1], b[2] - a[2], min(a[3], b[3])
        if seg and seg[5] == dx and seg[6] == dy and seg[7] == w:
            seg[3], seg[4] = b[1], b[2]
        else:
            if seg:
                tracks.append((code, seg[0], seg[1], seg[2], seg[3], seg[4], seg[7]))
            seg = [a[0], a[1], a[2], b[1], b[2], dx, dy, w]
    if seg:
        tracks.append((code, seg[0], seg[1], seg[2], seg[3], seg[4], seg[7]))
    # +0.05 mm: diagonal segments run between cell centres, so rasterise them slightly wide
    for (l, w), m in masks.items():
        add_copper(l, dilate(m, int(cceil((w / 2 + 0.05) / P))), code)
    for x, y in new_vias:
        add_via(code, x, y)


def pad_cells(p):
    x, y = p["cell"]
    return [l * PLANE + y * NX + x for l in p["layers"]]


# ---------------------------------------------------------------- GND fan-out
t0 = time.time()
fan_fail = []
gnd_pads = pads_by_net.get(GND, [])
gnd_linked = np.zeros((NY, NX), dtype=bool)


def box_cells(p):
    x0, y0, x1, y1 = p["box"]
    a, b = to_cell(x0, y0)
    c_, d = to_cell(x1, y1)
    return a, b, c_, d


for p in gnd_pads:
    if not p["smd"]:
        a, b, c_, d = box_cells(p)
        gnd_linked[b:d + 1, a:c_ + 1] = True

_ep_done = set()
for p in gnd_pads:
    if not p["smd"] or p["area"] < 4.0:
        continue
    if (p["ref"], p["pad"]) in _ep_done:
        p["done"] = True
        continue
    _ep_done.add((p["ref"], p["pad"]))
    x0, y0, x1, y1 = p["box"]
    for vx in np.arange(x0 + 0.6, x1 - 0.5, 1.2):
        for vy in np.arange(y0 + 0.6, y1 - 0.5, 1.2):
            add_via(GND, *to_cell(vx, vy))
    a, b, c_, d = box_cells(p)
    gnd_linked[b:d + 1, a:c_ + 1] = True
    p["done"] = True

ZERO = np.zeros((NY, NX), dtype=bool)
for p in gnd_pads:
    if not p["smd"] or p.get("done"):
        continue
    full, neck, via_ok = maps_for(GND, SIG_W)
    a, b, c_, d = box_cells(p)
    own = np.zeros((NY, NX), dtype=bool)
    own[max(b - 4, 0):d + 5, max(a - 4, 0):c_ + 5] = True
    cx, cy = p["cell"]
    win = np.zeros((NY, NX), dtype=bool)
    win[max(cy - 40, 0):cy + 41, max(cx - 40, 0):cx + 41] = True
    pad_own = np.zeros((NY, NX), dtype=bool)
    pad_own[b:d + 1, a:c_ + 1] = True
    linked_t = np.nonzero((gnd_linked & win & ~pad_own).ravel())[0].tolist()
    vias_t = np.nonzero((via_ok & win & ~own).ravel())[0].tolist()
    path = None
    for tset_ in (linked_t, linked_t + vias_t):           # prefer an exposed pad or THT GND pad
        if tset_:
            path = astar(pad_cells(p)[:1], tset_, [full[0], ZERO, ZERO], [neck[0], ZERO, ZERO], ZERO,
                         max_nodes=40000)
        if path and (tset_ is linked_t) and len(path) > 25:
            path = None                                    # too long a detour; use a via instead
        if path:
            break
    if not path:
        fan_fail.append(f"{p['ref']}.{p['pad']}")
        continue
    commit(GND, path, SIG_W, full)
    end = path[-1] % PLANE
    if not gnd_linked.ravel()[end]:
        add_via(GND, end % NX, end // NX)
    gnd_linked[b:d + 1, a:c_ + 1] = True
    for idx in path:
        r = idx % PLANE
        gnd_linked[r // NX, r % NX] = True
print(f"GND fan-out {time.time() - t0:.0f}s; failed: {fan_fail}", flush=True)
# ---------------------------------------------------------------- GND as a routed net
# The pours break into islands where routing is dense, so every GND pad is also joined by
# 0.2 mm tracks and vias. The pours then add copper on top of a net that is already complete.
gnd_unreached0 = []
_gp = pads_by_net.get(GND, [])
if os.environ.get("GND_LAST"):
    # With vias kept off pads, GND tracks laid first fence in the chip pins. Route GND after
    # the other nets instead (the second GND stage below).
    gnd_unreached0 = ["deferred"]
    # Pads named in GND_EARLY (for example "C9.2,C12.2") get boxed in by later routing, so they
    # are joined to a through-hole GND pad now, by track, before any other net is routed.
    _early = [s for s in os.environ.get("GND_EARLY", "").split(",") if s]
    _tht = [c for q in _gp if not q["smd"] for c in pad_cells(q)]
    for q in _gp:
        if f"{q['ref']}.{q['pad']}" not in _early:
            continue
        _full, _neck, _vok = maps_for(GND, SIG_W)
        _path = astar(pad_cells(q), _tht, _full, _neck, _vok, code=GND)
        if _path:
            commit(GND, _path, SIG_W, _full)
            _tht = _tht + _path
        print(f"  GND early {q['ref']}.{q['pad']}: {'ok' if _path else 'FAILED'}", flush=True)
elif _gp:
    CUR_REC = None
    _tree = pad_cells(_gp[0])
    _rem = list(_gp[1:])
    while _rem:
        _full, _neck, _vok = maps_for(GND, SIG_W)
        _targets = [c for q in _rem for c in pad_cells(q)]
        _path = astar(_tree, _targets, _full, _neck, _vok, code=GND)
        if not _path:
            gnd_unreached0 = [f"{q['ref']}.{q['pad']}" for q in _rem]
            break
        commit(GND, _path, SIG_W, _full)
        _hit = _path[-1]
        _got = next(q for q in _rem if _hit in pad_cells(q))
        _rem.remove(_got)
        _tree = _tree + _path + pad_cells(_got)
print(f"GND routed first; pads not reached: {gnd_unreached0}  ({time.time() - t0:.0f}s)", flush=True)

BASE_CU, BASE_DIL = cu.copy(), dil.copy()     # pads, edges and GND fan-out: never ripped up
NET_REC = {}


def rebuild():
    cu[:] = BASE_CU
    dil[:] = BASE_DIL
    for code, recs in NET_REC.items():
        for l, y0, x0, sub in recs:
            apply_sub(l, y0, x0, sub, code)


def rip(code):
    global tracks, vias
    NET_REC.pop(code, None)
    tracks = [t for t in tracks if t[0] != code]
    vias = [v for v in vias if v[0] != code]

# ---------------------------------------------------------------- nets
order = []
for code, pads in pads_by_net.items():
    name = net_name[code]
    if code == GND or len(pads) < 2:
        continue
    xs = [p["cell"][0] for p in pads]
    ys = [p["cell"][1] for p in pads]
    fine = any(p["ref"] in FINE_PITCH for p in pads)
    rank = 0 if fine else {"Power": 1, "Motor": 1, "Rail": 2}.get(net_class(name), 3)
    order.append((rank, (max(xs) - min(xs)) + (max(ys) - min(ys)), code))
order.sort()

def route_net(code):
    name = net_name[code]
    if os.environ.get("DUMP_AT") == name:
        np.savez_compressed(os.path.join(HERE, "grid_dump.npz"), cu=cu, dil=dil, edge=edge)
        raise SystemExit("dumped at " + name)
    pads = pads_by_net[code]
    ok_all = False
    for width in dict.fromkeys(WIDTHS.get(net_class(name), (SIG_W,))):
        full, neck, via_ok = maps_for(code, width)
        tree = pad_cells(pads[0])
        remaining = list(pads[1:])
        legs = []
        ok_all = True
        while remaining:
            targets = [c for p in remaining for c in pad_cells(p)]
            path = astar(tree, targets, full, neck, via_ok, code=code)
            if not path:
                ok_all = False
                print(f"    {name} w={width}: cannot reach {[p['ref'] + '.' + p['pad'] for p in remaining]}", flush=True)
                break
            legs.append(path)
            hit = path[-1]
            reached = next(p for p in remaining if hit in pad_cells(p))
            remaining.remove(reached)
            tree = tree + path + pad_cells(reached)
        if ok_all:
            global CUR_REC
            CUR_REC = []
            for pth in legs:
                commit(code, pth, width, full)
            NET_REC[code] = CUR_REC
            CUR_REC = None
            break
    print(f"  {name:18s} {'ok' if ok_all else 'FAILED'}  ({time.time() - t0:.0f}s)", flush=True)
    return ok_all


def blockers(code):
    """Route ignoring other routed nets (crossing them costs extra); return the nets in the way."""
    name = net_name[code]
    width = SIG_W if net_class(name) == "Default" else WIDTHS[net_class(name)][-1]
    full, neck, via_ok = maps_for(code, width, BASE_DIL, BASE_CU)
    pen = [~(((dil[l] == 0) | (dil[l] == code))) for l in range(NL)]
    # nets protected after a recent rip-up are hard obstacles here, so two nets cannot keep
    # ripping each other out of the same gap
    hard = [np.zeros((NY, NX), dtype=bool) for _ in range(NL)]
    for c, until in PROTECT.items():
        if until > STEP_NO and c in NET_REC and c != code:
            for l, y0, x0, sub in NET_REC[c]:
                hard[l][y0:y0 + sub.shape[0], x0:x0 + sub.shape[1]] |= sub
    any_hard = np.zeros((NY, NX), dtype=bool)
    for l in range(NL):
        hard[l] = dilate(hard[l], RD + 2)
        full[l] &= ~hard[l]
        neck[l] &= ~hard[l]
        any_hard |= hard[l]
    via_ok &= ~any_hard
    pads = pads_by_net[code]
    tree = pad_cells(pads[0])
    remaining = list(pads[1:])
    cells = []
    while remaining:
        targets = [c for p in remaining for c in pad_cells(p)]
        path = astar(tree, targets, full, neck, via_ok, code=code, pen=pen)
        if not path:
            return None
        cells += path
        hit = path[-1]
        reached = next(p for p in remaining if hit in pad_cells(p))
        remaining.remove(reached)
        tree = tree + path + pad_cells(reached)
    found = set()
    r = RD + int(cceil(max(WIDTHS.get(net_class(name), (SIG_W,))) / 2 / P)) + int(cceil(VIA_D / 2 / P))
    for l in range(NL):
        m = np.zeros((NY, NX), dtype=bool)
        for idx in cells:
            ll, rr = divmod(idx, PLANE)
            if ll == l:
                m[rr // NX, rr % NX] = True
        if m.any():
            found |= {int(v) for v in np.unique(cu[l][dilate(m, r)]) if v > 0}
    found -= {code, GND}
    return {c for c in found if c in NET_REC and net_name[c] not in FIXED}


from collections import Counter, deque

# Short local nets on the motor driver: routed first and never ripped up afterwards.
FIXED = {"+3V3"}          # many-pin logic rail: route first, never rip up
_prio = [net_code[n] for n in list(FIXED) + os.environ.get("PRIORITY", "").split(",") if n in net_code]
_prio = list(dict.fromkeys(_prio))
queue = deque(_prio + [c for _, _, c in order if c not in _prio])
rips = Counter()
PROTECT = {}
STEP_NO = 0
failed = []
steps = 0
while queue and steps < 900:
    steps += 1
    STEP_NO = steps
    code = queue.popleft()
    if code in NET_REC or route_net(code):
        continue
    if rips[code] >= 10:
        failed.append(net_name[code])
        continue
    rips[code] += 1
    blk = blockers(code)
    if not blk:
        failed.append(net_name[code])
        continue
    print(f"    rip-up for {net_name[code]}: {sorted(net_name[c] for c in blk)}", flush=True)
    for c in blk:
        rip(c)
        rips[c] += 1
    rebuild()
    if route_net(code):
        PROTECT[code] = steps + 25
    else:
        queue.append(code)
    for c in blk:
        queue.appendleft(c)
failed += [net_name[c] for c in queue if c not in NET_REC]
failed = sorted(set(n for n in failed if net_code[n] not in NET_REC))

# ---------------------------------------------------------------- GND as a routed net
# The pours break into islands where routing is dense, so every GND pad is also joined by
# 0.2 mm tracks and vias. The pours then add copper on top of a net that is already complete.
gnd_unreached = []
_gp = pads_by_net.get(GND, [])
if _gp and gnd_unreached0:
    CUR_REC = None
    # Pad by pad: join each GND pad to the growing GND tree. A pad that cannot be joined yet is
    # tried again after the others, and one boxed-in pad no longer stops the rest.
    _tree = pad_cells(_gp[0])
    _rem = list(_gp[1:])
    _progress = True
    while _rem and _progress:
        _progress = False
        for q in list(_rem):
            _full, _neck, _vok = maps_for(GND, SIG_W)
            _path = astar(pad_cells(q), _tree, _full, _neck, _vok, code=GND, max_nodes=600000)
            if not _path:
                continue
            commit(GND, _path, SIG_W, _full)
            _rem.remove(q)
            _tree = _tree + _path + pad_cells(q)
            _progress = True
    gnd_unreached = [f"{q['ref']}.{q['pad']}" for q in _rem]
print(f"GND routed as a net; pads not reached: {gnd_unreached}  ({time.time() - t0:.0f}s)", flush=True)

# ---------------------------------------------------------------- checkpoint
import pickle
with open(os.path.join(HERE, "route_state.pkl"), "wb") as fh:
    pickle.dump({"tracks": tracks, "vias": vias, "failed": failed}, fh)

# ---------------------------------------------------------------- GND stitching
# Tie the top and bottom GND pours together on a 2.5 mm grid wherever a via fits.
_full, _neck, _vok = maps_for(GND, SIG_W)
HOLES_ALL = []                 # (x cell, y cell, radius mm) of every drilled hole and via
for _fp in board.GetFootprints():
    for _pd in _fp.Pads():
        if _pd.GetDrillSize().x > 0:
            _c = _pd.GetPosition()
            _x, _y = to_cell(pcbnew.ToMM(_c.x), pcbnew.ToMM(_c.y))
            HOLES_ALL.append((_x, _y, pcbnew.ToMM(_pd.GetDrillSize().x) / 2))
HOLES_ALL += [(x, y, via_size(_c)[1] / 2) for _c, x, y in vias]
_vr = int(cceil((VIA_D / 2 + CLR + 0.05) / P))
_n = 0
for gy in np.arange(2.0, H - 1.9, 2.5):
    for gx in np.arange(2.0, W - 1.9, 2.5):
        cx, cy = to_cell(OX + gx, OY + gy)
        y0, y1, x0, x1 = max(cy - _vr, 0), cy + _vr + 1, max(cx - _vr, 0), cx + _vr + 1
        # via must sit in open area: nothing but free space or GND in a margin around it
        near_hole = any(math.hypot(hx - cx, hy - cy) * P < hr + 0.15 + 0.35
                        for hx, hy, hr in HOLES_ALL)
        if not near_hole and _vok[cy, cx] and all(((cu[l, y0:y1, x0:x1] == 0) | (cu[l, y0:y1, x0:x1] == GND)).all() for l in range(NL)):
            add_via(GND, cx, cy)
            _vok = _vok & ~dilate((xx == cx) & (yy == cy), int(cceil((VIA_D + CLR) / P)))
            _n += 1
print(f"GND stitching vias: {_n}", flush=True)

# ---------------------------------------------------------------- write board
nets = board.GetNetInfo()
for code, l, x0, y0, x1, y1, w in tracks:
    t = pcbnew.PCB_TRACK(board)
    t.SetStart(pcbnew.VECTOR2I(mm(OX + x0 * P), mm(OY + y0 * P)))
    t.SetEnd(pcbnew.VECTOR2I(mm(OX + x1 * P), mm(OY + y1 * P)))
    t.SetWidth(mm(w))
    t.SetLayer(LAYERS[l])
    t.SetNet(nets.GetNetItem(code))
    board.Add(t)
seen = set()
for code, x, y in vias:
    if (x, y) in seen:
        continue
    seen.add((x, y))
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(pcbnew.VECTOR2I(mm(OX + x * P), mm(OY + y * P)))
    v.SetWidth(mm(via_size(code)[0]))
    v.SetDrill(mm(via_size(code)[1]))
    v.SetNet(nets.GetNetItem(code))
    board.Add(v)


def pour(layer):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer)
    z.SetNet(board.FindNet("GND"))
    z.SetLocalClearance(mm(0.25))
    z.SetMinThickness(mm(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(mm(0.3))
    z.SetThermalReliefSpokeWidth(mm(0.4))
    o = z.Outline()
    o.NewOutline()
    for x, y in ((0.5, 2.5), (2.5, 0.5), (W - 2.5, 0.5), (W - 0.5, 2.5),
                 (W - 0.5, H - 2.5), (W - 2.5, H - 0.5), (2.5, H - 0.5), (0.5, H - 2.5)):
        o.Append(mm(OX + x), mm(OY + y))
    board.Add(z)


for lid in (pcbnew.F_Cu, pcbnew.B_Cu):
    pour(lid)
pcbnew.ZONE_FILLER(board).Fill(board.Zones())
board.Save(PCB)
print(f"tracks {len(tracks)}, vias {len(seen)}; failed nets ({len(failed)}): {failed}; GND fan-out failures: {fan_fail}")
print(f"total {time.time() - t0:.0f}s")
