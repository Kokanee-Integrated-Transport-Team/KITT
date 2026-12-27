"""Top hand-off re-checked against the DRAFT gondola for pegs (ledge turned to fall to the room, lip 4.45 at 58, floor slot lengthened,
belly opened). Same scene, roll model and method as ../handoff_check and ../bdt1_catcher_simplified/cs_handoff_check.py (read only).
The 2D roll model keeps its own floor line in hc_sim.features; here that function is wrapped IN MEMORY so the floor is the draft floor.
hc_sim.py is not edited. No check limit is changed. Writes check_handoff_E_gondola.json in THIS folder only. EST = estimate.
Run: py -B ce_handoff_check.py"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/"); DC = os.path.dirname(HERE)
sys.path.insert(0, DC + "/handoff_check"); sys.path.insert(0, HERE)
from multiprocessing import Pool
import numpy as np
import hc_sim as S
XLIP, T2 = 58.0, math.tan(math.radians(2.0)); ZLIP = S.SILL + (77.0 - XLIP) * T2          # must match ce_model (checked in main)
_FEATURES = S.features
def features_draft(dx, dz):
    """hc_sim.features with the cart floor (body 1) replaced by the draft floor: lip at 58, ledge falling 2 deg to the room, front edge unchanged."""
    s = [q for q in _FEATURES(dx, dz) if q[5] != 1]; fl = S.fl
    F = [(77, S.SILL - 20), (77, S.SILL), (XLIP, ZLIP), (XLIP, fl(XLIP)), (0, fl(0))]
    return s + [(a[0] + S.X0, a[1] + S.Z0, b[0] + S.X0, b[1] + S.Z0, 0.0, 1) for a, b in zip(F[:-1], F[1:])]
def one(kw):
    kw = dict(kw); S.features = features_draft if kw.pop("draft", True) else _FEATURES
    return S.run(**kw)[0]
r = lambda v, n=2: round(float(v), n)
VAR = [dict(), dict(kf=20.), dict(kf=100.), dict(kf=200., kp=60.), dict(e=0.6, ep=0.8), dict(v0=0.02), dict(v0=0.30), dict(dx=2.0, dz=2.0, kf=200., kp=60.), dict(dx=7.0, dz=-2.0), dict(m=0.015, e=0.6, ep=0.7, ji=0.9, dt=5e-6)]
EXTRA = [dict(v0=0.005), dict(v0=0.01), dict(v0=0.01, dz=-2.0), dict(v0=0.01, dx=7.0, dz=2.0), dict(e=0.8, ep=0.9), dict(e=0.8, ep=0.9, kf=200., kp=60.), dict(v0=0.30, e=0.8, ep=0.9), dict(mu=0.1), dict(m=0.015, v0=0.01, ji=0.9, dt=5e-6)]
GRID = [dict(dx=float(a), dz=float(b)) for a in (-1, 0, 2, 4, 7) for b in (-2, -1, 0, 1, 2)]


def main():
    import hc_scene as C
    import ce_model as E
    from hc_scene import vol, box, can
    N = E.CS; G = E.G
    assert abs(E.XLIP - XLIP) < 1e-9 and abs(E.ZLIP - ZLIP) < 1e-6 and abs(E.ZE - S.SILL) < 1e-6
    rows = []
    def chk(name, ok, value, note):
        rows.append(dict(name=name, result="pass" if ok is True else ("FAIL" if ok is False else "info"), value=value, note=note)); print("%-5s %s: %s  (%s)" % (rows[-1]["result"], name, value, note), flush=True)
    XW = C.XT
    GON = dict(C.GON); GON["tub"] = C.gl(E.TUB_E); GONDOLA = C.union(GON.values()); OLD = C.GONDOLA
    # 1 position, measured on the draft solids (same method as hc_check)
    body = GON["tub"] ^ box(-300, 0, -50, -40, -10, 40); bb = body.bounding_box(); front, sill = bb[3], (body ^ box(bb[3] - 1.5, bb[3] - 1.0, -50, -40, -10, 40)).bounding_box()[5]
    land = (C.P.WALL_STAND ^ box(-58, -50, -3, 3, 0, 40)).bounding_box()
    chk("draft gondola is where the unloader expects it", bool(abs(land[0] - front - 3.3) < 0.1 and abs(land[5] - sill - 3.0) < 0.1), [r(land[0] - front), r(land[5] - sill)], "gap from the land end to the gondola front, land above the sill. The front edge is not changed by the draft")
    # 2 what the draft changes in the floor section the can rolls on, measured on the meshes at y 55
    tz = lambda m, x: (m ^ E.box(x - 0.05, x + 0.05, 54.5, 55.5, -4.0, 12.0)).bounding_box()[5]
    prof = {"x %g" % x: [r(tz(E.M.TUB, x)), r(tz(E.TUB_E, x))] for x in (20.0, 40.1, 50.0, 55.0, 57.0, 59.0, 68.0, 76.5)}
    lip_m = tz(E.TUB_E, 58.6) ; same_seat = all(abs(prof[k][0] - prof[k][1]) < 0.01 for k in ("x 20", "x 40.1", "x 50", "x 55")); edge_same = abs(prof["x 76.5"][0] - prof["x 76.5"][1]) < 0.06
    chk("floor from the pad to x 55 and the front edge height are unchanged; lip and ledge are as the draft intends", bool(same_seat and edge_same and abs(lip_m - E.zledge(58.6)) < 0.1 and prof["x 59"][1] > prof["x 68"][1] > prof["x 76.5"][1]),
        dict(floor_top_present_then_draft=prof, lip_measured_at_x_58p6=r(lip_m)), "heights above the seat on the meshes, y 55. Present: step 2.5 at 56, ledge rises to the room. Draft: lip %.2f at 58, ledge falls to the room" % E.ZLIP)
    # 3 the seated can is clear of the new lip (the reason the lip is at 58 and not 56)
    seat_gap = math.hypot(E.XLIP - E.XC, E.ZC - E.ZLIP) - E.R; seat56 = math.hypot(56.0 - E.XC, E.ZC - (E.ZE + 21 * T2)) - E.R
    chk("seated can is clear of the new lip", bool(seat_gap >= 0.5), r(seat_gap), "lip corner to the seated can. With the higher lip left at 56 it would be %.2f, cutting into the can; that is why the lip is at 58 (the present step at 56 is %.2f clear)" % (seat56, math.hypot(56 - E.XC, E.ZC - E.ZSTEP) - E.R))
    # 4 can path on the draft solids
    S.features = features_draft; res, path = S.run(); path = [(x - XW, z) for t, x, z in path]; pts = path[::60] + [path[-1]]
    ov = max(vol(can(x, z, 0, 0, 32.9), GONDOLA) for x, z in pts)
    chk("can path, %d positions, passes through nothing on the draft gondola" % len(pts), bool(ov < 0.5), r(ov, 3), "largest overlap mm3, can radius 32.9 as in handoff_check")
    # 5 floor under the can over the slot: can at rest on the draft floor profile, lowered 0.6; floor met at each end
    def cz_draft(x):
        tx = np.concatenate([np.arange(7.0, XLIP + 1e-6, 0.05), np.arange(XLIP, 77.0 + 1e-6, 0.05)]); tzz = np.concatenate([E.zf(np.arange(7.0, XLIP + 1e-6, 0.05)), E.zledge(np.arange(XLIP, 77.0 + 1e-6, 0.05))])
        dx = x - tx; ok = np.abs(dx) < E.R; return float(np.max(tzz[ok] + np.sqrt(E.R ** 2 - dx[ok] ** 2)))
    halves = lambda t: (t ^ E.box(-20, 90, 0, 200, -30, 30), t ^ E.box(-20, 90, -200, 0, -30, 30)); new_h, old_h = halves(E.TUB_E), halves(E.M.TUB); worst = {}
    for yo in (0.0, 6.0, 8.0, 10.0):
        m = 1e9; mo = 1e9; where = None
        for x in np.arange(E.XC - 2.0, 76.1, 2.0):
            c = E.rod_y(33.1, 0, 0, -61.5, 61.5).translate((float(x), yo, cz_draft(float(max(x, E.XC))) - 0.6)); a = [vol(c, h_) for h_ in new_h]
            c0 = E.rod_y(33.1, 0, 0, -61.5, 61.5).translate((float(x), yo, G.can_z(float(max(x, E.XC))) - 0.6)); b = [vol(c0, h_) for h_ in old_h]
            if min(a) < m: m = min(a); where = float(x)
            mo = min(mo, *b)
        worst["can %g off" % yo] = dict(draft=r(m, 2), present=r(mo, 2), least_at_x=where)
    chk("floor under each half of the can at every position over the slot", bool(all(v["draft"] > 0.5 for v in worst.values())), worst,
        "floor volume met by a can lowered 0.6 from rest, each end, x 38.1 to 76 in steps of 2, mm3. The opening is 48 wide at the pegs (44 now); the can is 123 long")
    half_open = lambda x: 0.0 if not (E.EXT_X0 <= x <= E.SLOT_X1) else (E.EXT_H if x < E.EXT_X1 else E.SLOT_H + min(x - E.SLOT_X0, E.SLOT_X1 - x))
    widest = max(half_open(x) for x in np.arange(E.EXT_X0, 77.0, 0.25))
    chk("floor left under each can end beside the opening", bool(61.5 - 10.0 - widest >= 10.0), dict(at_the_pegs=r(61.5 - E.EXT_H, 1), at_the_pegs_can_10_off=r(61.5 - 10 - E.EXT_H, 1), at_the_widest=r(61.5 - widest, 1), at_the_widest_can_10_off=r(61.5 - 10 - widest, 1)),
        "length of floor under the can end. The widest place is the pointed middle of the present slot, not changed. Limit taken: 10 with the can 10 off centre")
    # 6 along the track (same loop as hc_check)
    xin = front - 20.0; zin = sill + 33.15 + 0.1; zin_d = max(zin, cz_draft(77.0 - 20.0) + C.gl(E.box(0, 1, 0, 1, 0, 1)).bounding_box()[2] + 0.1); lim = {}
    for a in (0.0, 3.0):
        y = 0.0
        while y < 12 and vol(can(xin, zin_d, y, a, 33.0), GONDOLA) < 0.5: y += 0.1
        y2 = 0.0
        while y2 < 12 and vol(can(xin, zin, y2, a, 33.0), OLD) < 0.5: y2 += 0.1
        lim["turned %g deg" % a] = dict(draft=r(y - 0.1, 1), present=r(y2 - 0.1, 1))
    chk("can off centre along the track that still enters: same as the present gondola", all(v["draft"] == v["present"] for v in lim.values()), dict(lim, test_can_height_above_seat=dict(present=r(zin - (zin_d - cz_draft(57.0) - 0.1)), draft=r(cz_draft(57.0) + 0.1))),
        "found on the solids. The test can of handoff_check sits 20 inside the front edge, 0.1 above the old ledge. That height cuts the new, higher lip, so for the draft the test can is put 0.1 above where it rests on the draft floor at the same place. Method otherwise unchanged")
    chk("can 6 out along the track enters without the guide wings", bool(lim["turned 0 deg"]["draft"] >= 6 and lim["turned 3 deg"]["draft"] >= 6), lim, "as cs_handoff_check")
    # 7 the roll model on the draft floor. Same cases and the same pass rule as handoff_check: every case ends at rest on the pad
    with Pool(8) as p:
        vs = p.map(one, VAR, chunksize=1); gs = p.map(one, GRID, chunksize=2); xs = p.map(one, EXTRA, chunksize=1); base = p.map(one, [dict(k, draft=False) for k in VAR], chunksize=1)
    short = lambda c, k: dict(case=k or "nominal", where=c["where"], x_local=c["x_local"], back_off_pad=c["back_off_pad"], v_pad=None if c["v_pad"] is None else r(c["v_pad"]), M=r(c["M"]), Fpad=r(c["Fpad"], 1), Ffloor=r(c["Ffloor"], 1), roof_gap=c["roof_gap"])
    stay = all(c["where"] == "rest" for c in vs); bk = max(c["back_off_pad"] for c in vs); bk0 = max(c["back_off_pad"] for c in base)
    chk("can stays in the gondola and ends on the pad (2D roll model, the %d cases of handoff_check)" % len(VAR), bool(stay), dict(furthest_back_off_the_pad=r(bk), same_cases_on_the_present_floor=r(bk0), cases=[short(c, k) for c, k in zip(vs, VAR)]),
        "furthest the can rolls back off the pad after it hits it. The lip is %.2f above the floor in front of it (2.5 now)" % (E.ZLIP - E.zf(E.XLIP)))
    chk("can comes to rest on the pad over the set-out range (gap 2.3 to 10.3, land 1 to 5 above the sill)", all(g["where"] == "rest" for g in gs), dict(at_rest=sum(g["where"] == "rest" for g in gs), of=len(gs), not_at_rest=[short(g, dict(dx=g["dx"], dz=g["dz"])) for g in gs if g["where"] != "rest"]), "25 steps of the set-out")
    chk("the turned ledge: slow cans, bouncy cans and a slippery can still end on the pad (extra cases for this draft)", all(c["where"] == "rest" for c in xs), dict(at_rest=sum(c["where"] == "rest" for c in xs), of=len(xs), cases=[short(c, k) for c, k in zip(xs, EXTRA)]),
        "the ledge now falls to the room, so a can that stops on it rolls back out. These cases look for that. v0 is the speed the can is given on the unloader plate (nominal 0.04 m/s)")
    Ms = [c["M"] + 0.08 for c, k in zip(vs, VAR) if set(k) <= {"kf", "kp"}]; stiff = next(c["M"] for c, k in zip(vs, VAR) if k.get("dz") == 2.0 and "kf" in k) + 0.08
    Ms0 = [c["M"] + 0.08 for c, k in zip(base, VAR) if set(k) <= {"kf", "kp"}]; stiff0 = next(c["M"] for c, k in zip(base, VAR) if k.get("dz") == 2.0 and "kf" in k) + 0.08
    chk("cart moment while the can rolls in, against the seller's 5.338 N.m (limit taken 70 %)", bool(max(Ms + [stiff]) < 0.7 * 5.338), dict(nominal_set_out=[r(min(Ms)), r(max(Ms))], sill_5_below_land_stiffest=r(stiff), share=[r(min(Ms) / 5.338), r(max(Ms + [stiff]) / 5.338)],
        present_floor=dict(nominal_set_out=[r(min(Ms0)), r(max(Ms0))], sill_5_below_land_stiffest=r(stiff0), share=[r(min(Ms0) / 5.338), r(max(Ms0 + [stiff0]) / 5.338)])),
        "EST. This row failed in handoff_check and in cs_handoff_check for the present floor (sill 5 below the land, stiffest cart, 85 %). The present-floor figures are re-run here for comparison")
    # 8 the seated can and the lengthened slot
    back = E.XC - 2.0 - E.R * math.sin(math.radians(2.0))
    chk("seated can cannot drop into the lengthened slot", bool(61.5 - 10.0 - E.EXT_H >= 10.0), dict(contact_line_x_with_a_squashed_pad=r(back, 1), opening_there=2 * E.EXT_H, floor_under_each_can_end=r(61.5 - E.EXT_H, 1), with_the_can_10_off=r(61.5 - 10 - E.EXT_H, 1)),
        "the present slot begins at 38; the draft opening begins at %.1f and is %.0f wide there, so the contact line of the seated can now crosses the opening wherever the pad puts it. The can ends stay on the floor" % (E.EXT_X0, 2 * E.EXT_H))
    out = dict(note="Top hand-off against the DRAFT gondola for pegs. Model only. Nothing printed or tested. Speeds, forces and stiffness are estimates. The 2D roll model does not contain the floor slot.",
               passed=sum(q["result"] == "pass" for q in rows), failed=sum(q["result"] == "FAIL" for q in rows), checks=rows, nominal_roll=res)
    json.dump(out, open(HERE + "/check_handoff_E_gondola.json", "w"), indent=1, default=float); print("passed %d failed %d" % (out["passed"], out["failed"]))


if __name__ == "__main__": main()
