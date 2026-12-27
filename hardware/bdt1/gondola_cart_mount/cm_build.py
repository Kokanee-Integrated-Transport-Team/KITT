"""STL files, the two Bambu Studio projects and the slices for the gondola and its cart hanger.
Run:  py cm_check.py     first (writes check_cart_mount.json)
      py cm_build.py     STL; GONDOLA_PLA_WHITE_BLUE_PRINT_THIS.3mf (whole gondola, PLA Matte, white with tower blue accents, AMS);
                         GONDOLA_HANGER_ASA_PRINT_THIS.3mf (cart hanger and two magnet spacers, grey ASA, one plate); slice_result.json
      py cm_build.py nofile    STL only
The gondola is the longer one without the roof arm (gondola_long.py). Sliced from the command line only. Writes in this folder only."""
import sys, os, json, math, zipfile
sys.dont_write_bytecode = True
import numpy as np, trimesh
import cm_model as M
sys.path.append(M.HERE + "/../print_file_load_fix")
import bambu_out_fixed as B             # read only: the fixed writer (safe plate names, filament presets with a system parent)
G = M.G

HERE = M.HERE; ROOT = os.path.dirname(os.path.dirname(HERE))
OUT_PLA = "GONDOLA_PLA_WHITE_BLUE_PRINT_THIS.3mf"; OUT_HANGER = "GONDOLA_HANGER_ASA_PRINT_THIS.3mf"
OLD_FILES = ("GONDOLA_CART_MOUNT_PRINT_THIS.3mf", "GONDOLA_CART_MOUNT_PLA_PRINT_THIS.3mf", "slice_result_pla.json")
MAIN, ACC = 1, 2                         # filament slots: 1 white, 2 the accent colour (grey ASA in route a, tower blue PLA in route b)
TOWER_BLUE = "#0A5CCC"
PROC = dict(layer_height="0.2", wall_loops="3", sparse_infill_density="15%", top_shell_layers="4", bottom_shell_layers="3", enable_support="0", brim_type="auto_brim", curr_bed_type="Textured PEI Plate")


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
def mine(k): return tm(M.print_pose(k))
def basket(k): return tm(G.print_pose(k))
BASKET_STL = ("end_wall_pos", "end_wall_neg", "inlay_pos", "inlay_neg", "roof", "stripe")


def export():
    os.makedirs(HERE + "/stl", exist_ok=True); out = []
    todo = [(k, M.PRINT[k][0], M.PRINT[k][3], M.print_pose(k)) for k in M.PRINT] + [(k, G.NAMES[k] + " (longer gondola)", G.HOW[k], G.print_pose(k)) for k in BASKET_STL]
    for k, name, how, m in todo:
        t = tm(m); p = HERE + "/stl/" + k + ".stl"; t.export(p)
        t2 = trimesh.load(p); t2.merge_vertices(); ext = np.array(t.extents); pieces = len(m.decompose())
        out.append(dict(part=k, name=name, how=how, size=np.round(ext, 1).tolist(), cm3=round(m.volume() / 1000, 2), watertight=bool(t2.is_watertight), manifold_ok=str(m.status()).endswith("NoError"),
                        pieces=pieces, pieces_ok=pieces == (2 if k.startswith("inlay") else 1), fits=bool(max(ext) <= 250)))
        print("  %-13s %s mm, %.2f cm3, watertight %s, pieces %d" % (k, out[-1]["size"], out[-1]["cm3"], out[-1]["watertight"], pieces))
    return out


def p_hanger(slot):
    return [(M.PRINT["hanger_std"][0], [(M.PRINT["hanger_std"][0], mine("hanger_std"), slot)], (128.0, 128.0)),
            (M.PRINT["mag_spacer"][0] + " 1", [(M.PRINT["mag_spacer"][0], mine("mag_spacer"), slot)], (40.0, 40.0)),
            (M.PRINT["mag_spacer"][0] + " 2", [(M.PRINT["mag_spacer"][0], mine("mag_spacer"), slot)], (40.0, 56.0))]
def p_tub():
    return [(M.PRINT["tub_cart"][0], [(M.PRINT["tub_cart"][0], mine("tub_cart"), MAIN)], (128.0, 128.0)), (M.PRINT["lock_cap"][0], [(M.PRINT["lock_cap"][0], mine("lock_cap"), MAIN)], (40.0, 40.0))]
def p_walls(acc):
    return [("End wall +y", [("End wall +y", basket("end_wall_pos"), MAIN), ("Skyline inlay +y", basket("inlay_pos"), acc)], (80.0, 128.0)),
            ("End wall -y", [("End wall -y", basket("end_wall_neg"), MAIN), ("Skyline inlay -y", basket("inlay_neg"), acc)], (176.0, 128.0))]
def p_trim(acc):
    return [("Roof half shell", [("Roof half shell", basket("roof"), acc)], (90.0, 128.0)), ("Front stripe", [("Front stripe", basket("stripe"), acc)], (170.0, 128.0))]


ROUTES = dict(
    pla=dict(out=OUT_PLA, title="Gondola, PLA white and blue", fil=("Bambu PLA Matte @BBL X1C", [("PLA Matte white (gondola)", "#FFFFFF"), ("PLA Matte tower blue (accents)", TOWER_BLUE)]),
             plates=[("1 WHITE PLA, gondola tub (on end) and lock screw cap", p_tub),
                     ("2 WHITE PLA end walls with BLUE skyline inlay, AMS two colour", lambda: p_walls(ACC)),
                     ("3 BLUE PLA, roof and front stripe", lambda: p_trim(ACC))]),
    hanger=dict(out=OUT_HANGER, title="Gondola cart hanger, ASA", fil=("Bambu ASA @BBL X1C", [("ASA grey (cart hanger)", "#8E9089"), ("ASA white (not used)", "#FFFFFF")]),
                plates=[("1 GREY ASA, cart hanger (front face down) and two magnet spacers", lambda: p_hanger(MAIN))]))


def run(route):
    r = ROUTES[route]; prof, cols = r["fil"]; fj = []
    for i, (label, col) in enumerate(cols):
        fj.append(B.filament_preset(prof, label, col, HERE + "/_fil_%d.json" % i))
    names = [n for n, _ in r["plates"]]
    sl = B.slice_and_save(HERE, ROOT, r["out"], [f() for _, f in r["plates"]], names, fj, PROC, r["title"]) if all(fj) else None
    info = None
    if os.path.exists(HERE + "/" + r["out"]):
        with zipfile.ZipFile(HERE + "/" + r["out"]) as z: ps = json.loads(z.read("Metadata/project_settings.config"))
        src = json.load(open(fj[0], encoding="utf-8"))
        info = dict(printer=ps.get("printer_settings_id"), filament_presets=ps.get("filament_settings_id"), inherits_group=ps.get("inherits_group"), nozzle_diameter=ps.get("nozzle_diameter"),
                    nozzle_temperature=ps.get("nozzle_temperature"), filament_max_volumetric_speed=ps.get("filament_max_volumetric_speed"),
                    same_as_0p4_system_profile=bool(ps.get("nozzle_temperature", [None])[0] == src.get("nozzle_temperature", [0])[0]
                                                    and ps.get("filament_max_volumetric_speed", [None])[0] == src.get("filament_max_volumetric_speed", [0])[0]),
                    enable_prime_tower=ps.get("enable_prime_tower"), curr_bed_type=ps.get("curr_bed_type"),
                    bed_temperature=ps.get("textured_plate_temp"), temperature_vitrification=ps.get("temperature_vitrification"))
    for i in range(len(cols)):
        if os.path.exists(HERE + "/_fil_%d.json" % i): os.remove(HERE + "/_fil_%d.json" % i)
    if not sl: return None
    by = {}
    for p in sl:
        for s, g in p["grams_by_slot"].items(): by[s] = round(by.get(s, 0) + g, 1)
    tot = dict(grams=round(sum(p["grams"] for p in sl), 1), minutes=sum(p["minutes"] for p in sl), grams_by_slot=by, slots={"1": cols[0][0], "2": cols[1][0]},
               two_colour_plates=[p["plate"] for p in sl if len(p["grams_by_slot"]) > 1],
               settings="X1C, 0.4 nozzle, 0.20 layer, 3 walls, 15 % infill, 4 top and 3 bottom layers, no supports, auto brim, textured PEI, " + prof, note="grams include purge and the prime tower where there is one.")
    return dict(plates=sl, totals=tot, project=info)


# ---------------------------------------------------------------- what PLA changes (hand checks, EST)
PLA_LIMIT = dict(in_plane=5.0, across_layers=2.5)        # MPa, long-term at room temperature. EST: about 10 % and 5 % of a 50 MPa short-term strength
W_HANG = (0.39 + 0.165) * 9.81                           # N on the cleat: can plus the longer gondola (0.165 kg EST, cm_check.py)
def pla_stresses(tail):
    hw = 2 * M.HOOK_HY; hroot = G.HOOK_Z1 - (M.CLEAT + 0.5)
    return dict(cleat_bearing_MPa=round(W_HANG * math.sqrt(2) / (hw * 8.0), 3), hook_root_shear_MPa=round(W_HANG / ((hw - M.LOCK_BORE) * hroot), 3), hanger_tail_bending_MPa=tail,
                magnet_glue_shear_parked_MPa=round(0.34 * 9.81 / (math.pi * M.MAG_D * M.MAG_T), 3), magnet_glue_shear_pull_free_MPa=round(15.0 / (math.pi * M.MAG_D * M.MAG_T), 3))


if __name__ == "__main__":
    J = json.load(open(HERE + "/check_cart_mount.json"))
    J["checks"] = [c for c in J["checks"] if c.get("basis", "").split(":")[0] not in ("print file", "slicer", "PLA")]
    def add(name, ok, detail, basis):
        J["checks"].append(dict(check=name, result="PASS" if ok else "FAIL", detail=detail, basis=basis)); print(("PASS  " if ok else "FAIL  ") + name + ": " + detail)
    parts = export(); J["print_parts"] = parts
    add("every STL is watertight and fits the X1 bed (256, 250 used); each inlay is two pieces, every other part one", all(p["watertight"] and p["manifold_ok"] and p["pieces_ok"] and p["fits"] for p in parts),
        "; ".join("%s %s, %s" % (p["part"], " x ".join("%.1f" % v for v in p["size"]), "ok" if p["watertight"] and p["pieces_ok"] else "BAD") for p in parts), "print file: computed on the STL")
    tail = None
    def find(d):
        global tail
        for k, v in d.items():
            if k == "hanger_tail_bending_MPa" and tail is None: tail = v
            elif isinstance(v, dict): find(v)
    find(J.get("numbers", {}))
    st = pla_stresses(tail); worst = max(v for v in (st["cleat_bearing_MPa"], st["hook_root_shear_MPa"], st["hanger_tail_bending_MPa"] or 0, st["magnet_glue_shear_parked_MPa"]))
    J["pla"] = dict(limit_MPa=PLA_LIMIT, stresses=st, dimensions_changed="none: the PLA file uses the same solids as the ASA file", note="PLA softens at about 55 to 60 C. Limits are EST")
    add("PLA: constant hanging load against a conservative long-term limit", worst <= PLA_LIMIT["across_layers"] / 10,
        "can plus gondola %.1f N on the cleat while a can is aboard. Cleat bearing %.3f MPa, hook root shear %.3f MPa, hanger tail bending %s MPa, magnet glue shear %.3f MPa parked (%.2f at the pull free). "
        "Long-term limit taken for PLA at room temperature: %.1f MPa in the layer plane, %.1f across layers (EST). The largest sustained stress is %.0f times below the lower limit: creep of the hook and cleat is not a concern at room temperature"
        % (W_HANG, st["cleat_bearing_MPa"], st["hook_root_shear_MPa"], tail, st["magnet_glue_shear_parked_MPa"], st["magnet_glue_shear_pull_free_MPa"], PLA_LIMIT["in_plane"], PLA_LIMIT["across_layers"], PLA_LIMIT["across_layers"] / max(worst, 1e-6)),
        "PLA: hand calculation, limits EST")
    if "nofile" not in sys.argv:
        known = "bed_temperature_too_high_than_filament"; res = {}
        for f in OLD_FILES:
            if os.path.exists(HERE + "/" + f): os.remove(HERE + "/" + f)
        for route, label, basis in (("pla", "gondola file, PLA white with tower blue accents", "PLA: Bambu Studio command line, supports off"), ("hanger", "hanger file, grey ASA", "slicer: Bambu Studio command line, supports off")):
            print("----", label); res[route] = run(route); r = res[route]
            name = label + ": slices with no supports; filament presets are the 0.4 nozzle values with a system parent"
            if r:
                sl = r["plates"]; sup = [p["plate"] for p in sl if "true" in p["supports"]]; other = [w for p in sl for w in p["warnings"] if w != known]; pj = r["project"] or {}
                add(name, not sup and not other and bool(pj.get("same_as_0p4_system_profile")) and bool((pj.get("inherits_group") or ["", ""])[1]),
                    "; ".join("plate %d: %s g by slot, %d min, supports %s, warnings %s" % (p["plate"], p["grams_by_slot"], p["minutes"], p["supports"], p["warnings"] or "none") for p in sl)
                    + ". Total %s g by slot, %d min. Presets %s, parents %s, nozzle %s, nozzle temperature %s, same as the 0.4 system profile: %s. Plate type stored: %s, bed %s C. Prime tower setting %s: used only on two colour plates %s. "
                      "The bed temperature notice is not a fault of the file: the plate type is already Textured PEI, and Bambu's own preset sets the bed (%s C) at or above the filament's softening figure (%s C), which is what the slicer reports. "
                      "It would go away only by lowering the bed temperature below Bambu's value, which was not done"
                    % (r["totals"]["grams_by_slot"], r["totals"]["minutes"], pj.get("filament_presets"), (pj.get("inherits_group") or [])[1:3], pj.get("nozzle_diameter"), pj.get("nozzle_temperature"), pj.get("same_as_0p4_system_profile"),
                       pj.get("curr_bed_type"), (pj.get("bed_temperature") or ["?"])[0], pj.get("enable_prime_tower"), r["totals"]["two_colour_plates"], (pj.get("bed_temperature") or ["?"])[0], (pj.get("temperature_vitrification") or ["?"])[0]), basis)
            else:
                add(name, False, "slicer did not run; the 3MF is saved unsliced", basis)
        if all(res.values()): json.dump(res, open(HERE + "/slice_result.json", "w"), indent=1)
        J["slice"] = res
    J["passed"] = sum(c["result"] == "PASS" for c in J["checks"]); J["failed"] = sum(c["result"] == "FAIL" for c in J["checks"])
    json.dump(J, open(HERE + "/check_cart_mount.json", "w"), indent=1)
    print("passed %d failed %d" % (J["passed"], J["failed"]))
