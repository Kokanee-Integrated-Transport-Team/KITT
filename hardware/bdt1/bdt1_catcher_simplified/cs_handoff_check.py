"""Top hand-off re-checked against the DRAFT gondola (floor slot lengthened, belly opened). Uses the scene, roll model and check
method of ../handoff_check (read only). Writes check_handoff_draft_gondola.json in THIS folder only. EST = estimate.
Run: py -B cs_handoff_check.py"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/"); DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/handoff_check"); sys.path.insert(0, HERE)
from multiprocessing import Pool
import numpy as np
import hc_sim as S
def one(kw): return S.run(**kw)[0]
r = lambda v, n=2: round(float(v), n)


def main():
    import hc_scene as C
    import cs_model as N
    from hc_scene import gap, vol, box, can
    rows = []
    def chk(name, ok, value, note):
        rows.append(dict(name=name, result="pass" if ok is True else ("FAIL" if ok is False else "info"), value=value, note=note)); print("%-5s %s: %s  (%s)" % (rows[-1]["result"], name, value, note), flush=True)
    XW = C.XT
    GON = dict(C.GON); GON["tub"] = C.gl(N.TUB_NEW); GONDOLA = C.union(GON.values()); OLD = C.GONDOLA
    # 1 position, measured on the changed solids (same method as hc_check)
    body = GON["tub"] ^ box(-300, 0, -50, -40, -10, 40); bb = body.bounding_box(); front, sill = bb[3], (body ^ box(bb[3] - 1.5, bb[3] - 1.0, -50, -40, -10, 40)).bounding_box()[5]
    land = (C.P.WALL_STAND ^ box(-58, -50, -3, 3, 0, 40)).bounding_box()
    chk("changed gondola is where the unloader expects it", bool(abs(land[0] - front - 3.3) < 0.1 and abs(land[5] - sill - 3.0) < 0.1), [r(land[0] - front), r(land[5] - sill)], "gap from the land end to the gondola front, land above the sill")
    # 2 the floor section the 2D roll model uses is unchanged outside the slot
    prof = {}
    for y in (30.0, 45.0, 60.0):
        prof["y %g" % y] = [r(vol(N.TUB_NEW ^ N.box(x - 0.5, x + 0.5, y - 0.5, y + 0.5, -10, 12), N.M.TUB ^ N.box(x - 0.5, x + 0.5, y - 0.5, y + 0.5, -10, 12)) - (N.M.TUB ^ N.box(x - 0.5, x + 0.5, y - 0.5, y + 0.5, -10, 12)).volume(), 4) for x in (20, 35, 40.1, 50, 56.5, 70, 76)]
    same = all(abs(v) < 1e-3 for vs in prof.values() for v in vs)
    chk("floor, step, ledge and front edge unchanged where the can rolls (y 30, 45, 60)", same, prof, "volume difference of 1 x 1 floor columns, changed tub against the current tub, mm3. y 30 is the nearest line outside the slot at the seat")
    removed = N.M.TUB - N.TUB_NEW; fl = removed ^ N.box(-10, 90, -80, 80, -3.0, 20)
    v_front = (fl ^ N.box(N.XC - 1.5, 90, -80, 80, -3, 20)).volume(); v_back = (fl ^ N.box(-10, N.EXT_X0 - 0.05, -80, 80, -3, 20)).volume(); v_side = (fl ^ N.box(-10, 90, N.SLOT_H + 0.05, 80, -3, 20)).volume()
    chk("material removed from the floor is all behind the seated can's contact line", bool(v_front < 0.01 and v_back < 0.01 and v_side < 0.01), dict(removed_cm3=r(removed.volume() / 1000), floor_part_cm3=r(fl.volume() / 1000), floor_cut_x=[N.EXT_X0, N.SLOT_X0], floor_cut_half_width=N.SLOT_H,
        removed_outside_that_box_mm3=r(v_front + v_back + v_side, 3)), "the floor cut ends %.1f on the wall side of the contact line at %.1f, where the finger slot already begins. The belly cut is below the floor" % (N.XC - N.SLOT_X0, N.XC))
    # 3 can path on the changed solids
    res, path = S.run(); path = [(x - XW, z) for t, x, z in path]; pts = path[::60] + [path[-1]]
    ov = max(vol(can(x, z, 0, 0, 32.9), GONDOLA) for x, z in pts); ov_old = max(vol(can(x, z, 0, 0, 32.9), OLD) for x, z in pts)
    chk("can path, %d positions, passes through nothing on the changed gondola" % len(pts), bool(ov < 0.5), [r(ov, 3), r(ov_old, 3)], "largest overlap mm3: changed gondola, current gondola")
    # 4 floor under the can over the slot: the can at rest on the floor profile, lowered 0.6; floor met at each end, changed tub against the current tub
    G = N.G; worst = {}; diff = 0.0; halves = lambda t: (t ^ N.box(-20, 90, 0, 200, -30, 30), t ^ N.box(-20, 90, -200, 0, -30, 30)); new_h, old_h = halves(N.TUB_NEW), halves(N.M.TUB)
    for yo, yaw in ((0.0, 0.0), (6.0, 0.0), (8.0, 0.0), (6.0, 3.0)):
        m = 1e9; mo = 1e9
        for x in np.arange(N.XC - 2.0, 76.1, 2.0):
            c = N.rod_y(33.1, 0, 0, -61.5, 61.5).rotate((0, 0, yaw)).translate((float(x), yo, G.can_z(float(max(x, N.XC))) - 0.6))
            a = [vol(c, h) for h in new_h]; b = [vol(c, h) for h in old_h]; m = min(m, *a); mo = min(mo, *b); diff = max(diff, abs(a[0] - b[0]), abs(a[1] - b[1]))
        worst["can %g off, turned %g deg" % (yo, yaw)] = dict(changed=r(m, 2), current=r(mo, 2))
    chk("floor under each half of the can at every position over the slot", bool(all(v["changed"] > 0.5 and v["changed"] == v["current"] for k, v in worst.items() if "turned 0" in k)), dict(least_floor_met=worst, largest_difference_at_any_one_position_mm3=r(diff, 1)),
        "floor volume met by a can lowered 0.6 from rest, each end, x 38.1 to 76 in steps of 2, mm3. The turned can shows 0 on both tubs: this simple test sets a turned can at the height of a straight one, so one end is clear of the step. It is not a finding on the slot. The one position that differs is the can 2 behind its seat (pad squashed): there the middle 44 of the can no longer has floor under it, and the two ends still do")
    # 5 along the track (same loop as hc_check)
    half = lambda a: 61.5 * math.cos(math.radians(a)) + 33.1 * math.sin(math.radians(a)); xin = front - 20.0; zin = sill + 33.15 + 0.1; lim = {}
    for a in (0.0, 3.0):
        y = 0.0
        while y < 12 and vol(can(xin, zin, y, a, 33.0), GONDOLA) < 0.5: y += 0.1
        y2 = 0.0
        while y2 < 12 and vol(can(xin, zin, y2, a, 33.0), OLD) < 0.5: y2 += 0.1
        lim["turned %g deg" % a] = dict(changed=r(y - 0.1, 1), current=r(y2 - 0.1, 1))
    chk("can off centre along the track that still enters: same as the current gondola", all(v["changed"] == v["current"] for v in lim.values()), lim, "found on the solids")
    chk("can 6 out along the track enters without the guide wings", bool(lim["turned 0 deg"]["changed"] >= 6 and lim["turned 3 deg"]["changed"] >= 6), lim, "the longer gondola takes 6 straight and turned 3 deg; the guide wings are still listed in handoff_check")
    # 6 the roll model (2D, floor section unchanged, so these repeat the handoff_check results)
    var = [dict(), dict(kf=20.), dict(kf=100.), dict(kf=200., kp=60.), dict(e=0.6, ep=0.8), dict(v0=0.02), dict(v0=0.30), dict(dx=2.0, dz=2.0, kf=200., kp=60.), dict(dx=7.0, dz=-2.0), dict(m=0.015, e=0.6, ep=0.7, ji=0.9, dt=5e-6)]
    grid = [dict(dx=float(a), dz=float(b)) for a in (-1, 0, 2, 4, 7) for b in (-2, -1, 0, 1, 2)]
    with Pool(8) as p: vs = p.map(one, var, chunksize=1); gs = p.map(one, grid, chunksize=2)
    stay = all(c["where"] == "rest" for c in vs); bk = max(c["back_off_pad"] for c in vs)
    chk("can stays in the gondola (2D roll model, %d cases)" % len(var), bool(stay), r(bk), "furthest it rolls back off the pad; the model has no slot in it, and the floor section it uses is unchanged")
    chk("can comes to rest on the pad over the set-out range (gap 2.3 to 10.3, land 1 to 5 above the sill)", all(g["where"] == "rest" for g in gs), sum(g["where"] == "rest" for g in gs), "of %d steps" % len(gs))
    Ms = [c["M"] + 0.08 for c, k in zip(vs, var) if set(k) <= {"kf", "kp"}]; stiff = next(c["M"] for c, k in zip(vs, var) if k.get("dz") == 2.0 and "kf" in k) + 0.08
    chk("cart moment while the can rolls in, against the seller's 5.338 N.m (limit taken 70 %)", bool(max(Ms + [stiff]) < 0.7 * 5.338), dict(nominal_set_out=[r(min(Ms)), r(max(Ms))], sill_5_below_land_stiffest=r(stiff), share=[r(min(Ms) / 5.338), r(max(Ms + [stiff]) / 5.338)]),
        "EST. This row failed in handoff_check for the same case (sill 5 below the land, stiffest cart). The draft gondola does not change it")
    back = max(c["back_off_pad"] for c in vs); pad_push = 2.0
    chk("seated can stays in front of the lengthened slot end", bool(N.XC - pad_push - N.R * math.sin(math.radians(2.0)) > N.EXT_X0), r(N.XC - pad_push - N.R * math.sin(math.radians(2.0)) - N.EXT_X0, 1),
        "contact line (40.1, less 2 for a squashed pad EST, less 1.2 for the 2 deg floor) to the slot end at %.0f. The can is 123 long and the slot 44 wide, so it cannot drop in; this only shows the contact line stays on the slot it already crosses" % N.EXT_X0)
    out = dict(note="Top hand-off against the DRAFT gondola. Model only. Nothing printed or tested. Speeds, forces and stiffness are estimates. The 2D roll model does not contain the floor slot.",
               passed=sum(q["result"] == "pass" for q in rows), failed=sum(q["result"] == "FAIL" for q in rows), checks=rows, nominal_roll=res)
    json.dump(out, open(HERE + "/check_handoff_draft_gondola.json", "w"), indent=1, default=float); print("passed %d failed %d" % (out["passed"], out["failed"]))


if __name__ == "__main__": main()
