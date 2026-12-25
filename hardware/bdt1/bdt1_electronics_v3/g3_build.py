"""Bambu Studio project and command line slice for the Glacier Station electronics v3 parts.
Run:  py -B g3_build.py        GLACIER_ELECTRONICS_V3_PRINT_THIS.3mf (4 named plates), slice_result.json
Uses bambu_out_fixed.py (copy of ../print_file_load_fix/bambu_out_fixed.py) and the X1C presets in order_station/bambu (read only).
Command line slicing only: the Bambu Studio window is never opened and no load test is made (owner instruction). Writes in this folder only."""
import sys, os, json
sys.dont_write_bytecode = True
import numpy as np, trimesh
import g3_model as G
import bambu_out_fixed as B

HERE = G.HERE; ROOT = os.path.dirname(os.path.dirname(HERE)); OUT = "GLACIER_ELECTRONICS_V3_PRINT_THIS.3mf"


def tm(m):
    b = m.bounding_box(); m = m.translate((-b[0], -b[1], -b[2])); g = m.to_mesh()
    t = trimesh.Trimesh(np.array(g.vert_properties)[:, :3].astype(float), np.array(g.tri_verts), process=False); t.merge_vertices(); return t


if __name__ == "__main__":
    T = {k: tm(G.POSE[k](m)) for k, m in G.PRINTED.items()}
    grey = HERE + "/_fil_grey_pla.json"
    if not os.path.exists(grey): grey = B.filament_preset("Bambu PLA Basic @BBL X1C", "PLA grey (Glacier Station)", "#8E9089", grey)
    white = B.osb(ROOT) + "/presets/filament_white_PLA.json"
    proc = dict(layer_height="0.2", wall_loops="4", sparse_infill_density="30%", top_shell_layers="4", bottom_shell_layers="4", enable_support="0", brim_type="auto_brim", skirt_loops="0", curr_bed_type="Textured PEI Plate")
    size = lambda k: (T[k].extents[0], T[k].extents[1])
    sets = [["rack_v3"], ["deck_tray_v3", "deck_peg", "deck_peg"], ["tower_v3"], ["stop_pod"]]
    plates = [[(G.NAMES[k], [(k, T[k], 1)], xy) for k, xy in B.shelf_layout(ks, size, x0=40.0, y0=20.0)] for ks in sets]
    names = ["GREY PLA - rack v3 for both boards (inside the room tower)", "GREY PLA - deck tray v3 and 2 pegs (on top of the tower deck)", "GREY PLA - ROOM TOWER v3 with the tall window (replaces the tower on bench set plate 2)", "GREY PLA or any colour - STOP button pod (on the wall beside the lift)"]
    res = dict(file=OUT)
    res["plates"] = B.slice_and_save(HERE, ROOT, OUT, plates, names, [grey, white], proc, "Glacier Station electronics v3")
    res["settings"] = "X1C, 0.4 nozzle, 0.20 layer, 4 walls, 30 % infill on every plate (the bench set tower setting), 4 top and 4 bottom layers, supports off, auto brim, textured PEI, Bambu PLA Basic profile. Grams include the purge line"
    res["load_test"] = "not made: the owner asked that Bambu Studio is not opened. The file was written by bambu_out_fixed.py and sliced by the command line only"
    json.dump(res, open(HERE + "/slice_result.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
