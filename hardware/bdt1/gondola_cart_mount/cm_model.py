"""Gondola to OpenBuilds C-Beam cart mount: the model. PRIMARY = the standard C-Beam Gantry Plate (77.15 x 77.15 x 6)
that rides INSIDE the C-beam on four mini V wheels (owner's cart). The XLarge version is kept in xlarge_variant/.
Units mm. Axes are the gondola's local axes (../basket_gondola_print/gondola_print.py):
  x out from the front face of the hanger (x = 0, which is 55.1 from the wall face), y along the track, z up from the basket floor.
Plate axes (cart_patterns.py): u along the beam = local z, v across the beam = local y.
Other folders are only read. Nothing here has been printed, fitted or tested. EST = estimate, NV = not verified.

Parts made here
  hanger_std   cart hanger for the standard plate. Fixed from the FRONT with four M5 x 10 button head screws, heads sunk in
               counterbores, into four of the plate's own M5 tapped holes. The gondola back wall then covers the four heads.
  tub_cart     the gondola tub with the back changed for this mount (narrow hook, lock screw hole, two key ribs, no thumb screw).
               It is the same solid as in xlarge_variant/.
"""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
for _d in ("basket_gondola_print", "wall_lift"): sys.path.append(HERE + "/../" + _d)
import numpy as np
import gondola_long as G                  # the gondola of ../basket_gondola_print, longer and without the roof arm (that folder is only read)
import lift_design as L                   # read only
import cart_patterns as P
from manifold3d import Manifold, CrossSection, JoinType
box, cs, ext_x, ext_y, ext_z, rod_x, rod_y, rod_z, rrect = G.box, G.cs, G.ext_x, G.ext_y, G.ext_z, G.rod_x, G.rod_y, G.rod_z, G.rrect

# ---------------------------------------------------------------- where the plate is
X_BEAM_FRONT = G.X_RAIL_FRONT             # -15.1: open face of the C-beam, 40 from the wall
X_WHEEL = G.X_WALL + 30.0                 # wheel plane: the V grooves on the inside of the two legs are 10 below the open face
MINI_OD, MINI_W = 15.23, 8.8              # mini V wheel (seller listings). NV on the owner's wheels
SPACER = 6.0                              # 6 aluminium spacer and 6 eccentric spacer between plate and wheel (Ooznest MS-003 set list)
STANDOFF = (X_WHEEL + MINI_W / 2 + SPACER) - X_BEAM_FRONT      # plate back above the beam open face = 0.4. EST: derived, not measured
PLATE_T = 6.0
T = round(-(X_BEAM_FRONT + STANDOFF + PLATE_T), 3)             # hanger thickness that keeps the hanger face at 55.1 from the wall = 8.7
XP = -T                                   # plate outside (room side) face
XPB = XP - PLATE_T                        # plate back face
# plate centre height on the gondola: the plate top edge is where the XLarge plate top edge was, so the top stop does not move
ZC = round(G.ZPC + 62.5 - P.STD["size_u"] / 2, 3)             # 15.207
CLEAT = G.HANG_Z[1]                       # top front edge of the cleat (16.282), unchanged: 1.1 above the plate centre
HOOK_HY = 14.0                            # hook half width at its tip. Root is 8 wider each side (45 deg ends)
NOTCH_CL = 0.5                            # hook to the sides of the notch
TOP_EDGE = 2.0                            # hanger stops this far short of the plate top edge (the stop pad and switch meet the plate)
Z_BOT = -44.0                             # hanger bottom: below the plate, so the tub's foot tab has a face to bear on
HY = 39.0                                 # hanger half width (plate 38.575)
FIX_UV = [(10.0, 30.0), (10.0, -30.0), (-10.0, 30.0), (-10.0, -30.0)]     # four of the plate's M5 tapped holes (u, v)
M5_LEN, M5_HEAD = 10.0, (9.5, 2.75)       # M5 x 10 button head (ISO 7380): head diameter, head height
CB_D, CB_DEPTH, M5_HOLE = 10.4, 4.0, 5.5  # counterbore in the hanger front, and the clearance hole
WHEEL_POCKET = (13.5, 2.2)                # pocket in the hanger back over each wheel screw head: diameter, depth
NB_POCKET = (11.2, 2.2)                   # pocket over each nut block screw head
NB_UV = [(-10.0, 10.0), (-10.0, -10.0)]   # nut block holes assumed used; (0, +/-10) also get a pocket
# lock screw: M3 x 30 from the top of the hook, straight down, into an M3 nut held in the hanger
LOCK_X = -4.0
LOCK_LEN, LOCK_HEAD = 30.0, (5.5, 3.0)
LOCK_SINK, LOCK_BORE = 6.5, 5.9             # the head sits this far down a bore in the hook top, so it cannot be seen from the side
LOCK_NUT_Z = (0.0, 2.7)
KEY_Y, KEY_Z, KEY_H = (7.5, 10.5), (-9.0, 1.0), 2.0
RHO = 1.07
def uv2yz(u, v, zc=None): return v, (ZC if zc is None else zc) + u


# ---------------------------------------------------------------- cuts
def notch():
    """the cut for the hook: a V sided slot above the 45 degree cleat face. Behind x = -8 the slot runs straight back to the plate."""
    k = 8.0 / 8.5
    hw = lambda x: HOOK_HY + (max(x, -8.0) + 8.0) * k + NOTCH_CL
    plan = cs([(0.01, -hw(0.01)), (0.01, hw(0.01)), (-8.0, hw(-8.0)), (-T - 0.1, hw(-8.0)), (-T - 0.1, -hw(-8.0)), (-8.0, -hw(-8.0))])
    above = cs([(-T - 0.2, CLEAT - 8.1), (-8.1, CLEAT - 8.1), (0.1, CLEAT + 0.1), (0.1, 300.0), (-T - 0.2, 300.0)])
    return ext_z(plan, -60.0, 300.0) ^ ext_y(above, -45.0, 45.0)


def lock_cuts():
    ch = box(-T - 0.1, LOCK_X + 1.75, -1.75, 1.75, LOCK_NUT_Z[0] - 5.0, 60.0)
    nut = box(-T - 0.1, LOCK_X + 2.9, -2.85, 2.85, *LOCK_NUT_Z)
    return ch + nut


def key_grooves():
    m = Manifold()
    for s in (1, -1):
        a, b = KEY_Y[0] - KEY_H - 0.3, KEY_Y[1] + KEY_H + 0.3
        d = KEY_H + 0.3
        m += ext_z(cs([(0.01, s * a), (0.01, s * b), (-d, s * (b - d)), (-d, s * (a + d))]), KEY_Z[0] - 1.0, KEY_Z[1] + 9.0)
    return m


def key_ribs():
    m = Manifold()
    for s in (1, -1):
        m += ext_z(cs([(0.2, s * (KEY_Y[0] - KEY_H)), (0.2, s * (KEY_Y[1] + KEY_H)), (-KEY_H, s * KEY_Y[1]), (-KEY_H, s * KEY_Y[0])]), *KEY_Z)
    return m


# ---------------------------------------------------------------- magnet pockets (top catch of ../wall_lift_v2)
# The lift parks the empty gondola at the top on one 8 x 3 disc magnet on the hanger top, left ear, under a loose steel screw head.
# Lift model: axis 50.5 from the wall (4.1 from the hanger back), 31 off the centre line, magnet top face 3 above the hanger top face.
MAG_D, MAG_T, MAG_T2 = 8.0, 3.0, 5.0        # disc magnet; the 5 thick one is the fallback if 8 x 3 is too weak
MAG_X, MAG_Y = -T + 4.1, 31.0                # pocket axis. Left ear is -y (lift catch), right ear +y (spare)
MAG_TOP = 3.0                                # magnet top face above the hanger top face: what the lift model expects
MAG_POCKET_D = 8.1                           # EST for ASA, hole axis lying flat in the print: light press, then glue
MAG_BOSS = 2.5                               # boss above the hanger top face around each pocket; the magnet stands 0.5 above it
MAG_BOSS_HY = 6.5
MAG_SPACER = (7.8, MAG_T2 - MAG_T)           # printed disc under the 3 thick magnet
def z_hanger_top(): return ZC + P.STD['size_u'] / 2 - TOP_EDGE
def z_mag_floor(): return z_hanger_top() + MAG_TOP - MAG_T2      # 2 below the hanger top face: pocket is 5 deep below the magnet top face
def mag_bosses():
    zt = z_hanger_top(); m = Manifold()
    for s in (1, -1): m += box(-T, 0.0, s * MAG_Y - MAG_BOSS_HY, s * MAG_Y + MAG_BOSS_HY, zt - 3.0, zt + MAG_BOSS)
    return m
def mag_pockets():
    """round pocket, open to the plate side because the wall there would be 0.05: the plate closes it. Front wall 0.55 at the thinnest point."""
    zf = z_mag_floor(); zt = z_hanger_top() + MAG_BOSS + 0.1; r = MAG_POCKET_D / 2; m = Manifold()
    for s in (1, -1): m += rod_z(r, MAG_X, s * MAG_Y, zf, zt) + box(-T - 0.1, MAG_X, s * MAG_Y - r, s * MAG_Y + r, zf, zt)
    return m
def magnet(side=-1, t=None):
    """side -1 = left ear (the lift's catch), +1 = right ear (spare). Top face always MAG_TOP above the hanger top."""
    t = MAG_T if t is None else t; z1 = z_hanger_top() + MAG_TOP
    return rod_z(MAG_D / 2, MAG_X, side * MAG_Y, z1 - t, z1)
def mag_spacer(side=-1):
    return rod_z(MAG_SPACER[0] / 2, MAG_X, side * MAG_Y, z_mag_floor(), z_mag_floor() + MAG_SPACER[1])


# ---------------------------------------------------------------- hanger for the standard plate
def hanger_std():
    p = P.STD; hu = p["size_u"] / 2
    m = ext_x(cs(rrect(-HY, HY, Z_BOT, ZC + hu - TOP_EDGE, 4.6)), -T, 0.0)
    m += mag_bosses()
    m -= notch() + mag_pockets()
    for u, v in FIX_UV:                                                            # counterbored from the front: head 1.25 below the face
        y, z = uv2yz(u, v)
        m -= rod_x(M5_HOLE / 2, y, z, -T - 0.1, 0.1) + rod_x(CB_D / 2, y, z, -CB_DEPTH, 0.1)
    for u, v in p["wheel_fixed"] + p["wheel_ecc"]:                                 # room for the wheel screw heads
        y, z = uv2yz(u, v); m -= rod_x(WHEEL_POCKET[0] / 2, y, z, -T - 0.1, -T + WHEEL_POCKET[1])
    for u, v in NB_UV + [(0.0, 10.0), (0.0, -10.0)]:                               # room for the nut block screw heads, either pair
        y, z = uv2yz(u, v); m -= rod_x(NB_POCKET[0] / 2, y, z, -T - 0.1, -T + NB_POCKET[1])
    m -= lock_cuts() + key_grooves()
    return m


# ---------------------------------------------------------------- gondola tub, cart mount version (same solid as xlarge_variant)
def tub_cart():
    """G.make_body with the back changed. Everything at x > 3 (inside, floor, sill, belly) is the same solid."""
    m = ext_y(G.body_section(), -G.HY, G.HY)
    e = HOOK_HY + G.BEVEL
    m += ext_y(cs(G.HOOK), -e, e) ^ ext_z(cs([(0.5, -e), (0.5, e), (-G.BEVEL, HOOK_HY), (-G.BEVEL, -HOOK_HY)]), 0, 60)   # narrow hook, 45 deg ends
    zt = G.THUMB_Z - 9.5; top = G.ZB + G.RB + 1                                    # foot tab kept as a bearing face; no hole, no thumb screw
    m += ext_x(cs([(-12 - (top - zt), top), (-12, zt), (12, zt), (12 + (top - zt), top)]).offset(-1.5, JoinType.Round).offset(1.5, JoinType.Round), 0, G.W_BACK)
    m += key_ribs()
    m -= rod_z(1.7, LOCK_X, 0.0, CLEAT - 10.0, G.HOOK_Z1 + 1.0) + rod_z(LOCK_BORE / 2, LOCK_X, 0.0, G.HOOK_Z1 - LOCK_SINK, G.HOOK_Z1 + 1.0)   # 3.4 hole and head bore for the M3 lock screw
    for sy in (1, -1):
        m += G.boss(*G.BOSS["back"], G.W_BACK - 0.2, sy) + G.boss(*G.BOSS["front"], G.X_FRONT - 3.0, sy) + G.boss(*G.BOSS["top"], G.W_BACK - 0.2, sy)
        b = G.BWIN
        m -= ext_x(cs(rrect(b[0] if sy > 0 else -b[1], b[1] if sy > 0 else -b[0], b[2], b[3], 5)), -1, G.W_BACK + 2)
        m -= box(8, 12, min(sy * 30, sy * 48), max(sy * 30, sy * 48), -3.4, 1.0)
    x0, x1, h = G.SLOT; xm = (x0 + x1) / 2; tip = h + (x1 - x0) / 2
    through = ext_y(cs([(x0, -3.4), (x1, -3.4), (x1, 9), (x0, 9)]), -tip - 1, tip + 1)
    m -= through ^ ext_z(cs([(x0, -h), (xm, -tip), (x1, -h), (x1, h), (xm, tip), (x0, h)]), -5, 10)
    for xa, ys in G.DRIPS:
        for y in ys: m -= box(xa, xa + 14, y - 2.5, y + 2.5, G.ZB - 1, G.ZB + G.SKIN + 0.5)
    return m


HANGER, TUB = hanger_std(), tub_cart()
GONDOLA = dict(G.ASM); GONDOLA["tub"] = TUB                                         # the gondola with the new tub
def gondola_all():
    m = Manifold()
    for v in GONDOLA.values(): m += v
    return m


# ---------------------------------------------------------------- bought parts and the beam, for checks and pictures
def plate_solid(holes=True, zc=None):
    p = P.STD; zc = ZC if zc is None else zc
    hu, hv = p["size_u"] / 2, p["size_v"] / 2
    m = ext_x(cs(rrect(-hv, hv, zc - hu, zc + hu, p["corner_r"])), XPB, XP)
    if not holes: return m
    r = p["recess"]; m -= box(XP - r[2], XP + 1, -r[1] / 2, r[1] / 2, zc - r[0] / 2, zc + r[0] / 2)
    def hole(u, v, d, cb=None):
        nonlocal m
        y, z = uv2yz(u, v, zc); m -= rod_x(d / 2, y, z, XPB - 1, XP + 1)
        if cb: m -= rod_x(cb / 2, y, z, XP - p["cb_depth"], XP + 1)
    for u, v in p["clear"] + p["nut"]: hole(u, v, p["d_clear"])
    for u, v in p["tapped"]: hole(u, v, 4.2)
    for u, v in p["wheel_fixed"]: hole(u, v, p["d_wheel"], p["cb_wheel"])
    for u, v in p["wheel_ecc"]: hole(u, v, p["d_ecc"], p["cb_ecc"])
    y, z = uv2yz(-5.0, 0.0, zc); m -= box(XPB - 1, XP + 1, y - 2.55, y + 2.55, z - 7.55, z + 7.55)
    return m


WHEEL_UV = P.STD["wheel_fixed"] + P.STD["wheel_ecc"]
WHEEL_SCREW = 25.0                        # M5 x 25 low profile, head in the plate counterbore (Ooznest MS-003 set list)
def wheels(zc=None):
    """four mini V wheels inside the channel (drawn as plain discs), spacers, and the nyloc nut and screw end behind each. Returns (wheels, spacers, nuts)."""
    zc = ZC if zc is None else zc; w = Manifold(); sp = Manifold(); hw = Manifold()
    for u, v in WHEEL_UV:
        y, z = uv2yz(u, v, zc)
        w += rod_x(MINI_OD / 2, y, z, X_WHEEL - MINI_W / 2, X_WHEEL + MINI_W / 2)
        sp += rod_x(5.0, y, z, X_WHEEL + MINI_W / 2, XPB)
        hw += rod_x(4.6, y, z, X_WHEEL - MINI_W / 2 - 5.0, X_WHEEL - MINI_W / 2) + rod_x(2.5, y, z, XP - 1.5 - WHEEL_SCREW, X_WHEEL - MINI_W / 2 - 5.0)
    return w, sp, hw


def plate_heads(proud=0.4):
    """screw heads on the plate room side: four wheel screws and two nut block screws, 'proud' above the plate face (EST)"""
    m = Manifold()
    for u, v in WHEEL_UV + NB_UV:
        y, z = uv2yz(u, v); m += rod_x(4.75, y, z, XP - 1.5, XP + proud)
    return m


def nut_block(zc=None):
    """stand-off nut block under the plate, in the channel. Returns (block, stand-offs)."""
    zc = ZC if zc is None else zc
    zb = zc + NB_UV[0][0] + 6.5
    blk = box(X_WHEEL - 6.0, X_WHEEL + 6.0, -17.0, 17.0, zb - 16.5, zb + 16.5)
    sps = Manifold()
    for u, v in NB_UV:
        y, z = uv2yz(u, v, zc); sps += rod_x(5.0, y, z, X_WHEEL + 6.0, XPB)
    return blk, sps


def beam(z0=-200.0, z1=200.0):
    xw = G.X_WALL
    return box(xw, xw + 20, -40, 40, z0, z1) + box(xw + 20, xw + 40, -40, -20, z0, z1) + box(xw + 20, xw + 40, 20, 40, z0, z1)
def lead_screw(z0=-200.0, z1=200.0): return rod_z(4.0, X_WHEEL, 0.0, z0, z1)
def wall(z0=-300.0, z1=300.0, hy=400.0): return box(G.X_WALL - 8.0, G.X_WALL, -hy, hy, z0, z1)


def fixing_screws():
    """four M5 x 10 button heads in the hanger counterbores. Returns (heads, shanks)."""
    hd = Manifold(); sh = Manifold()
    for u, v in FIX_UV:
        y, z = uv2yz(u, v)
        hd += rod_x(M5_HEAD[0] / 2, y, z, -CB_DEPTH, -CB_DEPTH + M5_HEAD[1])
        sh += rod_x(2.5, y, z, -CB_DEPTH - M5_LEN, -CB_DEPTH)
    return hd, sh


def lock_screw():
    """M3 x 30 socket head sunk in the hook top, and its nut. Returns (head, shank, nut)."""
    z = G.HOOK_Z1 - LOCK_SINK
    hd = rod_z(LOCK_HEAD[0] / 2, LOCK_X, 0.0, z, z + LOCK_HEAD[1])
    sh = rod_z(1.5, LOCK_X, 0.0, z - LOCK_LEN, z)
    nut = box(LOCK_X - 2.75, LOCK_X + 2.75, -2.75, 2.75, LOCK_NUT_Z[0] + 0.15, LOCK_NUT_Z[0] + 2.55) - rod_z(1.5, LOCK_X, 0, -5, 10)
    return hd, sh, nut


CAP_H = 3.0
def lock_cap():
    """push-in cap over the lock screw head: fills the top of the bore in the hook. 1.5 hole to hook it out with a pin."""
    z = G.HOOK_Z1
    return rod_z(LOCK_BORE / 2 - 0.05, LOCK_X, 0.0, z - CAP_H, z) - rod_z(0.75, LOCK_X, 0.0, z - CAP_H - 1, z + 1)
CAP = lock_cap()


# ---------------------------------------------------------------- print positions
def _pose_hanger(m): return m.transform([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]])      # front face (x = 0) down on the bed
PRINT = dict(
    hanger_std=("Cart hanger, standard plate", HANGER, _pose_hanger, "Front face down. No supports"),
    tub_cart=("Gondola tub, cart mount version", TUB, G.RX(90), "On end, track direction up (as the first tub). No supports"),
    lock_cap=("Cap over the lock screw", CAP, (lambda m: m), "Flat. Print two, one is a spare"),
    mag_spacer=("Spacer under the 8 x 3 magnet", mag_spacer(), (lambda m: m), "Flat. 7.8 diameter x 2. Two in the print file"),
)
def print_pose(k):
    m = PRINT[k][2](PRINT[k][1]); b = m.bounding_box()
    return m.translate([-b[0], -b[1], -b[2]]).set_tolerance(1e-4).simplify(1e-4)


if __name__ == "__main__":
    print("stand-off %.2f, hanger thickness %.2f, plate centre z %.3f, plate x %.1f to %.1f" % (STANDOFF, T, ZC, XPB, XP))
    for k, (n, m, _, _) in PRINT.items():
        b = m.bounding_box(); print("%-11s %-34s %.1f cm3, solid %.0f g, x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f, pieces %d" % (k, n, m.volume() / 1000, m.volume() / 1000 * RHO, b[0], b[3], b[1], b[4], b[2], b[5], len(m.decompose())))
