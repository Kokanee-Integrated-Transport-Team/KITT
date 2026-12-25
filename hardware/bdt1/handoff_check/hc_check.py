"""Hand-off check: solids, roll simulation sweeps, set-out range, added guide wing. Writes check_handoff.json and the two wing STL files.
Run:  py -B hc_check.py      Nothing here has been printed or tested. EST = estimate."""
import sys, json, math
sys.dont_write_bytecode = True
from multiprocessing import Pool
import numpy as np
import hc_sim as S


def one(kw): return S.run(**kw)[0]
r = lambda v, n=2: round(float(v), n)


def main():
    import trimesh
    import hc_scene as C
    from hc_scene import gap, vol, box, can
    G, W, P = C.G, C.W, C.P
    rows = []; N = {}
    def chk(name, ok, value, note):
        rows.append(dict(name=name, result="pass" if ok is True else ("FAIL" if ok is False else "info"), value=value, note=note)); print("%-5s %s: %s  (%s)" % (rows[-1]["result"], name, value, note), flush=True)

    # ---- positions measured on the solids
    gb = C.GONDOLA.bounding_box(); XW = C.XT; TB = C.P.TABLE
    body = C.GON["tub"] ^ box(-300, 0, -50, -40, -10, 40); bb = body.bounding_box(); front, sill = bb[3], (body ^ box(bb[3] - 1.5, bb[3] - 1.0, -50, -40, -10, 40)).bounding_box()[5]
    land = (P.WALL_STAND ^ box(-58, -50, -3, 3, 0, 40)).bounding_box()
    N["chain_across"] = dict(wall_to_hanger_face=r(-C.HANGER.bounding_box()[0] and C.HANGER.bounding_box()[3] + XW), wall_to_gondola_front=r(front + XW), wall_to_land_end=r(land[0] + XW), gap=r(land[0] - front), wall_to_track_centre=XW)
    N["chain_up_above_shelf_top"] = dict(rail_top=-TB, land=r(land[5] - TB), gondola_sill=r(sill - TB), sill_below_land=r(land[5] - sill), c_beam_top_end=r(C.ZRAIL + W.RAIL - TB), basket_floor=r(G.Z0_TOP - C.ZR - TB), can_centre_at_rest=r(G.Z0_TOP - C.ZR + G.ZC - TB))
    chk("gondola in the changed position is where the unloader expects it", abs(land[0] - front - 3.3) < 0.1 and abs(land[5] - sill - 3.0) < 0.1, [r(land[0] - front), r(land[5] - sill)],
        "gap from the land end to the gondola front, and height of the land above the gondola sill, measured on the solids. Hanger face %.1f from the wall, plate top edge 8 below the C-beam top end" % N["chain_across"]["wall_to_hanger_face"])

    # ---- can path, nominal, against every solid
    res, path = S.run(); path = [(x - XW, z) for t, x, z in path]
    XR, ZR_ = path[-1]; N["nominal_roll"] = res
    things = dict(gondola=C.GONDOLA, roof=C.GON["roof"], arm=C.GON["hanger_arm"], end_walls=C.GON["end_wall_pos"] + C.GON["end_wall_neg"], c_beam=C.LIFT["rail"], lead_screw=C.LIFT["screw"], top_mount=C.LIFT["top_mount"], magnet_catch_screw=C.LIFT["catch_screw"],
                  top_switch=C.LIFT["top_switch"], cart_plate=C.CART, hanger=C.HANGER + C.MAG, sensor_brackets=C.BRK, ski_towers=C.SKI, unloader_fixed=C.FIXED - (P.WALL_STAND ^ box(-58, -20, -70, 70, -10, 18.1)), unloader_wall_set=C.w_at(29.5), unloader_room_set=C.r_at(29.5), guide_wings=C.WINGS)
    pts = path[::60] + [path[-1]]; tab = {}
    for k, m in things.items():
        pp = pts if k not in ("unloader_wall_set", "unloader_room_set") else [p for p in pts if p[0] < -62]
        tab[k] = r(min(gap(can(x, z), m, 25) for x, z in pp));
    N["least_gap_to_the_can_on_its_path"] = tab
    ov = max(vol(can(x, z, 0, 0, 32.9), C.GONDOLA + C.LIFT["top_mount"] + C.LIFT["rail"] + C.LIFT["catch_screw"] + C.BRK + C.WINGS + C.FIXED) for x, z in pts); chk("can path, %d positions, passes through nothing" % len(pts), ov < 0.5, r(ov, 3), "largest overlap mm3; gaps: " + ", ".join("%s %.1f" % kv for kv in tab.items()) + ". 0.0 to the gondola: the can rolls on its floor. 25 means 25 or more")

    # ---- cover
    import mc_model as MC
    Bd = MC.build(); cover = C.union([Bd["shell"]] + [a["m"] for a in Bd["add"]]); g2 = C.GONDOLA + C.GONDOLA.translate((0, 0, 6)); cover = cover ^ box(-200, -20, -140, 140, -10, 200)
    cg = dict(can_path=r(min(gap(can(x, z), cover, 25) for x, z in pts[::4])), gondola=r(gap(g2, cover, 25)), brackets=r(gap(C.BRK, cover)), top_mount=r(gap(C.LIFT["top_mount"], cover, 25)), guide_wings=r(gap(C.WINGS, cover)))
    N["mountain_cover_gaps"] = cg; chk("mountain cover opening", min(cg.values()) >= 3.0, cg, "wall side of the cover is open over its whole width")

    # ---- fixed parts beside the gondola
    fx = dict(land_and_wall_stand=r(gap(g2, P.WALL_STAND)), wall_plate_open=r(gap(g2, C.w_at(-2.0))), sensor_brackets=r(gap(g2, C.BRK)), ski_towers=r(gap(g2, C.SKI)), catch_nose_and_top_mount=r(gap(C.GONDOLA, C.LIFT["top_mount"])), guide_wings=r(gap(g2, C.WINGS)))
    N["gondola_gaps"] = fx; chk("gondola at the top (and 6 higher) clear of everything beside it", min(v for k, v in fx.items() if k != "catch_nose_and_top_mount") >= 2.0 and fx["catch_nose_and_top_mount"] > 0.5, fx, "0.9 to the catch nose is as the lift README")
    chk("ski towers and C-beam sensor brackets both fitted at the top stop", bool(vol(C.SKI, C.BRK) < 1), r(vol(C.SKI, C.BRK) / 1000), "overlap cm3. They stand in the same place: fit one or the other. Not caused by the hand-off")
    chk("sensor brackets clear of the unloader", gap(C.BRK, C.FIXED) >= 3.0 and gap(C.BRK, C.w_at(-2.0)) >= 3.0, [r(gap(C.BRK, C.FIXED)), r(gap(C.BRK, C.w_at(-2.0)))], "fixed parts; wall plate set at its HOME stop")

    # ---- along the track
    half = lambda a: 61.5 * math.cos(math.radians(a)) + 33.1 * math.sin(math.radians(a))
    xin = front - 20.0; zin = sill + 33.15 + 0.1
    lim = {}
    for a in (0.0, 1.5, 3.0):
        y = 0.0
        while y < 12 and vol(can(xin, zin, y, a, 33.0), C.GONDOLA) < 0.5: y += 0.1
        lim["skew %.1f deg" % a] = dict(on_solids=r(y - 0.1, 1), formula=r(66.5 - half(a)))
    N["can_off_centre_along_the_track_that_still_enters"] = lim
    chk("can 6 out along the track (the unloader's stated limit) enters the gondola, as drawn", False if lim["skew 0.0 deg"]["on_solids"] < 6 else True, lim, "half the inside length is 66.5, half the can 61.5: 5.0 each way, less when skewed. The plate cheeks let the can be 8.5 off. Past the limit the can end meets the front edge of the gondola end wall and stops on the land. The unloader check stopped at the land and did not test this")
    # ---- guide wing
    w1 = C.wing(1); tr = [-2.0, 0.0, 5.0, 11.0, 20.0, 27.2, 29.5, 31.0]
    gw = dict(moving_plates=r(min(gap(C.WINGS, C.w_at(t)) for t in tr)), room_set=r(min(gap(C.WINGS, C.r_at(t)) for t in tr)), can_riding_past=r(gap(C.WINGS, can(0, 47.1).scale((1, 5, 1)))), can_riding_past_3_off=r(gap(C.WINGS, can(-3, 47.1).scale((1, 5, 1)))),
              gondola=r(gap(C.WINGS, g2)), ski_towers=r(gap(C.WINGS, C.SKI)), sensor_brackets=r(gap(C.WINGS, C.BRK)), seat_on_the_wall_post=r(gap(C.WINGS, C.FIXED)), overlap_with_unloader_mm3=r(vol(C.WINGS, C.FIXED)), light_beam_1=r(gap(C.WINGS, P.BEAM1)))
    N["guide_wing_gaps"] = gw; chk("guide wings clear the plates over all travel, the train, the gondola and the brackets", gw["overlap_with_unloader_mm3"] < 0.01 and min(gw[k] for k in ("moving_plates", "can_riding_past", "can_riding_past_3_off", "gondola", "sensor_brackets", "light_beam_1")) >= 1.9, gw, "wings are 47 to 58 above the rail, over the wall plate cheeks (45) and under the pin bosses (60)")
    y_after = C.WY1 - 61.5; worst = 66.5 - C.WY1
    ke = 0.5 * 0.39 * 1.1 * res["v_land_end"] ** 2 * 1000; shift = 6.0 - y_after; wd = 0.3 * 0.39 * 9.81 * shift; wf = 0.3 * 0.3 * 0.39 * 9.81 / math.cos(math.radians(18)) * shift / math.sin(math.radians(18))
    N["guide_wing"] = dict(can_off_centre_after_the_wings_at_most=r(y_after), left_for_c_beam_centre_error=r(worst), jams_between_the_wings_if_skewed_more_than_deg=r(next(a for a in np.arange(0, 15, 0.05) if half(a) > C.WY1)), energy_of_the_can_at_the_wings_mJ_EST=r(ke, 1), energy_to_push_a_can_6_off_back_in_mJ_EST=r(wd + wf, 1), volume_cm3_each=r(w1.volume() / 1000), size=[r(w1.bounding_box()[i + 3] - w1.bounding_box()[i], 1) for i in range(3)])
    chk("with the wings a can 6 out along the track enters the gondola", wd + wf < 0.7 * ke and worst >= 1.0, N["guide_wing"], "wings bring the can to 3.5 or less off the station centre. Energy figures are estimates with friction 0.3")
    v = 0
    for s, nm in ((1, "pos"), (-1, "neg")):
        m = C.wing(s).translate((0, 0, -C.WZ[0])); g = m.to_mesh(); t = trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts)); t.apply_translation(-t.bounds[0]); t.export(S_HERE + "/guide_wing_%s_y.stl" % nm); v += bool(t.is_watertight)
    chk("wing meshes", v == 2, v, "watertight files of 2. Flat on the bed, 11 high, no supports, 2 walls or more")

    # ---- shelf notch, screws
    ws = P.WALL_STAND ^ box(-300, 300, -200, 200, -4.5, -1.0); old = box(-193, 138.1 - XW, -85, 85, -5, 0); new = box(-193, 135.0 - XW, -76, 76, -5, 0)
    N["shelf_notch"] = dict(wall_stand_foot_over_the_drawn_notch_cm2=r((ws ^ old).volume() / 3.0 / 100), wall_stand_foot_over_the_proposed_notch_cm2=r((ws ^ new).volume() / 3.0 / 100), drawn=[170, 138.1], proposed=[152, 135.0], gondola_half_width=r(gb[4]), gondola_front_from_wall=r(gb[3] + XW), wall_stand_foot_starts_from_wall=r(XW + (ws ^ box(-60, 0, -60, 60, -5, 0)).bounding_box()[0]), screws_at="125.0 from the wall, 85 each side")
    chk("shelf notch as drawn in the room models (170 wide, 138.1 deep) holds up the wall stand", (ws ^ old).volume() < 1, N["shelf_notch"], "two wood screws of the wall stand fall on the notch edge and the foot of the land hangs over it. A notch 152 wide and 135 deep clears the gondola by 5.0 each side and 2.9 in front and leaves wood under all of the foot")

    # ---- ceiling
    for rail in (2642.0,):
        t = dict(gondola_arm_parked=r(rail + gb[5]), gondola_arm_on_the_hard_stop=r(rail + gb[5] + 6), gondola_roof_parked=r(rail + C.GON["roof"].bounding_box()[5]), gondola_roof_on_the_hard_stop=r(rail + C.GON["roof"].bounding_box()[5] + 6), gondola_roof_lifted_off_8=r(rail + C.GON["roof"].bounding_box()[5] + 8), lead_screw_end=r(rail + C.LIFT["screw"].bounding_box()[5]), c_beam_end=r(rail + 73))
    N["heights_above_floor_rail_2642"] = t; chk("under a 2740 ceiling with the rail at 2642 (both rough, not measured)", t["gondola_arm_on_the_hard_stop"] < 2740, t, "the arm on the roof is for looks only: without it the roof is the highest part")

    # ---- sweeps
    DX = [-1, 0, 2, 4, 7, 10, 15, 20]; DZ = [-7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 5, 8, 12, 18]
    jobs = [dict(dx=float(a), dz=float(b)) for a in DX if a > -3.3 for b in DZ]
    var = [dict(), dict(kf=20.), dict(kf=100.), dict(kf=200., kp=60.), dict(e=0.6, ep=0.8), dict(v0=0.02), dict(v0=0.15), dict(v0=0.30), dict(mu=0.1), dict(mu=0.5), dict(ji=0.5), dict(m=0.015, e=0.6, ep=0.7, ji=0.9, dt=5e-6), dict(dx=2.0), dict(dx=2.0, dz=-2.0), dict(dx=2.0, dz=2.0), dict(dx=7.0, dz=2.0), dict(dx=2.0, dz=2.0, kf=200., kp=60.), dict(dx=7.0, dz=-2.0)]
    with Pool(8) as p: grid = p.map(one, jobs, chunksize=2); vs = p.map(one, var, chunksize=1)
    N["sweep"] = [dict(dx=g["dx"], dz=g["dz"], land_above_sill=r(3.0 + g["dz"], 1), gap=r(3.3 + g["dx"], 1), where=g["where"], v_pad=g["v_pad"] and r(g["v_pad"], 3), roof_gap=g["roof_gap"], M=g["M"], Ffloor=g["Ffloor"]) for g in grid]
    N["cases"] = [dict(case=k, **q) for k, q in zip(var, vs)]
    good = {(g["dx"], g["dz"]) for g in grid if g["where"] == "rest"}
    for b in DZ: print("land above sill %5.1f :" % (3 + b), " ".join({"rest": "ok", "gap": "GAP", "on the land or plate": "LAND"}.get(next(g["where"] for g in grid if g["dx"] == a and g["dz"] == b), "??").rjust(5) for a in DX), "| M", max(g["M"] for g in grid if g["dz"] == b and g["dx"] == 2), "roof", min(g["roof_gap"] for g in grid if g["dz"] == b))
    for c in N["cases"]: print(c)
    box_ok = all((float(a), float(b)) in good for a in (-1, 0, 2, 4, 7) for b in (-2, -1, 0, 1, 2))
    chk("can comes to rest on the pad at every step of the set-out range (gap 2.3 to 10.3, land 1 to 5 above the sill)", box_ok, len(good), "steps of the full sweep that end at rest, of %d" % len(grid))
    stay = all(c["where"] == "rest" for c in N["cases"]); bk = max(c["back_off_pad"] for c in N["cases"]); chk("can stays in the gondola", stay, r(bk), "furthest it rolls back off the pad in %d cases; it would have to roll back 36.9 to be over the front edge, then climb 3 to the land" % len(var))
    Ms = [c["M"] + 0.08 for c in N["cases"] if "kf" in c["case"] or c["case"] == {} ]
    N["cart_moment"] = dict(peak_Nm_EST={"stiffness %s N/mm" % (c["case"].get("kf", 50.0)): r(c["M"] + 0.08) for c in N["cases"] if set(c["case"]) <= {"kf", "kp"}}, land_5_above_sill_stiffest_Nm_EST=r(next(c["M"] for c in N["cases"] if c["dz"] == 2 and "kf" in c["case"]) + 0.08), share_of_5338=[r(min(Ms) / 5.338), r(max(Ms) / 5.338)], hand_load_50N_for_comparison=5.1, static_with_can=0.33)
    chk("cart moment while the can rolls in, against the seller's 5.338 N.m", max(Ms) < 0.7 * 5.338, N["cart_moment"], "peak of a few ms. Includes 0.08 for the gondola's own weight. EST: rests on the stiffness of the cart, 20 to 200 N per mm assumed. If the seller's 0.507 N.m figure is the one that applies, the peak is over it")
    json.dump(dict(note="Hand-off check, model only. Nothing printed or tested. Contact stiffness, restitution, friction and all speeds and forces are estimates.", units="mm, N, N.m, m/s", passed=sum(q["result"] == "pass" for q in rows), failed=sum(q["result"] == "FAIL" for q in rows), checks=rows, numbers=N), open(S_HERE + "/check_handoff.json", "w"), indent=1, default=float)


import os
S_HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/")
if __name__ == "__main__": main()
