"""Print file, STL and checks for the peg test piece. DRAFT. Pattern of ../es_build.py (read only).
  PEG_TEST_PIECE_DRAFT.3mf    one plate, both parts
  stl/peg_base_A_DRAFT.stl, stl/floor_strip_B_DRAFT.stl
  pt_result.json              sizes, mass and time EST, checks, matched values
Bambu Studio is NOT started, so nothing is sliced. Run: py -B pt_build.py"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
ES = os.path.dirname(HERE); DC = os.path.dirname(ES)
sys.path.insert(0, HERE)
import numpy as np, trimesh
import pt_model as T
E = T.E
sys.path.insert(1, DC + "/bdt1_catcher_E_pegs_in_tray")
import ce_build as CB                     # read only: mesh helpers and the 3MF wrapper (uses print_file_load_fix/bambu_out_fixed.write_3mf)
CB.HERE = HERE                            # the helpers write into THIS folder
M = E.M
OUT = "PEG_TEST_PIECE_DRAFT.3mf"
NUM = json.load(open(ES + "/es_numbers.json"))
A_NAME = "DRAFT peg test, part A peg base"; B_NAME = "DRAFT peg test, part B floor strip"
r2 = lambda v, n=2: round(float(v), n)
box = T.box


def pose_a(): return CB.seat(T.PART_A.rotate((0.0, -90.0, 0.0)))       # x up, the x 22 face of the strap on the bed (hole and nut pocket lie flat, as in the tray print)
def pose_b(): return CB.seat(T.PART_B.rotate((90.0, 0.0, 0.0)))        # on end, can axis up, as the gondola tub prints


def label_a(lo, hi):
    """print frame of part A back to model axes: X = -z, Y = y, Z = x."""
    b = T.PART_A.bounding_box(); x = (lo[2] + b[0], hi[2] + b[0]); y = (lo[1] + b[1], hi[1] + b[1]); z = (b[5] - hi[0], b[5] - lo[0])
    if abs(abs((y[0] + y[1]) / 2) - E.YP) < 6 and z[1] < E.XM_TOP + 1 and z[0] > E.ZBED - 1: return "peg hole or nut pocket in the strap (lying flat, as in the tray print)"
    if abs(y[0]) >= T.YW0 - 0.1 and x[0] > 49 and z[1] < T.SH: return "pointed top of the window in a side wall, 45 deg"
    return "other: x %.0f to %.0f, y %.0f to %.0f, z %.0f to %.0f" % (x[0], x[1], y[0], y[1], z[0], z[1])
def label_b(lo, hi):
    """print frame of part B back to model axes: X = x, Y = -z, Z = y."""
    b = T.PART_B.bounding_box(); x = (lo[0] + b[0], hi[0] + b[0]); y = (lo[2] + b[1], hi[2] + b[1]); z = (b[5] - hi[1], b[5] - lo[1])
    if x[1] < T.TG_X[1] + 1 and y[1] < -T.HYB + 4: return "top of the notch at the bed end: a bridge %.1f long" % (x[1] - x[0])
    if x[0] > E.XP - 8 and x[1] < E.XP + 8 and abs(abs((y[0] + y[1]) / 2) - E.YP) < 8: return "top of a 14 peg hole (round hole in an upright wall, as in the tub print)"
    if x[0] >= E.SLOT_X0 - 0.5 and x[1] <= E.SLOT_X1 + 0.5 and y[0] > 0: return "top of the finger slot, pointed, as in the tub print"
    if x[1] <= T.X_B0 + 0.5 and y[0] > 50: return "tail behind the tongue, 45 deg in plan"
    if x[0] > 63 and x[1] < 71 and y[0] > 60: return "end stop fin, 45 deg in plan"
    return "other: x %.0f to %.0f, y %.0f to %.0f, z %.0f to %.0f" % (x[0], x[1], y[0], y[1], z[0], z[1])


def top(m, x, y):
    c = m ^ box(x - 0.03, x + 0.03, y - 0.03, y + 0.03, -100, 100)
    return None if c.volume() < 1e-9 else float(c.bounding_box()[5])
def solid_at(m, x, y, z): return bool((m ^ box(x - 0.02, x + 0.02, y - 0.02, y + 0.02, z - 0.02, z + 0.02)).volume() > 1e-9)


def matched():
    """values measured on the two solids, beside the value in ../es_numbers.json (or in ../es_model.py where the json has none)."""
    A, B = T.PART_A, T.PART_B; P_, GC, ST, TR, PI = NUM["peg"], NUM["gondola_change"], NUM["strap"], NUM["tray"], NUM["pinch"]
    rows = []
    def row(what, got, want, tol=0.03, src="es_numbers.json", note=""):
        ok = all(abs(g - w) <= tol + 1e-9 for g, w in zip(np.atleast_1d(got), np.atleast_1d(want)))
        rows.append(dict(value=what, test_piece=got, design=want, allowed_difference=tol, source=src, result="PASS" if ok else "FAIL", note=note))
    ys = 50.0                                                       # beside the finger slot and the peg hole
    seat = top(B, E.XC, ys); row("seat height under the can centre line (z 0)", r2(seat), 0.0, src="es_model.py frame")
    xs = np.arange(57.0, 59.5, 0.01); zs = np.array([top(B, x, ys) for x in xs]); lipx = float(xs[np.argmax(zs > (zs[0] + zs.max()) / 2)])
    row("lip position x", r2(lipx), GC["lip_x"], tol=0.06)
    liptop = float((B ^ box(57.5, 61.0, 45, 60, -5, 20)).bounding_box()[5]); foot = top(B, 57.9, ys)
    row("lip top above the seat", r2(liptop), GC["lip_top_above_seat"], tol=0.05, note="the tub solid has a 0.7 round on the lip corner, so its top is 0.02 under the sharp-corner figure")
    row("lip above the floor in front of it", r2(liptop - foot), GC["lip_above_floor_in_front_of_it"], tol=0.05, note="same round")
    z60, z75 = top(B, 60.0, ys), top(B, 75.0, ys); deg = math.degrees(math.atan((z60 - z75) / 15.0)); fall = (z60 - z75) / 15.0 * (E.X1 - E.XLIP)
    row("ledge slope to the room, deg", r2(deg), 2.0, src="es_numbers.json (ledge text)")
    row("ledge fall from the lip to the front edge", r2(fall), 0.66)
    fx = float((B ^ box(60, 79, -60, 60, 1.5, 20)).bounding_box()[3]); row("cart front edge x (not changed)", r2(fx), E.X1, src="es_model.py X1")
    for sg in (1, -1):
        ins = [solid_at(B, E.XP + 6.9 * math.cos(a), sg * E.YP + 6.9 * math.sin(a), -1.0) for a in np.arange(0.05, 6.28, 0.3927)]
        out = [solid_at(B, E.XP + 7.12 * math.cos(a), sg * E.YP + 7.12 * math.sin(a), -1.0) for a in np.arange(0.05, 6.28, 0.3927)]
        row("peg hole at x %.1f, y %+.0f: open at radius 6.9, floor at radius 7.1 (16 points)" % (E.XP, sg * E.YP), 14.0 if (not any(ins) and all(out)) else -1.0, GC["peg_holes"]["diameter"], src="es_numbers.json peg_holes")
    hw = T.hardware(); hb = hw.bounding_box()
    row("peg centres along the can", r2((hb[4] - 4.6) - (hb[1] + 4.6)), P_["centres_along_the_can"])
    row("peg x from the hanger face", r2((hb[0] + hb[3]) / 2), P_["x_from_hanger_face"])
    st = (A ^ box(0, 100, -T.YS + 0.5, T.YS - 0.5, -100, 0)).bounding_box()
    row("strap x range", [r2(st[0]), r2(st[3])], ST["x"]); row("strap thickness", r2(st[5] - st[2]), ST["thickness"])
    row("strap top below the seat, part B on its stop", r2(seat - st[5]), ST["top_below_seat"]); row("strap underside below the seat", r2(seat - st[2]), ST["underside_below_seat"])
    W = box(E.STRAP_X[0] - 1, E.STRAP_X[1], -T.YS + 0.2, T.YS - 0.2, E.ZBED - 1, E.XM_TOP + 1); a, c = A ^ W, E.CATCHER ^ W
    row("strap piece against the tray solid, same 81 length: volume in one and not the other, mm3", [r2((a - c).volume(), 3), r2((c - a).volume(), 3)], [0.0, 0.0], tol=0.5, src="es_model.CATCHER solid",
        note="section 25 x 10 with the 45 deg chamfer, nut pockets %.1f across flats and %.1f deep, %.1f holes: the same solid" % (E.NUT_AF, E.NUT_H, 2 * E.PEG_HOLE_R))
    W = box(27.0, E.X1 + 0.2, -E.LCAN / 2, E.LCAN / 2, -2.75, 12.0); a, c = B ^ W, E.TUB_E ^ W
    row("floor strip against the draft tub solid under the whole can, x 27 to 77, from 2.75 below the seat up: volume in one and not the other, mm3", [r2((a - c).volume(), 3), r2((c - a).volume(), 3)], [0.0, 0.0], tol=0.5, src="es_model.TUB_E solid",
        note="seat, both 14 holes, finger slot, lip, ledge and front edge are the tub's own surfaces")
    row("dome nut top above the seat, nominal", r2(hb[5] - seat), P_["top_above_seat_cart_on_bottom_stop"])
    row("dome nut top above the floor beside the peg", r2(hb[5] - top(B, E.XP, ys), 1), P_["top_above_floor_beside_the_peg"], tol=0.06)
    row("dome nut top above the strap top", r2(hb[5] - st[5]), P_["top_above_strap"])
    ex = float((B ^ box(78.5, 95, -60, 60, 0.0, 20)).bounding_box()[0]); ez = top(B, E.TRAY_X0 + 0.05, ys); fz = top(B, E.X1 - 0.75, ys)
    row("tray entry x", r2(ex), TR["entry_x"]); row("gap from the cart front edge to the tray edge", r2(ex - fx), PI["cart_front_to_tray_edge"])
    row("tray entry edge height", r2(ez), PI["tray_edge_height"]); row("tray entry below the cart front edge (edge line, before its round)", r2(E.ZE - ez), TR["entry_below_cart_front_edge"])
    z80, z86 = top(B, 80.5, ys), top(B, 85.5, ys); row("ramp slope to the room, deg", r2(math.degrees(math.atan((z80 - z86) / 5.0))), r2(math.degrees(math.atan(1.0 / 28.0))), src="es_model tray_top")
    return rows, dict(seat=seat, strap_top=float(st[5]))


def motion():
    """part B lowered over part A with its screws: gaps and overlaps on the solids; the can on the pegs by the 2D model of es_model."""
    A, B = T.PART_A, T.PART_B; out = {}
    for p in (E.P_LO, E.SET, E.P_HI):
        hw = T.hardware(p, T.HEAD_CAP); d = {}
        for name, u in (("21 above the stop (tongues enter the notches)", 21.0), ("first touch", NUM["peg"]["first_touch_cart_above_stop"]), ("can tips over the lip", p - E.TIP), ("on the stop", 0.0)):
            b = B.translate((0, 0, u)); d[name] = dict(B_above_stop=r2(u), B_to_A=r2(T.gap(A, b)), B_to_screws_and_nuts=r2(T.gap(hw, b)), overlap_mm3=r2(T.vol(A + hw, b), 3))
        worst = 0.0; least_a = 99.0
        for u in np.arange(p - E.PT[0], -0.01, -0.5):
            c, _ = E.can_held(p - u); can = E.rod_y(E.R - 0.2, float(c[0]), float(c[1]) + float(u), -E.LCAN / 2, E.LCAN / 2)
            worst = max(worst, T.vol(can, B.translate((0, 0, float(u))))); least_a = min(least_a, T.gap(can, A))
        d["can while pushed (2D path of es_model, can 0.2 under size)"] = dict(largest_overlap_can_to_B_mm3=r2(worst, 3), least_gap_can_to_part_A=r2(least_a))
        tip = p - (E.DOME_H - E.DOME_GRIP); d["screw head (5 high cap head) above the table"] = r2(tip - 60.0 - T.HEAD_CAP - T.TABLE)
        d["screw end below the strap underside (head not counted)"] = r2(E.ZBED - (tip - 60.0))
        out["dome top %.1f above the seat" % p] = d
    can = T.can_at(E.XC, E.ZC); canS = E.rod_y(E.R - 0.05, E.XC, E.ZC, -E.LCAN / 2, E.LCAN / 2)
    tg = union_tongues(); fins = B ^ box(60, 75, -100, 100, 6.0, 30)
    out["seated can"] = dict(overlap_with_B_mm3_can_0p05_under_size=r2(T.vol(canS, B), 3), gap_to_B=r2(T.gap(can, B), 3), gap_to_back_rib=r2(T.gap(can, B ^ box(0, T.RIB_X[1] + 0.01, -60, 60, 0.5, 20)), 3),
                             gap_to_floor=r2(T.gap(can, B ^ box(30, 57, 40, 60, -5, 20)), 3), end_play_to_a_tongue=r2(T.gap(can, tg)), end_play_to_a_fin_when_on_the_ledge=r2(T.HYB - T.FIN_D - E.LCAN / 2))
    lim = dict(lowest_dome_top_above_seat_before_a_5_high_head_meets_the_table=r2(T.TABLE + T.HEAD_CAP + 60.0 + (E.DOME_H - E.DOME_GRIP)), highest_dome_top_before_the_head_meets_the_strap=r2(E.ZBED + 60.0 + (E.DOME_H - E.DOME_GRIP)),
               design_range=[E.P_LO, E.P_HI], thread_left_in_the_dome_nut="6 of thread taken in the dome nut (EST of es_model); the dome nut is locked on the screw end, the screw turns in the captive nut")
    out["height setting range in the test piece"] = lim
    return out
def union_tongues():
    return T.PART_A ^ box(0, 100, -100, 100, T.SH + 0.5, 100)


def stability(ga, gb):
    """EST. Where the weight sits against the feet of part A (x 22 to 86) with part B resting on it."""
    ta, tb = CB.tm(T.PART_A), CB.tm(T.PART_B); xa, xb = float(ta.center_mass[0]), float(tb.center_mass[0]); mc = E.G.M_CAN * 1000.0; hw = 30.0
    def cg(xc): return (ga * xa + gb * xb + hw * E.XP + (mc * xc if xc is not None else 0.0)) / (ga + gb + hw + (mc if xc is not None else 0.0))
    return dict(feet_x=[T.X_BED, T.X_W1], part_B_rests_on_x=[T.RIB_X[0], T.RAMP_X1], centre_of_mass_x=dict(part_A=r2(xa, 1), part_B=r2(xb, 1), no_can=r2(cg(None), 1), can_seated=r2(cg(E.XC), 1), can_at_the_front_edge=r2(cg(E.X1), 1), can_at_the_ramp_end=r2(cg(T.RAMP_X1), 1)),
                hardware_g_EST=hw, can_g=mc, part_B_alone_on_A=r2(xb, 1), note="EST. All inside the feet, so the stack does not tip while the can is on part B. Nothing holds part A against a sideways push of the hand; tape on the feet is advised")


if __name__ == "__main__":
    os.makedirs(HERE + "/stl", exist_ok=True)
    am, bm = pose_a(), pose_b()
    a, a_t = CB.export("peg_base_A_DRAFT", am, "Strap face x 22 on the bed, room side up; holes and nut pockets lie flat as in the tray print")
    b, b_t = CB.export("floor_strip_B_DRAFT", bm, "On end, can axis up, as the gondola tub prints")
    e_old = CB.estimate(CB.pose_tub(M.TUB)); k = CB.SLICED_TUB["grams"] / e_old["grams"]; rate = CB.SLICED_TUB["grams"] / CB.SLICED_TUB["minutes"]
    strap = T.PART_A ^ box(-100, 200, -T.YS, T.YS, -200, 200); thin = T.PART_A - box(-100, 200, -T.YS, T.YS, -200, 200); es, et = CB.estimate(strap), CB.estimate(thin)
    a["plastic_cm3_by_region"] = round(es["plastic_cm3"] + et["plastic_cm3"], 1); a["regions"] = dict(strap=es, walls_struts_tongues=et); b["plastic_cm3_by_region"] = b["plastic_cm3"]
    for d in (a, b):
        d["grams_EST"] = round(d["plastic_cm3_by_region"] * CB.RHO_PLA * k, 1); d["minutes_EST"] = int(round(d["plastic_cm3_by_region"] * CB.RHO_PLA * k / rate))
        d["grams_EST_whole_mesh_formula"] = round(d["plastic_cm3"] * CB.RHO_PLA * k, 1); d["minutes_EST_whole_mesh_formula"] = int(round(d["plastic_cm3"] * CB.RHO_PLA * k / rate))
    total = dict(grams_EST=round(a["grams_EST"] + b["grams_EST"], 1), minutes_EST=a["minutes_EST"] + b["minutes_EST"], grams_EST_whole_mesh_formula=round(a["grams_EST_whole_mesh_formula"] + b["grams_EST_whole_mesh_formula"], 1),
                 minutes_EST_whole_mesh_formula=a["minutes_EST_whole_mesh_formula"] + b["minutes_EST_whole_mesh_formula"], solid_cm3=round(a["solid_cm3"] + b["solid_cm3"], 1),
                 note="EST from the mesh (1.2 shell, 15 %% infill inside), scaled on the one sliced tub (%.1f g, %d min, factor %.2f, %.2f g per min). Plus or minus 30 %%. Not sliced. "
                      "First figure: part A taken in two regions (the strap, and the thin walls taken solid). Second figure: the formula of ../es_build.py on the whole mesh, which counts the skin of the thin walls against the strap and so takes the strap as nearly solid" % (CB.SLICED_TUB["grams"], CB.SLICED_TUB["minutes"], k, rate))
    oh = {}
    for key, t, lab in (("A", a_t, label_a), ("B", b_t, label_b)):
        L = [o for o in CB.overhangs(t, lab, 45.0)]; kinds = {}
        for o in L: kinds.setdefault(o["what"].split(":")[0], []).append(o)
        oh[key] = dict(summary=[dict(what=kk, patches=len(v), area_mm2=round(sum(o["area_mm2"] for o in v), 1), largest_span=max(min(o["size_xy"]) for o in v), steepest_deg_off_vertical=max(o["steepest_deg_off_vertical"] for o in v)) for kk, v in kinds.items()],
                       other=[o for o in L if o["what"].startswith("other")])
    stand = {}
    for key, t, d in (("A", a_t, a), ("B", b_t, b)):
        fl = (t.triangles_center[:, 2] < 0.05) & (t.face_normals[:, 2] < -0.99); stand[key] = dict(height=d["size"][2], first_layer_area_mm2=round(float(t.area_faces[fl].sum())), footprint=d["size"][:2])
    # one plate, both parts
    pa, pb = (88.0, 128.0), (190.0, 128.0)
    span = [pa[0] - a["size"][0] / 2, pb[0] + b["size"][0] / 2, 128.0 - max(a["size"][1], b["size"][1]) / 2, 128.0 + max(a["size"][1], b["size"][1]) / 2]; between = (pb[0] - b["size"][0] / 2) - (pa[0] + a["size"][0] / 2)
    plates = [("1 DRAFT test piece, PLA, part A peg base and part B floor strip on end", lambda: [(A_NAME, [(A_NAME, a_t, CB.MAIN)], pa), (B_NAME, [(B_NAME, b_t, CB.MAIN)], pb)])]
    ok3 = True; err = None; info = {}
    try:
        dst, notes = CB.write(OUT, plates, "DRAFT peg test piece"); info = CB.inspect(dst); info["parent_notes"] = notes; info["bytes"] = os.path.getsize(dst)
    except Exception as ex:
        ok3 = False; err = repr(ex); print("3MF writer failed:", err)
    good = bool(ok3 and info["zip_ok"] and len(info["plates"]) == 1 and all(info["plates"]) and not info["names_with_characters_bambu_refuses"] and all((info["inherits_group"] or ["", "", ""])[1:3]) and info["triangles"] > 0 and not info["has_gcode"] and len(info["objects"]) == 2)
    rows, ref = matched(); mo = motion(); stab = stability(a["grams_EST"], b["grams_EST"])
    one = lambda d: bool(d["watertight"] and d["manifold_ok"] and d["pieces"] == 1)
    clear = all(v["overlap_mm3"] == 0.0 for p in mo.values() if isinstance(p, dict) for v in p.values() if isinstance(v, dict) and "overlap_mm3" in v)
    stop = [mo[k]["on the stop"] for k in mo if k.startswith("dome")]
    cg = stab["centre_of_mass_x"]
    checks = [dict(check="part A is ONE watertight body", result="PASS" if one(a) else "FAIL", detail="pieces %d, watertight %s, %s" % (a["pieces"], a["watertight"], " x ".join("%.1f" % v for v in a["size"]))),
              dict(check="part B is ONE watertight body", result="PASS" if one(b) else "FAIL", detail="pieces %d, watertight %s, %s" % (b["pieces"], b["watertight"], " x ".join("%.1f" % v for v in b["size"]))),
              dict(check="both parts fit one 256 bed together (250 used)", result="PASS" if a["fits"] and b["fits"] and span[0] >= 3 and span[1] <= 253 and span[2] >= 3 and span[3] <= 253 and between >= 5 else "FAIL",
                   detail="on the plate x %.0f to %.0f, y %.0f to %.0f, %.0f between the parts" % (span[0], span[1], span[2], span[3], between)),
              dict(check="no face steeper than 45 deg needs supports (EST from the mesh, not a slicer)", result="PASS" if not oh["A"]["other"] and not oh["B"]["other"] else "FAIL",
                   detail="; ".join("%s %s: %d patches, %.0f mm2, span %.1f" % (kk, s["what"], s["patches"], s["area_mm2"], s["largest_span"]) for kk in ("A", "B") for s in oh[kk]["summary"]) or "none"),
              dict(check="profile and heights match the design (%d values)" % len(rows), result="PASS" if all(r["result"] == "PASS" for r in rows) else "FAIL", detail="see matched_values"),
              dict(check="part B slides down over part A and the screws with no overlap, at dome tops %.1f, %.1f and %.1f" % (E.P_LO, E.SET, E.P_HI), result="PASS" if clear else "FAIL",
                   detail="on the stop: B to A %.2f (resting), B to screws and nuts %s" % (stop[0]["B_to_A"], ", ".join("%.2f" % s["B_to_screws_and_nuts"] for s in stop))),
              dict(check="seated can touches the floor and the back rib and nothing else", result="PASS" if mo["seated can"]["overlap_with_B_mm3_can_0p05_under_size"] == 0.0 and mo["seated can"]["gap_to_back_rib"] < 0.05 and mo["seated can"]["gap_to_floor"] < 0.05 else "FAIL",
                   detail="limit 0.05 (the can solid has flats). Gap to the rib %.3f, to the floor %.3f, end play %.1f to a tongue" % (mo["seated can"]["gap_to_back_rib"], mo["seated can"]["gap_to_floor"], mo["seated can"]["end_play_to_a_tongue"])),
              dict(check="stack stands on the table with the can anywhere on part B (EST)", result="PASS" if T.X_BED + 5 < min(cg["no_can"], cg["can_seated"]) and cg["can_at_the_ramp_end"] < T.X_W1 - 3 and T.X_BED + 5 < stab["part_B_alone_on_A"] < T.X_W1 - 5 else "FAIL",
                   detail="feet x %.0f to %.0f; centre of mass x %.1f with no can, %.1f can seated, %.1f can at the ramp end" % (T.X_BED, T.X_W1, cg["no_can"], cg["can_seated"], cg["can_at_the_ramp_end"])),
              dict(check="3MF written by the fixed writer, opens as a zip, plate named, no name Bambu Studio refuses, filament presets have a system parent", result="PASS" if good else "FAIL", detail=err or "%d bytes, objects: %s" % (info["bytes"], "; ".join(info["objects"]))),
              dict(check="sliced, no supports, no warnings", result="NOT RUN", detail="Bambu Studio was not started (instruction). Mass, time and supports are estimates until the file is sliced"),
              dict(check="opens in Bambu Studio without an error box", result="NOT RUN", detail="Bambu Studio was not started"),
              dict(check="part B on end (%.0f high on a %.0f x %.0f foot) stays on the bed" % (b["size"][2], b["size"][0], b["size"][1]), result="NOT RUN", detail="needs a print. A brim is advised"),
              dict(check="fit of the notches on the tongues (0.3 play each side) and of the nuts in the pockets", result="NOT RUN", detail="needs a print"),
              dict(check="the bench test itself", result="NOT RUN", detail="nothing printed")]
    res = dict(status="DRAFT test piece. Not sliced, not printed", parts=dict(A=a, B=b), total=total, standing=stand, overhangs=oh, matched_values=rows, motion=mo, stability_EST=stab, file=info,
               writer="print_file_load_fix/bambu_out_fixed.write_3mf: ran" if ok3 else "FAILED: " + str(err), checks=checks,
               key=dict(table_below_seat=-T.TABLE, strap_underside_above_table=T.LEG_ROOM, wall_top_below_seat=-T.SH, rib_corner=[T.RIB_X[1], r2(T.RIB_Z)], floor_strip_half_width=T.HYB, strap_length=2 * T.YS, ramp_x=[E.TRAY_X0, T.RAMP_X1],
                        can_drop_from_ramp_end_to_table=r2(E.ztop(T.RAMP_X1) - T.TABLE, 1), tongue_top_above_seat=T.TG_Z, guided_from_B_above_stop=r2(T.TG_Z - (E.zf(T.TG_X[1]) + 0.0), 1)))
    json.dump(res, open(HERE + "/pt_result.json", "w"), indent=1, default=float)
    print(json.dumps(dict(checks=checks, A=a, B=b, total=total, stand=stand, oh=oh, matched=[(r["value"], r["test_piece"], r["design"], r["result"]) for r in rows], motion=mo, stab=stab), indent=1, default=float))
