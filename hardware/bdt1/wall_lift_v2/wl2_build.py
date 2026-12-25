"""STL files, WALL_LIFT_V2_PRINT_THIS.3mf and the slice for wall lift v2.   Run: py wl2_check.py, then py wl2_build.py
3MF writer: ../print_file_load_fix/bambu_out_fixed.py (read only; plate names made safe, filament presets given a system parent).
Writes in this folder only."""
import sys, os, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE); sys.path.append(HERE + "/../print_file_load_fix")
import numpy as np, trimesh
import wl2_model as W
import bambu_out_fixed as B

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = "WALL_LIFT_V2_PRINT_THIS.3mf"
NAMES = ["1 Wall lift v2 - top end mount, bottom end mount, motor cover (grey ASA, no supports)"]


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)


if __name__ == "__main__":
    os.makedirs(HERE + "/stl", exist_ok=True); parts = []; objs = []
    xs = {"top_mount": 58.0, "bottom_mount": 128.0, "motor_cover": 198.0}
    for k, (name, _, _, how) in W.PRINT.items():
        m = W.print_pose(k); t = tm(m); p = HERE + "/stl/" + k + ".stl"; t.export(p)
        t2 = trimesh.load(p); t2.merge_vertices()
        parts.append(dict(part=k, name=name, how=how, size=np.round(t.extents, 1).tolist(), cm3=round(m.volume() / 1000, 1), watertight=bool(t2.is_watertight), pieces=len(m.decompose())))
        print(parts[-1]); objs.append((name, [(name, t, 1)], (xs[k], 128.0)))
    grey = B.filament_preset("Bambu ASA @BBL X1C", "ASA grey (wall lift v2)", "#8E9089", HERE + "/_fil_grey_asa.json")
    other = B.filament_preset("Bambu ASA @BBL X1C", "ASA white (not used)", "#FFFFFF", HERE + "/_fil_white_asa.json")
    proc = dict(layer_height="0.2", wall_loops="4", sparse_infill_density="25%", top_shell_layers="5", bottom_shell_layers="4", enable_support="0", brim_type="auto_brim", curr_bed_type="Textured PEI Plate")
    sl = B.slice_and_save(HERE, ROOT, OUT, [objs], NAMES, [grey, other], proc, "Wall lift v2") if grey and other else None
    if os.path.exists(HERE + "/_fil_white_asa.json"): os.remove(HERE + "/_fil_white_asa.json")
    res = dict(parts=parts, plates=sl, settings="X1C, 0.4 nozzle, 0.20 layer, 4 walls, 25 % infill, 5 top and 4 bottom layers, no supports, auto brim, textured PEI, Bambu ASA profile",
               note="grams include the purge line. The saved 3MF is unsliced; it slices when opened.")
    json.dump(res, open(HERE + "/slice_result.json", "w"), indent=1)
    J = json.load(open(HERE + "/check_wall_lift_v2.json")); J["slice"] = res; json.dump(J, open(HERE + "/check_wall_lift_v2.json", "w"), indent=1)
    print("sliced" if sl else "NOT sliced")
