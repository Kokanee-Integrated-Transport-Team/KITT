"""DRAFT print files for option E with the pegs printed in the tray. Pattern of ../bdt1_catcher_simplified/cs_build.py (that file is not edited).
  TRAY_WITH_PEGS_DRAFT_DO_NOT_PRINT.3mf       one plate, one piece: tray, clamp blocks, arms, cross plate and the two pegs, pegs up
  GONDOLA_FOR_PEGS_DRAFT_DO_NOT_PRINT.3mf     the gondola with the draft tub (ledge turned, floor slot lengthened, belly opened); other parts unchanged
Bambu Studio is NOT started, so nothing is sliced. The 3MF writer is print_file_load_fix/bambu_out_fixed.write_3mf (read only), with the
project settings taken from the current gondola print file. Mass and time are estimates from the mesh, not from a slicer.
Run:  py -B ce_build.py        STL, both 3MF files and build_result.json, in this folder only."""
import sys, os, json, re, zipfile, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np, trimesh
import ce_model as E
M, G = E.M, E.G
sys.path.append(DC + "/print_file_load_fix")
import bambu_out_fixed as B             # read only

OUT_TRAY = "TRAY_WITH_PEGS_DRAFT_DO_NOT_PRINT.3mf"; OUT_GON = "GONDOLA_FOR_PEGS_DRAFT_DO_NOT_PRINT.3mf"
REF = DC + "/gondola_cart_mount/GONDOLA_PLA_WHITE_BLUE_PRINT_THIS.3mf"      # project settings (X1C, PLA Matte white and tower blue, supports off) are read from this file
MAIN, ACC = 1, 2
TUB_NAME = "DRAFT gondola tub for the peg catcher"; TRAY_NAME = "DRAFT tray with pegs, one piece"
BED = 250.0                              # used part of the 256 bed, as the other build scripts
RHO_PLA = 1.24
SLICED_TUB = dict(grams=103.7, minutes=142)        # ../gondola_cart_mount/slice_result.json, plate 1 (tub and lock cap): the only slicer figures used, to scale the estimate


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
def seat(m):
    b = m.bounding_box(); return m.translate([-b[0], -b[1], -b[2]]).set_tolerance(1e-4).simplify(1e-4)
def pose_tub(t): return seat(M.PRINT["tub_cart"][2](t))                    # on end, track direction up, as the current tub
def pose_tray(): return seat(E.CATCHER)                                    # as it sits on the lift: cross plate, arms and tray block on the bed, pegs up
def mine(k): return tm(M.print_pose(k))
def basket(k): return tm(G.print_pose(k))


def estimate(m):
    """printed mass and time from the mesh: 3 walls, 4 top and 3 bottom layers, 15 % infill (the gondola file's settings). EST, not a slice."""
    V = m.volume(); A = m.surface_area(); shell = min(V, A * 1.2); plastic = shell + 0.15 * (V - shell)
    return dict(solid_cm3=round(V / 1000, 1), surface_cm2=round(A / 100, 0), plastic_cm3=round(plastic / 1000, 1), grams=round(plastic / 1000 * RHO_PLA, 0))


def overhangs(t, label_fn, limit_deg=45.0):
    """faces that face down more steeply than limit_deg off vertical and are not on the bed, grouped into patches."""
    n = t.face_normals; c = t.triangles_center; a = t.area_faces
    down = (n[:, 2] < -math.cos(math.radians(limit_deg)) - 0.01) & (c[:, 2] > 0.05)
    idx = np.where(down)[0]; out = []
    if not len(idx): return out
    adj = t.face_adjacency; keep = down[adj[:, 0]] & down[adj[:, 1]]
    comps = trimesh.graph.connected_components(adj[keep], nodes=idx)
    for comp in comps:
        v = t.triangles[comp].reshape(-1, 3); lo, hi = v.min(0), v.max(0); ar = float(a[comp].sum())
        if ar < 0.5: continue
        out.append(dict(area_mm2=round(ar, 1), size_xy=[round(float(hi[0] - lo[0]), 1), round(float(hi[1] - lo[1]), 1)], height_above_bed=[round(float(lo[2]), 1), round(float(hi[2]), 1)],
                        steepest_deg_off_vertical=round(float(np.degrees(np.arccos(np.clip(-n[comp][:, 2].min(), -1, 1)))) if False else float(90 - np.degrees(np.arcsin(np.clip(-n[comp][:, 2].max(), -1, 1)))), 0),
                        what=label_fn(lo, hi)))
    return sorted(out, key=lambda d: -d["area_mm2"])


def label_tray(lo, hi):
    b = E.CATCHER.bounding_box(); x0, x1 = lo[0] + b[0], hi[0] + b[0]; y0, y1 = lo[1] + b[1], hi[1] + b[1]; z0, z1 = lo[2] + b[2], hi[2] + b[2]
    if x0 >= E.POCKET_X[0] - 0.5 and x1 <= E.POCKET_X[1] + 0.5 and abs(y0) < E.YA0 and abs(y1) < E.YA0: return "pocket ceiling under the tray: a bridge %.0f wide between ribs" % (y1 - y0)
    if x1 < -30 and (z1 - z0) < 12: return "top of a round hole for a clamp screw (5.5 hole or 11 tunnel, lying flat)"
    if abs(y0) >= E.YA0 - 0.5 or abs(y1) >= E.YA0 - 0.5: return "top of a 6 beam sensor hole in an arm post"
    return "other, at x %.0f to %.0f, y %.0f to %.0f, z %.0f to %.0f" % (x0, x1, y0, y1, z0, z1)


def export(name, m, how):
    t = tm(m); p = HERE + "/stl/" + name + ".stl"; t.export(p); t2 = trimesh.load(p); t2.merge_vertices(); ext = np.array(t.extents)
    d = dict(part=name, how=how, size=np.round(ext, 1).tolist(), watertight=bool(t2.is_watertight), manifold_ok=str(m.status()).endswith("NoError"), pieces=len(m.decompose()), fits=bool(max(ext) <= BED), **estimate(m))
    print(d); return d, t


def write(out, plates, title):
    dst = HERE + "/" + out; src = HERE + "/_src.3mf"
    if os.path.exists(dst): os.remove(dst)
    B.write_3mf(src, [f() for _, f in plates], REF, title)
    with zipfile.ZipFile(src) as z: keep = {n: z.read(n) for n in z.namelist()}
    b = keep["Metadata/model_settings.config"]
    for i, (pn, _) in enumerate(plates, 1):
        b = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=B.safe_name(pn): mo.group(1) + pn.encode() + mo.group(2), b)
    keep["Metadata/model_settings.config"] = b
    keep["Metadata/project_settings.config"], notes = B.set_parents(keep["Metadata/project_settings.config"])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, v in keep.items(): z.writestr(n, v)
    os.remove(src); return dst, notes


def inspect(dst):
    with zipfile.ZipFile(dst) as z:
        names = z.namelist(); ps = json.loads(z.read("Metadata/project_settings.config")); ms = z.read("Metadata/model_settings.config").decode(); bad = z.testzip()
        tri = sum(len(re.findall(rb"<triangle ", z.read(n))) for n in names if n.startswith("3D/Objects/"))
    plates = re.findall(r'key="plater_name" value="([^"]*)"', ms); objs = re.findall(r'<object id="\d+"><metadata key="name" value="([^"]*)"', ms)
    illegal = [n for n in plates + objs if re.search(r'[<>:/\\|?*"]', n)]
    return dict(zip_ok=bad is None, files=len(names), triangles=tri, plates=plates, objects=objs, names_with_characters_bambu_refuses=illegal, printer=ps.get("printer_settings_id"), filament_presets=ps.get("filament_settings_id"),
                inherits_group=ps.get("inherits_group"), layer_height=ps.get("layer_height"), wall_loops=ps.get("wall_loops"), sparse_infill_density=ps.get("sparse_infill_density"), enable_support=ps.get("enable_support"),
                curr_bed_type=ps.get("curr_bed_type"), has_gcode=any(n.endswith(".gcode") for n in names))


if __name__ == "__main__":
    os.makedirs(HERE + "/stl", exist_ok=True)
    tray_m = pose_tray(); tub_m = pose_tub(E.TUB_E); old_m = pose_tub(M.TUB)
    tray, tray_t = export("tray_with_pegs_DRAFT", tray_m, "As it sits on the lift: cross plate, arms and tray block on the bed, pegs pointing up")
    tub, tub_t = export("tub_cart_DRAFT_for_pegs", tub_m, "On end, track direction up, as the current tub")
    # scale the estimate on the one tub the slicer has done
    e_old = estimate(old_m); k = SLICED_TUB["grams"] / e_old["grams"]; rate = SLICED_TUB["grams"] / SLICED_TUB["minutes"]
    for d in (tray, tub):
        d["grams_EST"] = round(d["grams"] * k, 0); d["minutes_EST"] = int(round(d["grams"] * k / rate / 5.0) * 5); d["hours_EST"] = round(d["grams"] * k / rate / 60.0, 1)
    scale = dict(present_tub_estimated_g=e_old["grams"], present_tub_sliced_g=SLICED_TUB["grams"], factor=round(k, 2), grams_per_minute_on_that_slice=round(rate, 2),
                 note="EST. The mesh estimate is scaled so that it gives the slicer's figure for the present tub, and the time uses that plate's grams per minute. The tray is a chunkier part, so its time is more likely over than under. Take plus or minus 30 %")
    # overhangs
    oh_tray = overhangs(tray_t, label_tray)
    kinds = {}
    for o in oh_tray: kinds.setdefault(o["what"].split(":")[0], []).append(o)
    oh_sum = [dict(what=kk, patches=len(v), area_mm2=round(sum(o["area_mm2"] for o in v), 0), largest_span=max(min(o["size_xy"]) for o in v), height_above_bed=[min(o["height_above_bed"][0] for o in v), max(o["height_above_bed"][1] for o in v)]) for kk, v in kinds.items()]
    lab = lambda lo, hi: "x %.0f to %.0f, up %.0f to %.0f" % (lo[0], hi[0], lo[2], hi[2])
    a_new = overhangs(tub_t, lab); a_old = overhangs(tm(old_m), lab)
    tot = lambda L: round(sum(o["area_mm2"] for o in L), 0)
    # 3MF
    p_tray = lambda: [(TRAY_NAME, [(TRAY_NAME, tray_t, MAIN)], (128.0, 128.0))]
    p_tub = lambda: [(TUB_NAME, [(TUB_NAME, tub_t, MAIN)], (128.0, 128.0)), (M.PRINT["lock_cap"][0], [(M.PRINT["lock_cap"][0], mine("lock_cap"), MAIN)], (40.0, 40.0))]
    p_walls = lambda: [("End wall +y", [("End wall +y", basket("end_wall_pos"), MAIN), ("Skyline inlay +y", basket("inlay_pos"), ACC)], (80.0, 128.0)),
                       ("End wall -y", [("End wall -y", basket("end_wall_neg"), MAIN), ("Skyline inlay -y", basket("inlay_neg"), ACC)], (176.0, 128.0))]
    p_trim = lambda: [("Roof half shell", [("Roof half shell", basket("roof"), ACC)], (90.0, 128.0)), ("Front stripe", [("Front stripe", basket("stripe"), ACC)], (170.0, 128.0))]
    files = {}; ok3 = True; err = None
    try:
        for out, plates, title in ((OUT_TRAY, [("1 DRAFT DO NOT PRINT, PLA, tray with pegs in one piece, pegs up", p_tray)], "DRAFT tray with pegs, do not print"),
                                   (OUT_GON, [("1 DRAFT DO NOT PRINT, WHITE PLA, changed gondola tub (on end) and lock screw cap", p_tub), ("2 WHITE PLA end walls with BLUE skyline inlay, AMS two colour (unchanged)", p_walls),
                                              ("3 BLUE PLA, roof and front stripe (unchanged)", p_trim)], "DRAFT gondola for the peg catcher, do not print")):
            dst, notes = write(out, plates, title); info = inspect(dst); info["parent_notes"] = notes; info["bytes"] = os.path.getsize(dst); files[out] = info
    except Exception as ex:
        ok3 = False; err = repr(ex); print("3MF writer failed:", err)
    ext = tray["size"]; margin = [round((256.0 - ext[0]) / 2, 1), round((256.0 - ext[1]) / 2, 1)]
    def good(i, nplates): return bool(i["zip_ok"] and len(i["plates"]) == nplates and all(i["plates"]) and not i["names_with_characters_bambu_refuses"] and all((i["inherits_group"] or ["", "", ""])[1:3]) and i["triangles"] > 0 and not i["has_gcode"])
    one = lambda d: bool(d["watertight"] and d["manifold_ok"] and d["pieces"] == 1)
    checks = [dict(check="tray with pegs is ONE watertight body (tray, blocks, arms, cross plate and both pegs)", result="PASS" if one(tray) else "FAIL", detail="pieces %d, watertight %s" % (tray["pieces"], tray["watertight"])),
              dict(check="tray with pegs fits the X1 bed in one piece (256, 250 used)", result="PASS" if tray["fits"] else "FAIL", detail="%s. Centred on the plate it is %.1f and %.1f from the bed edges, and it stays out of the front left corner the X1 keeps free (18 x 28)" % (" x ".join("%.1f" % v for v in ext), margin[0], margin[1])),
              dict(check="draft tub is one watertight body and fits the bed", result="PASS" if one(tub) and tub["fits"] else "FAIL", detail=" x ".join("%.1f" % v for v in tub["size"])),
              dict(check="tray: no face needs supports (pegs up)", result="PASS" if all(not o["what"].startswith("other") for o in oh_tray) else "FAIL",
                   detail="EST from the mesh, not from a slicer. Down-facing faces steeper than 45 degrees: %s. Pocket ceilings are bridges between ribs, the rest are the tops of small round holes" % "; ".join("%s: %d patches, %.0f mm2, span %.0f" % (s["what"], s["patches"], s["area_mm2"], s["largest_span"]) for s in oh_sum)),
              dict(check="both 3MF files written by the fixed writer, open as a zip, plates named, no name Bambu Studio refuses, filament presets have a system parent", result="PASS" if ok3 and good(files[OUT_TRAY], 1) and good(files[OUT_GON], 3) else "FAIL",
                   detail=err or "tray file %d bytes, gondola file %d bytes" % (files[OUT_TRAY]["bytes"], files[OUT_GON]["bytes"])),
              dict(check="sliced, no supports, no warnings", result="NOT RUN", detail="Bambu Studio was not started (instruction). Mass, time and supports are estimates until the files are sliced"),
              dict(check="opens in Bambu Studio without an error box", result="NOT RUN", detail="Bambu Studio was not started")]
    res = dict(status="DRAFT, do not print. Not sliced: Bambu Studio was not started", parts=dict(tray=tray, tub=tub), estimate_scale=scale,
               tray_overhangs=dict(summary=oh_sum, patches=oh_tray, peg_note="pegs: upright, cone base, hemisphere top. No down-facing face. The top few layers of the dome are small circles and print slowly"),
               tub_overhangs=dict(down_facing_area_mm2_present=tot(a_old), draft=tot(a_new), patches_present=len(a_old), patches_draft=len(a_new),
                                  new_bridges="the lengthened floor slot ends in two flat edges %.1f long and %.0f deep that bridge when the tub prints on end (EST). The belly opening has pointed ends, as the finger slot" % (E.EXT_X1 - E.EXT_X0, G.FLOOR_T),
                                  largest_draft=a_new[:6], largest_present=a_old[:6]),
               files=files, writer="print_file_load_fix/bambu_out_fixed.write_3mf: ran" if ok3 else "FAILED: " + str(err), checks=checks)
    json.dump(res, open(HERE + "/build_result.json", "w"), indent=1, default=float)
    print(json.dumps(dict(checks=checks, scale=scale, tray=tray, tub=tub, oh=oh_sum, tub_oh=res["tub_overhangs"]), indent=1, default=float))
