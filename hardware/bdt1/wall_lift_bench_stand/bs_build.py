"""STL files, BENCH_STAND_PRINT_THIS.3mf, slice_result.json.  Run: py -B bs_build.py    Command line slice only. Writes in this folder only."""
import sys, os, json, zipfile
sys.dont_write_bytecode = True
import numpy as np, trimesh
import bs_model as S
sys.path.append(S.HERE + "/../print_file_load_fix")
import bambu_out_fixed as B
HERE = S.HERE; ROOT = os.path.dirname(os.path.dirname(HERE)); OUT = "BENCH_STAND_PRINT_THIS.3mf"
def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
os.makedirs(HERE + "/stl", exist_ok=True); objs = []; parts = []
pos = dict(stop_holder=[(85.0, 128.0)], foot_pad=[(165.0 + 50 * i, 100.0 + 56 * j) for i in (0, 1) for j in (0, 1)])
for k, (name, _, _, qty, how) in S.PRINT.items():
    m = S.print_pose(k); t = tm(m); p = HERE + "/stl/" + k + ".stl"; t.export(p); t2 = trimesh.load(p); t2.merge_vertices()
    parts.append(dict(part=k, name=name, qty=qty, how=how, size=np.round(t.extents, 1).tolist(), cm3=round(m.volume() / 1000, 1), watertight=bool(t2.is_watertight), pieces=len(m.decompose()))); print(parts[-1])
    for i, xy in enumerate(pos[k]): objs.append((name if qty == 1 else "%s %d" % (name, i + 1), [(name, t, 1)], xy))
fil = [B.filament_preset("Bambu ASA @BBL X1C", n, c, HERE + f) for n, c, f in (("ASA grey (bench stand)", "#8E9089", "/_f0.json"), ("ASA white (not used)", "#FFFFFF", "/_f1.json"))]
proc = dict(layer_height="0.2", wall_loops="3", sparse_infill_density="15%", top_shell_layers="4", bottom_shell_layers="3", enable_support="0", brim_type="auto_brim", curr_bed_type="Textured PEI Plate")
sl = B.slice_and_save(HERE, ROOT, OUT, [objs], ["1 Bench stand - STOP button holder and four foot pads (grey ASA, no supports)"], fil, proc, "Wall lift bench stand")
for f in ("/_f0.json", "/_f1.json"):
    if os.path.exists(HERE + f): os.remove(HERE + f)
with zipfile.ZipFile(HERE + "/" + OUT) as z: ps = json.loads(z.read("Metadata/project_settings.config")); bad = z.testzip()
json.dump(dict(parts=parts, plates=sl, filament_presets=ps.get("filament_settings_id"), parents=ps.get("inherits_group"), zip_ok=bad is None,
               settings="X1C, 0.4 nozzle, 0.20 layer, 3 walls, 15 % infill, no supports, auto brim, textured PEI, Bambu ASA profile"), open(HERE + "/slice_result.json", "w"), indent=1)
print(sl, ps.get("filament_settings_id"), ps.get("inherits_group"))
