"""DRAFT print files for the slim tray with M5 screw pegs. Pattern of the earlier build scripts (read only).
  TRAY_SLIM_DRAFT_DO_NOT_PRINT.3mf            one plate, one piece, standing on its front flange (front face down)
  GONDOLA_FOR_SCREW_PEGS_DRAFT_DO_NOT_PRINT.3mf   gondola with the draft tub (ledge turned, two 14 peg holes); other parts unchanged
Bambu Studio is NOT started, so nothing is sliced. Mass and time are estimates from the mesh.
Run:  py -B es_build.py"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(1, DC + "/bdt1_catcher_E_pegs_in_tray")
import numpy as np, trimesh
import es_model as E
import ce_build as CB                    # read only: mesh helpers and the 3MF wrapper of the printed-peg build (its main part does not run on import)
M, G, B = E.M, E.G, CB.B
CB.HERE = HERE                            # the helpers write into THIS folder
OUT_TRAY = "TRAY_SLIM_DRAFT_DO_NOT_PRINT.3mf"; OUT_GON = "GONDOLA_FOR_SCREW_PEGS_DRAFT_DO_NOT_PRINT.3mf"
TUB_NAME = "DRAFT gondola tub for the screw pegs"; TRAY_NAME = "DRAFT slim tray, one piece"
BEFORE = json.load(open(DC + "/bdt1_catcher_E_pegs_in_tray/build_result.json"))["parts"]["tray"]


def pose_tray(): return CB.seat(E.CATCHER.rotate((0.0, 90.0, 0.0)))        # front flange on the bed, wall end up
def back(lo, hi, zmax):
    """print-frame box back to model x, y, z ranges (text)."""
    bb = E.CATCHER.bounding_box(); x = (bb[3] - hi[2], bb[3] - lo[2]); z = (lo[0] + bb[2], hi[0] + bb[2]); y = (lo[1] + bb[1], hi[1] + bb[1])
    return x, y, z


def label(lo, hi):
    x, y, z = back(lo, hi, 0); sx, sy, sz = x[1] - x[0], y[1] - y[0], z[1] - z[0]
    near = lambda v, t, e=1.5: abs(v - t) < e
    if x[0] > E.TRAY_X1 - 3.0 and sx < 3.0: return "bed"
    if sy < 9 and sz < 7 and x[1] < -35: return "top of a clamp screw hole (5.5, lying flat)"
    if sz < 7 and sx < 7 and min(abs(y[0]), abs(y[1])) >= E.YA0 - 1: return "top of a 6 beam sensor hole"
    if sx < 12 and sy < 12 and z[1] < E.XM_TOP + 1 and abs(abs((y[0] + y[1]) / 2) - E.YP) < 6: return "peg hole or nut pocket in the strap (lying flat)"
    if x[1] < E.JOG_X[0] + 1 and x[0] > E.JOG_X[1] - 2 and min(abs(y[0]), abs(y[1])) > 38: return "inner face of the arm where it turns in to the C-beam, 45 deg"
    return "other: x %.0f to %.0f, y %.0f to %.0f, z %.0f to %.0f" % (x[0], x[1], y[0], y[1], z[0], z[1])


if __name__ == "__main__":
    os.makedirs(HERE + "/stl", exist_ok=True)
    tray_m = pose_tray(); tub_m = CB.pose_tub(E.TUB_E); old_m = CB.pose_tub(M.TUB)
    tray, tray_t = CB.export("tray_slim_DRAFT", tray_m, "Standing on its front flange, wall end up")
    tub, tub_t = CB.export("tub_cart_DRAFT_for_screw_pegs", tub_m, "On end, track direction up, as the current tub")
    e_old = CB.estimate(old_m); k = CB.SLICED_TUB["grams"] / e_old["grams"]; rate = CB.SLICED_TUB["grams"] / CB.SLICED_TUB["minutes"]
    for d in (tray, tub):
        d["grams_EST"] = round(d["grams"] * k, 0); d["minutes_EST"] = int(round(d["grams"] * k / rate / 5.0) * 5); d["hours_EST"] = round(d["grams"] * k / rate / 60.0, 1)
    oh = [o for o in CB.overhangs(tray_t, label, 45.0) if o["what"] != "bed"]
    kinds = {}
    for o in oh: kinds.setdefault(o["what"].split(":")[0], []).append(o)
    oh_sum = [dict(what=kk, patches=len(v), area_mm2=round(sum(o["area_mm2"] for o in v), 0), largest_span=max(min(o["size_xy"]) for o in v), steepest_deg_off_vertical=max(o["steepest_deg_off_vertical"] for o in v)) for kk, v in kinds.items()]
    lab = lambda lo, hi: "x %.0f to %.0f, up %.0f to %.0f" % (lo[0], hi[0], lo[2], hi[2])
    a_new = CB.overhangs(tub_t, lab); a_old = CB.overhangs(CB.tm(old_m), lab); tot = lambda L: round(sum(o["area_mm2"] for o in L), 0)
    # first layer and slenderness of the standing print
    fl = tray_t.triangles_center[:, 2] < 0.05; n = tray_t.face_normals[:, 2] < -0.99; foot = float(tray_t.area_faces[fl & n].sum()); fv = tray_t.triangles[fl & n].reshape(-1, 3)
    stand = dict(height=tray["size"][2], first_layer_area_mm2=round(foot), first_layer_box=[round(float(v), 1) for v in (fv.max(0) - fv.min(0))[:2]] if len(fv) else None,
                 note="tall print on a narrow first layer. A brim is advised. Whether it stays on the bed and does not shake at the top is UNVERIFIED")
    p_tray = lambda: [(TRAY_NAME, [(TRAY_NAME, tray_t, CB.MAIN)], (128.0, 128.0))]
    p_tub = lambda: [(TUB_NAME, [(TUB_NAME, tub_t, CB.MAIN)], (128.0, 128.0)), (M.PRINT["lock_cap"][0], [(M.PRINT["lock_cap"][0], CB.mine("lock_cap"), CB.MAIN)], (40.0, 40.0))]
    p_walls = lambda: [("End wall +y", [("End wall +y", CB.basket("end_wall_pos"), CB.MAIN), ("Skyline inlay +y", CB.basket("inlay_pos"), CB.ACC)], (80.0, 128.0)),
                       ("End wall -y", [("End wall -y", CB.basket("end_wall_neg"), CB.MAIN), ("Skyline inlay -y", CB.basket("inlay_neg"), CB.ACC)], (176.0, 128.0))]
    p_trim = lambda: [("Roof half shell", [("Roof half shell", CB.basket("roof"), CB.ACC)], (90.0, 128.0)), ("Front stripe", [("Front stripe", CB.basket("stripe"), CB.ACC)], (170.0, 128.0))]
    files = {}; ok3 = True; err = None
    try:
        for out, plates, title in ((OUT_TRAY, [("1 DRAFT DO NOT PRINT, PLA, slim tray standing on its front flange", p_tray)], "DRAFT slim tray, do not print"),
                                   (OUT_GON, [("1 DRAFT DO NOT PRINT, WHITE PLA, changed gondola tub (on end) and lock screw cap", p_tub), ("2 WHITE PLA end walls with BLUE skyline inlay, AMS two colour (unchanged)", p_walls),
                                              ("3 BLUE PLA, roof and front stripe (unchanged)", p_trim)], "DRAFT gondola for the screw pegs, do not print")):
            dst, notes = CB.write(out, plates, title); info = CB.inspect(dst); info["parent_notes"] = notes; info["bytes"] = os.path.getsize(dst); files[out] = info
    except Exception as ex:
        ok3 = False; err = repr(ex); print("3MF writer failed:", err)
    def good(i, nplates): return bool(i["zip_ok"] and len(i["plates"]) == nplates and all(i["plates"]) and not i["names_with_characters_bambu_refuses"] and all((i["inherits_group"] or ["", "", ""])[1:3]) and i["triangles"] > 0 and not i["has_gcode"])
    one = lambda d: bool(d["watertight"] and d["manifold_ok"] and d["pieces"] == 1)
    ext = tray["size"]; bad = [o for o in oh if o["what"].startswith("other")]
    checks = [dict(check="slim tray is ONE watertight body (cradle, web, strap, arms, clamp plates)", result="PASS" if one(tray) else "FAIL", detail="pieces %d, watertight %s" % (tray["pieces"], tray["watertight"])),
              dict(check="slim tray fits the X1 bed in one piece (256, 250 used)", result="PASS" if tray["fits"] else "FAIL", detail="%s as it stands on the bed" % " x ".join("%.1f" % v for v in ext)),
              dict(check="draft tub is one watertight body and fits the bed", result="PASS" if one(tub) and tub["fits"] else "FAIL", detail=" x ".join("%.1f" % v for v in tub["size"])),
              dict(check="slim tray: no face steeper than 45 deg needs supports (standing on its front flange)", result="PASS" if not bad else "FAIL",
                   detail="EST from the mesh, not from a slicer. Down-facing faces more than 45 deg off vertical: %s" % ("; ".join("%s: %d patches, %.0f mm2, span %.0f" % (s["what"], s["patches"], s["area_mm2"], s["largest_span"]) for s in oh_sum) or "none")),
              dict(check="both 3MF files written by the fixed writer, open as a zip, plates named, no name Bambu Studio refuses, filament presets have a system parent", result="PASS" if ok3 and good(files[OUT_TRAY], 1) and good(files[OUT_GON], 3) else "FAIL",
                   detail=err or "tray file %d bytes, gondola file %d bytes" % (files[OUT_TRAY]["bytes"], files[OUT_GON]["bytes"])),
              dict(check="tall standing print stays on the bed and prints clean at the top", result="NOT RUN", detail="%.0f high on a first layer of %.0f mm2. Needs a slice and a print to know" % (stand["height"], stand["first_layer_area_mm2"])),
              dict(check="sliced, no supports, no warnings", result="NOT RUN", detail="Bambu Studio was not started (instruction). Mass, time and supports are estimates until the files are sliced"),
              dict(check="opens in Bambu Studio without an error box", result="NOT RUN", detail="Bambu Studio was not started")]
    as_used = [round(float(v), 1) for v in (np.array(E.CATCHER.bounding_box()[3:]) - np.array(E.CATCHER.bounding_box()[:3]))]
    res = dict(status="DRAFT, do not print. Not sliced: Bambu Studio was not started", parts=dict(tray=tray, tub=tub), size_as_it_sits_on_the_lift=as_used,
               before_after=dict(before=dict(size=BEFORE["size"], solid_cm3=BEFORE["solid_cm3"], grams_EST=BEFORE["grams_EST"], hours_EST=BEFORE["hours_EST"]),
                                 after=dict(size_as_it_sits=as_used, solid_cm3=tray["solid_cm3"], grams_EST=tray["grams_EST"], hours_EST=tray["hours_EST"]),
                                 mass_cut_percent=round(100 * (1 - tray["grams_EST"] / BEFORE["grams_EST"])), note="EST, both from the same mesh estimate scaled on the one sliced tub. Plus or minus 30 %"),
               standing_print=stand, tray_overhangs=dict(summary=oh_sum, patches=oh),
               tub_overhangs=dict(down_facing_area_mm2_present=tot(a_old), draft=tot(a_new), patches_present=len(a_old), patches_draft=len(a_new), note="the two 14 peg holes print as round holes in an upright wall when the tub prints on end"),
               files=files, writer="print_file_load_fix/bambu_out_fixed.write_3mf: ran" if ok3 else "FAILED: " + str(err), checks=checks)
    json.dump(res, open(HERE + "/build_result.json", "w"), indent=1, default=float)
    print(json.dumps(dict(checks=checks, tray=tray, tub=tub, before_after=res["before_after"], stand=stand, oh=oh_sum, other=[o for o in oh if o["what"].startswith("other")][:12]), indent=1, default=float))
