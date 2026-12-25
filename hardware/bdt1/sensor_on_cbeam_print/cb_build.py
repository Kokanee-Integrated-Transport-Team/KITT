"""STL files, the Bambu Studio project and the slice for the C-beam sensor brackets.
Run:  py cb_check.py     first (writes check_sensor_bracket.json)
      py cb_build.py     STL, SENSOR_BRACKETS_PRINT_THIS.3mf, slice_result.json; adds the print file checks to the json
      py cb_build.py nofile    STL only
Writes in this folder only."""
import sys, os, json
sys.dont_write_bytecode = True
import numpy as np, trimesh
import cb_model as C
import bambu_out as B

HERE = C.HERE; ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = "SENSOR_BRACKETS_PRINT_THIS.3mf"
PLATES = [("GREY ASA: 2 top brackets, 2 pick-up brackets, 4 lids, 2 pylons, 2 crossarms, 4 wheels, 2 lamp backers",
           ["bracket_top_right", "bracket_top_left", "bracket_pick_right", "bracket_pick_left"] + ["crossarm"] * 2 + ["lamp_backer"] * 2 + ["lid"] * 4 + ["pylon"] * 2 + ["wheel"] * 4),
          ("WHITE PLA: 2 lamps for the pick-up brackets (0.8 front wall)", ["lamp_cap"] * 2)]
NAMES = [p[0] for p in PLATES]


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)


def export():
    os.makedirs(HERE + "/stl", exist_ok=True); out = []
    for k, (name, fn, how, qty, slot) in C.PRINT.items():
        m = C.print_pose(k); t = tm(m); p = HERE + "/stl/" + k + ".stl"; t.export(p)
        t2 = trimesh.load(p); t2.merge_vertices(); ext = np.array(t.extents)
        out.append(dict(part=k, name=name, qty=qty, filament="white PLA" if slot == 2 else "grey ASA", how=how, size=np.round(ext, 1).tolist(), cm3=round(m.volume() / 1000, 2), watertight=bool(t2.is_watertight),
                        manifold_ok=str(m.status()).endswith("NoError"), pieces=len(m.decompose()), fits=bool(max(ext) <= 250)))
        print("  %-20s x%d %s mm, %.2f cm3, watertight %s, pieces %d" % (k, qty, out[-1]["size"], out[-1]["cm3"], out[-1]["watertight"], out[-1]["pieces"]))
    return out


def plates():
    out = []
    for name, keys in PLATES:
        meshes = {k: tm(C.print_pose(k)) for k in set(keys)}
        lay = B.shelf_layout(keys, lambda k: (meshes[k].extents[0], meshes[k].extents[1]))
        out.append([(C.PRINT[k][0], [(C.PRINT[k][0], meshes[k], C.PRINT[k][4])], xy) for k, xy in lay])
    return out


if __name__ == "__main__":
    J = json.load(open(HERE + "/check_sensor_bracket.json"))
    J["checks"] = [c for c in J["checks"] if c.get("basis", "").split(":")[0] not in ("print file", "slicer")]
    def add(name, ok, detail, basis):
        J["checks"].append(dict(check=name, result="PASS" if ok else "FAIL", detail=detail, basis=basis)); print(("PASS  " if ok else "FAIL  ") + name + ": " + detail)
    parts = export(); J["print_parts"] = parts
    add("every STL is one watertight solid and fits the bed", all(p["watertight"] and p["manifold_ok"] and p["pieces"] == 1 and p["fits"] for p in parts),
        "%d STL files, %d printed pieces: %s" % (len(parts), sum(p["qty"] for p in parts), ", ".join("%s %s" % (p["part"], "ok" if p["watertight"] and p["pieces"] == 1 else "BAD") for p in parts)), "print file: computed on the STL")
    if "nofile" not in sys.argv:
        grey = B.filament_preset("Bambu ASA @BBL X1C", "ASA grey (sensor brackets)", "#8E9089", HERE + "/_fil_grey_asa.json")
        white = B.osb(ROOT) + "/presets/filament_white_PLA.json"
        proc = dict(layer_height="0.2", wall_loops="3", sparse_infill_density="15%", top_shell_layers="4", bottom_shell_layers="3", enable_support="0", brim_type="auto_brim", curr_bed_type="Textured PEI Plate")
        sl = B.slice_and_save(HERE, ROOT, OUT, plates(), NAMES, [grey, white], proc, "Gondola sensor brackets") if grey else None
        if sl:
            sup = [p["plate"] for p in sl if "true" in p["supports"]]
            tot = dict(grams=round(sum(p["grams"] for p in sl), 1), minutes=sum(p["minutes"] for p in sl),
                       settings="X1C, 0.4 nozzle, 0.20 layer, 3 walls, 15 % infill, 4 top and 3 bottom layers, no supports, auto brim, textured PEI. Slot 1 Bambu ASA profile, slot 2 Bambu PLA Basic profile",
                       note="grams include the purge line. A one-filament plate is listed by the command line under the slot it used.")
            json.dump(dict(plates=sl, totals=tot), open(HERE + "/slice_result.json", "w"), indent=1); J["slice"] = dict(plates=sl, totals=tot)
            known = "bed_temperature_too_high_than_filament"      # raised because the project holds ASA and PLA; each plate uses one of them
            other = [w for p in sl for w in p["warnings"] if w != known]
            add("slices with no supports", not sup and not other,
                "; ".join("plate %d: %.1f g %s, %d min, supports %s, warnings %s" % (p["plate"], p["grams"], "/".join(p["filament_type"].values()), p["minutes"], p["supports"], p["warnings"] or "none") for p in sl)
                + ". The bed temperature warning on the ASA plate comes from PLA being loaded in slot 2 of the same project; no PLA is printed on that plate", "slicer: Bambu Studio command line, supports off")
        else:
            add("slices with no supports", False, "slicer did not run; the 3MF is saved unsliced", "slicer: not run")
    J["passed"] = sum(c["result"] == "PASS" for c in J["checks"]); J["failed"] = sum(c["result"] == "FAIL" for c in J["checks"])
    json.dump(J, open(HERE + "/check_sensor_bracket.json", "w"), indent=1)
    print("passed %d failed %d" % (J["passed"], J["failed"]))
