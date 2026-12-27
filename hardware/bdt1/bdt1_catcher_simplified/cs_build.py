"""DRAFT gondola print file for the tongue catcher. Copied from ../gondola_cart_mount/cm_build.py and changed here; that file is not edited.
Changes against cm_build.py:
  - the tub is cs_model.TUB_NEW (floor slot lengthened to x 31, same opening through the belly skin). Every other part is the current gondola.
  - only the gondola file is written (the hanger file does not change), named GONDOLA_FOR_CATCHER_DRAFT_DO_NOT_PRINT.3mf.
  - Bambu Studio is NOT started, so the file is not sliced here. The 3MF is written by the same writer (bambu_out_fixed.write_3mf), with the
    project settings taken from the current gondola print file, the plate names set and the filament parents set the way
    bambu_out_fixed.slice_and_save does it for an unsliced file.
Run:  py -B cs_build.py        STL of the changed tub, the 3MF and build_result.json, in this folder only."""
import sys, os, json, re, zipfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np, trimesh
import cs_model as N
M, G = N.M, N.G
sys.path.append(DC + "/print_file_load_fix")
import bambu_out_fixed as B             # read only: the fixed writer (safe plate names, filament presets with a system parent)

OUT = "GONDOLA_FOR_CATCHER_DRAFT_DO_NOT_PRINT.3mf"
REF = DC + "/gondola_cart_mount/GONDOLA_PLA_WHITE_BLUE_PRINT_THIS.3mf"      # project settings (X1C, PLA Matte white and tower blue) are read from this file
MAIN, ACC = 1, 2                         # filament slots: 1 white, 2 tower blue
TUB_NAME = "DRAFT gondola tub for the tongue catcher"


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
def pose_tub():
    m = M.PRINT["tub_cart"][2](N.TUB_NEW); b = m.bounding_box()                          # on end, track direction up, as the current tub
    return m.translate([-b[0], -b[1], -b[2]]).set_tolerance(1e-4).simplify(1e-4)
def mine(k): return tm(M.print_pose(k))
def basket(k): return tm(G.print_pose(k))


def p_tub(): return [(TUB_NAME, [(TUB_NAME, tm(pose_tub()), MAIN)], (128.0, 128.0)), (M.PRINT["lock_cap"][0], [(M.PRINT["lock_cap"][0], mine("lock_cap"), MAIN)], (40.0, 40.0))]
def p_walls(acc):
    return [("End wall +y", [("End wall +y", basket("end_wall_pos"), MAIN), ("Skyline inlay +y", basket("inlay_pos"), acc)], (80.0, 128.0)),
            ("End wall -y", [("End wall -y", basket("end_wall_neg"), MAIN), ("Skyline inlay -y", basket("inlay_neg"), acc)], (176.0, 128.0))]
def p_trim(acc):
    return [("Roof half shell", [("Roof half shell", basket("roof"), acc)], (90.0, 128.0)), ("Front stripe", [("Front stripe", basket("stripe"), acc)], (170.0, 128.0))]


PLATES = [("1 DRAFT DO NOT PRINT, WHITE PLA, changed gondola tub (on end) and lock screw cap", p_tub),
          ("2 WHITE PLA end walls with BLUE skyline inlay, AMS two colour (unchanged)", lambda: p_walls(ACC)),
          ("3 BLUE PLA, roof and front stripe (unchanged)", lambda: p_trim(ACC))]


def write():
    dst = HERE + "/" + OUT; src = HERE + "/_src.3mf"
    if os.path.exists(dst): os.remove(dst)
    B.write_3mf(src, [f() for _, f in PLATES], REF, "DRAFT gondola for the tongue catcher, do not print")
    with zipfile.ZipFile(src) as z: keep = {n: z.read(n) for n in z.namelist()}
    b = keep["Metadata/model_settings.config"]
    for i, (pn, _) in enumerate(PLATES, 1):                                              # plate names, as slice_and_save.name_plates
        b = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=B.safe_name(pn): mo.group(1) + pn.encode() + mo.group(2), b)
    keep["Metadata/model_settings.config"] = b
    keep["Metadata/project_settings.config"], notes = B.set_parents(keep["Metadata/project_settings.config"])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, v in keep.items(): z.writestr(n, v)
    os.remove(src)
    return dst, notes


def inspect(dst):
    with zipfile.ZipFile(dst) as z:
        names = z.namelist(); ps = json.loads(z.read("Metadata/project_settings.config")); ms = z.read("Metadata/model_settings.config").decode()
        bad = z.testzip()
    plates = re.findall(r'key="plater_name" value="([^"]*)"', ms); objs = re.findall(r'<object id="\d+"><metadata key="name" value="([^"]*)"', ms)
    illegal = [n for n in plates + objs if re.search(r'[<>:/\\|?*"]', n)]
    return dict(zip_ok=bad is None, files=len(names), plates=plates, objects=objs, names_with_characters_bambu_refuses=illegal, printer=ps.get("printer_settings_id"), filament_presets=ps.get("filament_settings_id"),
                inherits_group=ps.get("inherits_group"), filament_colour=ps.get("filament_colour"), layer_height=ps.get("layer_height"), enable_support=ps.get("enable_support"), curr_bed_type=ps.get("curr_bed_type"),
                has_gcode=any(n.endswith(".gcode") for n in names))


if __name__ == "__main__":
    os.makedirs(HERE + "/stl", exist_ok=True)
    m = pose_tub(); t = tm(m); p = HERE + "/stl/tub_cart_DRAFT_for_catcher.stl"; t.export(p); t2 = trimesh.load(p); t2.merge_vertices()
    old = M.print_pose("tub_cart"); ext = np.array(t.extents)
    part = dict(part="tub_cart_DRAFT_for_catcher", size=np.round(ext, 1).tolist(), size_current_tub=np.round(np.array(tm(old).extents), 1).tolist(), cm3=round(m.volume() / 1000, 2), cm3_current_tub=round(old.volume() / 1000, 2),
                watertight=bool(t2.is_watertight), manifold_ok=str(m.status()).endswith("NoError"), pieces=len(m.decompose()), fits=bool(max(ext) <= 250))
    print(part)
    dst, notes = write(); info = inspect(dst)
    # what the cut does to printing on end (track direction up): flat edges that have to bridge
    bridges = dict(floor_slot_extension_edge=N.SLOT_X0 - N.EXT_X0, belly_opening="pointed ends at 45 degrees, no bridge, as the finger slot",
                   note="EST. The tub prints on end. The lengthened floor slot adds one flat edge %.0f long that bridges. Not sliced here, so supports and warnings are NOT confirmed" % (N.SLOT_X0 - N.EXT_X0))
    res = dict(file=OUT, status="DRAFT, do not print. Not sliced: Bambu Studio was not started", part=part, project=info, parent_notes=notes, printing=bridges,
               checks=[dict(check="changed tub is one watertight piece and fits the X1 bed", result="PASS" if part["watertight"] and part["manifold_ok"] and part["pieces"] == 1 and part["fits"] else "FAIL"),
                       dict(check="3MF opens as a zip, 3 named plates, no name Bambu Studio refuses, filament presets have a system parent",
                            result="PASS" if info["zip_ok"] and len(info["plates"]) == 3 and all(info["plates"]) and not info["names_with_characters_bambu_refuses"] and all((info["inherits_group"] or ["", "", ""])[1:3]) else "FAIL"),
                       dict(check="sliced with no supports", result="NOT RUN", detail="Bambu Studio was not started")])
    json.dump(res, open(HERE + "/build_result.json", "w"), indent=1); print(json.dumps(res, indent=1))
