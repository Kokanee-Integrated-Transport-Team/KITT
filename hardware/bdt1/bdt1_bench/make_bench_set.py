"""Glacier Station (train can unloader, layout P3) bench set: one Bambu 3MF, packed on as few 256 x 256 plates as practical.

Reads the print-pose STL files of ../pusher_test_p3/stl (read only; nothing in that folder is changed).
The electronics bay is left out. Parts keep the print orientation of the P3 build; one gauge is turned 90 degrees flat on the bed.
3MF writer copied from ../sensor_housings_signals/sig_build.py (write_3mf), with per-part print settings added.
Slicing route as ../pusher_test_p3/make_train_lifter_p3.py (Bambu Studio command line, X1C 0.4 preset, PLA).

Run:  py -B make_bench_set.py            checks, 3MF, slice, picture
      py -B make_bench_set.py noslice    checks, unsliced 3MF, picture
"""
import sys, os, json, math, re, subprocess, uuid, zipfile
sys.dont_write_bytecode = True
import numpy as np
import trimesh
from shapely.geometry import box as sbox
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DC = os.path.dirname(HERE)
STL = DC + "/pusher_test_p3/stl"
OSB = os.path.dirname(DC) + "/order_station/bambu"
OUT = "BDT1_BENCH_PRINT_THIS.3mf"
BED = 256.0
EDGE = 3.0                                   # parts stay this far inside the bed edge
GAP = 4.0                                    # least distance between parts
KEEP = sbox(0.0, 0.0, 18.0, 28.0)            # front left corner the X1 keeps free (as the other project files)

NAMES = dict(tower="Room tower with deck, motor seat and rod blocks", wall_stand="Wall stand: land, two rod posts, switch pedestals, beam post", carriage_w="Wall carriage with the long rack",
             carriage_r="Room carriage with the short rack", room_plate="Room plate", wall_plate="Wall plate", room_stand="Room stand with switch pedestals and beam post",
             bench_ramp="Bench ramp with fences, stop and beam 2 posts (bench only)", tie_bar="Tie bar and wire route", pinion_p2="Pinion, 14 teeth, collar pocket",
             setting_gauge="Setting gauge", outline_gauge="Train outline gauge 45 x 80")
SHORT = dict(tower="Room tower", wall_stand="Wall stand", carriage_w="Wall carriage", carriage_r="Room carriage", room_plate="Room plate", wall_plate="Wall plate", room_stand="Room stand",
             bench_ramp="Bench ramp", tie_bar="Tie bar", pinion_p2="Pinion", setting_gauge="Setting gauge", outline_gauge="Outline gauge")
HOW = dict(tower="On its back: deck and rod bores upright", wall_stand="As used", carriage_w="Top face down, pin bosses up", carriage_r="Top face down, pin bosses up", room_plate="As used, edge up",
           wall_plate="As used, edge up", room_stand="As used", bench_ramp="As used", tie_bar="On its side", pinion_p2="Gear down, hub up", setting_gauge="Lugs up", outline_gauge="On its end")
QTY = dict(tower=1, wall_stand=1, carriage_w=1, carriage_r=1, room_plate=1, wall_plate=1, room_stand=1, bench_ramp=1, tie_bar=2, pinion_p2=1, setting_gauge=1, outline_gauge=1)

# print settings. File default = "standard"; the loaded parts get their own settings in the 3MF
STD = dict(wall_loops="2", sparse_infill_density="15%")
STRONG = dict(wall_loops="4", sparse_infill_density="30%")
SOLID = dict(wall_loops="4", sparse_infill_density="100%")
SET = dict(tower=STRONG, carriage_w=STRONG, carriage_r=STRONG, wall_stand=STRONG, pinion_p2=SOLID)
SETNAME = lambda k: "4 walls, 100% infill" if SET.get(k) is SOLID else "4 walls, 30% infill" if SET.get(k) is STRONG else "standard: 2 walls, 15% infill"

# plate name, [(part, x of the left edge, y of the front edge, turned 90 degrees about the vertical)]
PLATES = [("1 Wall carriage, bench ramp, two tie bars, pinion",
           [("bench_ramp", 3.0, 32.0, False), ("carriage_w", 104.5, 3.0, False), ("tie_bar", 30.0, 223.5, False), ("tie_bar", 30.0, 240.5, False), ("pinion_p2", 40.0, 4.0, False)]),
          ("2 Room tower, wall stand, room stand",
           [("tower", 3.0, 32.0, False), ("wall_stand", 124.5, 16.0, False), ("room_stand", 184.0, 16.0, False)]),
          ("3 Room carriage, room plate, wall plate, two gauges",
           [("carriage_r", 3.0, 32.0, False), ("room_plate", 91.5, 3.0, False), ("wall_plate", 144.0, 3.0, False), ("outline_gauge", 196.5, 3.0, False), ("setting_gauge", 91.5, 190.5, True)])]
PLATE_NAMES = [p[0] for p in PLATES]

_M = {}
def mesh(k, turn):
    if (k, turn) not in _M:
        t = trimesh.load(STL + "/" + k + ".stl")
        if turn: t.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (0, 0, 1)))
        t.apply_translation(-t.bounds[0]); _M[(k, turn)] = t
    return _M[(k, turn)]


_F = {}
def footprint(k, turn):
    """outline of the part seen from above (shapely), at the origin"""
    if (k, turn) not in _F:
        t = mesh(k, turn)
        try: p = trimesh.path.polygons.projected(t, (0, 0, 1)); p = p.buffer(0)
        except Exception: p = sbox(0, 0, t.extents[0], t.extents[1])
        b = p.bounds; _F[(k, turn)] = __import__("shapely.affinity", fromlist=["x"]).translate(p, -b[0], -b[1])
    return _F[(k, turn)]


def placed():
    """per plate: list of dict(part, name, mesh, x0, y0, w, h, box, outline)"""
    from shapely.affinity import translate
    out = []
    for name, items in PLATES:
        row = []
        for i, (k, x, y, turn) in enumerate(items):
            t = mesh(k, turn); w, h = float(t.extents[0]), float(t.extents[1]); n = [q[0] for q in items]
            nm = NAMES[k] + (" (%d of %d)" % (n[:i + 1].count(k), n.count(k)) if n.count(k) > 1 else "")
            row.append(dict(part=k, name=nm, mesh=t, x0=x, y0=y, w=w, h=h, z=float(t.extents[2]), turn=turn, box=sbox(x, y, x + w, y + h), outline=translate(footprint(k, turn), x, y)))
        out.append(row)
    return out


def checks(PL):
    rows = []
    def C(name, ok, value, note): rows.append(dict(name=name, result="pass" if ok else "FAIL", value=value, note=note)); print(("PASS  " if ok else "FAIL  ") + name + ": " + str(value) + "  (" + note + ")")
    have = {}
    for row in PL:
        for p in row: have[p["part"]] = have.get(p["part"], 0) + 1
    C("every bench part is in the file in the README quantity", have == QTY, ", ".join("%s x%d" % kv for kv in sorted(have.items())), "wanted: " + ", ".join("%s x%d" % kv for kv in sorted(QTY.items())) + ". electronics_bay left out on purpose")
    C("electronics bay is not in the file", "electronics_bay" not in have, "electronics_bay" not in have, "owner decision")
    edge = min(min(p["x0"], p["y0"], BED - p["x0"] - p["w"], BED - p["y0"] - p["h"]) for row in PL for p in row)
    C("every part is on the 256 x 256 bed", edge >= EDGE - 1e-6, round(edge, 2), "smallest distance from a part to the bed edge; target %.0f" % EDGE)
    tall = max(p["z"] for row in PL for p in row)
    C("every part is under the 250 build height", tall <= 250.0, round(tall, 1), "tallest part in print pose")
    kp = min(p["box"].distance(KEEP) for row in PL for p in row)
    C("clear of the front left corner the X1 keeps free (18 x 28)", kp >= GAP - 1e-6, round(kp, 2), "smallest distance from a part bounding box to that corner; target %.0f" % GAP)
    gb, go, who, ov = 1e9, 1e9, "", 0.0
    for pi, row in enumerate(PL):
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                d = row[i]["box"].distance(row[j]["box"]); ov = max(ov, row[i]["box"].intersection(row[j]["box"]).area)
                if d < gb: gb, who = d, "plate %d, %s to %s" % (pi + 1, SHORT[row[i]["part"]], SHORT[row[j]["part"]])
                go = min(go, row[i]["outline"].distance(row[j]["outline"]))
    C("no part overlaps another", ov == 0.0, round(ov, 2), "largest overlap of two bounding boxes on a plate, mm2")
    C("at least %.0f between parts" % GAP, gb >= GAP - 1e-6, round(gb, 2), "smallest distance between bounding boxes (%s); between the real outlines seen from above the smallest is %.2f" % (who, go))
    same = True; notes = []
    for row in PL:
        for p in row:
            s = trimesh.load(STL + "/" + p["part"] + ".stl"); e = s.extents
            ok = abs(p["z"] - e[2]) < 1e-3 and abs(p["mesh"].volume - s.volume) < 1e-3 * max(1.0, abs(s.volume)) and (sorted([p["w"], p["h"]]) == sorted([float(e[0]), float(e[1])]) or np.allclose(sorted([p["w"], p["h"]]), sorted(e[:2]), atol=1e-3))
            same &= ok
            if p["turn"]: notes.append(SHORT[p["part"]] + " turned 90 degrees flat on the bed")
    C("every part keeps the print orientation of the P3 build", same, same, "same face down, same height and volume as the P3 STL; " + ("; ".join(notes) if notes else "no part turned"))
    wt = all(p["mesh"].is_watertight for row in PL for p in row)
    C("every mesh is watertight", wt, wt, "checked on the loaded STL with merged vertices")
    return rows


# ---------------- Bambu file (writer from ../sensor_housings_signals/sig_build.py, with per-part settings) ----------------
NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
PLATE_STEP = 256 * 1.2


def write_3mf(path, plates, names):
    """plates: list of lists of (name, mesh, (x, y) of the centre on that plate, dict of per-part settings)."""
    files, top, build, cfg, rels, pl = {}, [], [], [], [], []
    cols = int(math.ceil(math.sqrt(len(plates)))); i = 0
    for pi, objs in enumerate(plates):
        ox, oy = (pi % cols) * PLATE_STEP, -(pi // cols) * PLATE_STEP; inst = []
        for name, m, (x, y), st in objs:
            i += 1; lo, hi = m.vertices.min(0), m.vertices.max(0); c = (lo + hi) / 2; hh = (hi[2] - lo[2]) / 2
            v = "".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>' % tuple(p) for p in m.vertices - c)
            t = "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in m.faces)
            op = "/3D/Objects/object_%d.model" % i
            files[op[1:]] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="BambuStudio:3mfVersion">1</metadata>'
                             '<resources><object id="%d" p:UUID="%s" type="model"><mesh><vertices>%s</vertices><triangles>%s</triangles></mesh></object></resources><build/></model>'
                             % (NS, i, uuid.uuid4(), v, t))
            rels.append('<Relationship Target="%s" Id="rel-%d" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>' % (op, i))
            aid = 1000 + i
            top.append('<object id="%d" p:UUID="%s" type="model"><components><component p:path="%s" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 %.4f"/></components></object>'
                       % (aid, uuid.uuid4(), op, i, uuid.uuid4(), hh))
            build.append('<item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.3f %.3f 0" printable="1"/>' % (aid, uuid.uuid4(), x + ox, y + oy))
            own = "".join('<metadata key="%s" value="%s"/>' % kv for kv in (st or {}).items())
            cfg.append('<object id="%d"><metadata key="name" value="%s"/><metadata key="extruder" value="1"/>%s<part id="%d" subtype="normal_part"><metadata key="name" value="%s"/>'
                       '<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 %.4f 0 0 0 1"/><metadata key="extruder" value="1"/></part></object>' % (aid, name, own, i, name, hh))
            inst.append('<model_instance><metadata key="object_id" value="%d"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="%d"/></model_instance>' % (aid, 100 + i))
        pl.append('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value="%s"/><metadata key="locked" value="false"/>%s</plate>' % (pi + 1, names[pi], "".join(inst)))
    files["3D/3dmodel.model"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="Application">BambuStudio-02.05.03.61</metadata>'
                                 '<metadata name="BambuStudio:3mfVersion">1</metadata><metadata name="Title">Glacier Station bench set</metadata><resources>%s</resources>'
                                 '<build p:UUID="%s">%s</build></model>' % (NS, "".join(top), uuid.uuid4(), "".join(build)))
    files["3D/_rels/3dmodel.model.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s</Relationships>' % "".join(rels))
    files["Metadata/model_settings.config"] = '<?xml version="1.0" encoding="UTF-8"?>\n<config>%s%s<assemble></assemble></config>' % ("".join(cfg), "".join(pl))
    with zipfile.ZipFile(OSB + "/_two_fil.3mf") as ref:
        files["Metadata/project_settings.config"] = ref.read("Metadata/project_settings.config").decode("utf-8")
    files["[Content_Types].xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                                    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                                    '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
                                    '<Default Extension="png" ContentType="image/png"/><Default Extension="gcode" ContentType="text/x.gcode"/></Types>')
    files["_rels/.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items(): z.writestr(k, v)


def print_file(PL, slice_it=True, layer="0.24", name=OUT, own=True):
    Pd = OSB + "/presets"; src, dst, prc = HERE + "/_src.3mf", HERE + "/" + name, HERE + "/_process.json"
    if os.path.exists(dst): os.remove(dst)
    pj = json.load(open(Pd + "/process_0.20mm_BOS1.json", encoding="utf-8"))
    pj.update(layer_height=layer, top_shell_layers="4", bottom_shell_layers="4", enable_support="0", **STD)
    json.dump(pj, open(prc, "w", encoding="utf-8"))
    write_3mf(src, [[(p["name"], p["mesh"], (p["x0"] + p["w"] / 2, p["y0"] + p["h"] / 2), SET.get(p["part"]) if own else None) for p in row] for row in PL], PLATE_NAMES)
    exe = "C:/Program Files/Bambu Studio/bambu-studio.exe"
    if not slice_it or not os.path.exists(exe):
        print("NOT SLICED: 3MF written unsliced"); os.replace(src, dst); os.remove(prc); return None
    r = subprocess.run([exe, "--slice", "0", "--load-settings", "%s;%s" % (Pd + "/machine_X1C_0.4.json", prc),
                        "--load-filaments", "%s;%s" % (Pd + "/filament_white_PLA.json", Pd + "/filament_blue_PLA.json"), "--export-3mf", name, src], cwd=HERE, capture_output=True, text=True)
    if not os.path.exists(dst):
        rj = HERE + "/result.json"; print("NOT SLICED", r.returncode, r.stdout[-800:], open(rj).read()[:800] if os.path.exists(rj) else ""); os.replace(src, dst); return None
    res = []
    with zipfile.ZipFile(dst) as z:
        s = z.read("Metadata/slice_info.config").decode()
        for q in re.findall(r"<plate>.*?</plate>", s, re.S):
            i = int(re.search(r'key="index" value="(\d+)"', q).group(1))
            res.append(dict(plate=i, name=PLATE_NAMES[i - 1], parts=re.findall(r'<object [^>]*name="([^"]+)"', q),
                            minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), grams=round(sum(float(g) for g in re.findall(r'used_g="([\d.]+)"', q)), 1),
                            supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}   # saved unsliced: Bambu Studio slices it when opened
    k = "Metadata/model_settings.config"
    keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
    for i, pn in enumerate(PLATE_NAMES, 1):
        keep[k] = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=pn: mo.group(1) + pn.encode() + mo.group(2), keep[k])
    for n in list(keep):
        if n.endswith(".rels"): keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in keep.items(): z.writestr(n, b)
    for n in ("_src.3mf", "result.json", "_process.json"):
        if os.path.exists(HERE + "/" + n): os.remove(HERE + "/" + n)
    return res


def picture(PL, sl):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon
    BLUE, INK = "#0b3d91", "#1b1f24"
    fig, axs = plt.subplots(1, len(PL), figsize=(7.2 * len(PL), 8.6), dpi=110)
    for pi, (ax, row) in enumerate(zip(np.atleast_1d(axs), PL)):
        ax.add_patch(Rectangle((0, 0), BED, BED, fc="#f4f5f7", ec=INK, lw=1.6))
        ax.add_patch(Rectangle((0, 0), 18, 28, fc="#f2c7c7", ec="#b03030", lw=0.8)); ax.text(9, 14, "keep\nfree", ha="center", va="center", fontsize=6.5, color="#b03030")
        for p in row:
            g = p["outline"]; gs = list(g.geoms) if hasattr(g, "geoms") else [g]
            ax.add_patch(Rectangle((p["x0"], p["y0"]), p["w"], p["h"], fc="none", ec="#8a93a3", lw=0.7, ls=(0, (4, 3))))
            for q in gs:
                ax.add_patch(Polygon(np.array(q.exterior.coords), closed=True, fc="#bcd0ee" if p["part"] in SET else "#dfe5ee", ec=BLUE, lw=1.0))
                for hole in q.interiors: ax.add_patch(Polygon(np.array(hole.coords), closed=True, fc="#f4f5f7", ec=BLUE, lw=0.6))
            tall = p["h"] > 1.6 * p["w"]; small = max(p["w"], p["h"]) < 90
            txt = SHORT[p["part"]] + ("\n" if not (tall or p["h"] < 20) else "  ") + "%.0f x %.0f x %.0f high" % (p["w"], p["h"], p["z"])
            if p["part"] == "pinion_p2": ax.annotate("Pinion\n100%", (p["x0"] + p["w"], p["y0"] + p["h"] / 2), (p["x0"] + p["w"] + 5, p["y0"] + p["h"] / 2), fontsize=7.5, va="center", color=INK, arrowprops=dict(arrowstyle="-", color=INK, lw=0.6))
            else: ax.text(p["x0"] + p["w"] / 2, p["y0"] + p["h"] / 2, txt, ha="center", va="center", rotation=90 if tall else 0, fontsize=7.5 if small else 9, color=INK, bbox=dict(fc="white", ec="none", alpha=0.78, pad=1.5))
        ax.set_xlim(-6, BED + 6); ax.set_ylim(-6, BED + 6); ax.set_aspect("equal"); ax.set_xticks([0, 64, 128, 192, 256]); ax.set_yticks([0, 64, 128, 192, 256]); ax.tick_params(labelsize=8)
        ax.set_xlabel("front of the printer, mm", fontsize=9)
        t = "Plate " + PLATE_NAMES[pi]
        if sl: t += "\n%.0f g, %d h %02d min (slicer estimate)" % (sl[pi]["grams"], sl[pi]["minutes"] // 60, sl[pi]["minutes"] % 60)
        ax.set_title(t, fontsize=11, color=BLUE, fontweight="bold")
    tot = "  Total %.0f g, %d h %02d min (slicer estimates)." % (sum(s["grams"] for s in sl), sum(s["minutes"] for s in sl) // 60, sum(s["minutes"] for s in sl) % 60) if sl else "  Not sliced."
    fig.suptitle("Glacier Station bench set: %d plates, Bambu X1 Carbon 256 x 256, PLA, top view. Electronics bay not included." % len(PL) + tot, fontsize=13, color=BLUE, fontweight="bold", y=0.985)
    fig.text(0.5, 0.012, "Darker blue = 4 walls and 30% infill (pinion 100%). Lighter = standard, 2 walls and 15%. Dashed = bounding box; at least 4 between boxes, 3 to the bed edge. Sizes are across x along x high in print pose, mm.", ha="center", fontsize=9.5, color=INK)
    fig.tight_layout(rect=(0, 0.03, 1, 0.95)); fig.savefig(HERE + "/bench_plates.png"); print(HERE + "/bench_plates.png")


if __name__ == "__main__":
    PL = placed(); rows = checks(PL)
    sl = print_file(PL, "noslice" not in sys.argv)
    if sl is not None:
        ok = len(sl) == len(PL) and all(not s["warnings"] and all(v == "false" for v in s["supports"]) for s in sl) and all(sorted(s["parts"]) == sorted(p["name"] for p in row) for s, row in zip(sl, PL))
        rows.append(dict(name="Bambu Studio command line slices every plate with no error, no warning and no supports", result="pass" if ok else "FAIL", value=len(sl),
                         note="; ".join("plate %d: %.0f g, %d min, warnings %s" % (s["plate"], s["grams"], s["minutes"], s["warnings"] or "none") for s in sl)))
        print(rows[-1]["result"], rows[-1]["name"], rows[-1]["note"])
        json.dump(sl, open(HERE + "/slice_result_bench.json", "w"), indent=1)
    else: rows.append(dict(name="sliced", result="not done", value=None, note="3MF written unsliced"))
    with zipfile.ZipFile(HERE + "/" + OUT) as z:
        ms = z.read("Metadata/model_settings.config").decode()
    kept = all(len(re.findall(r'<object id="\d+">(?:(?!</object>).)*?name" value="%s[^"]*"(?:(?!<part).)*?wall_loops" value="4"' % re.escape(NAMES[k]), ms, re.S)) >= 1 for k in SET) and ms.count('sparse_infill_density" value="100%"') == 1
    named = all(('plater_name" value="%s"' % n) in ms for n in PLATE_NAMES)
    rows.append(dict(name="saved file keeps the plate names and the per-part settings", result="pass" if kept and named else "FAIL", value=dict(plate_names=named, part_settings=kept),
                     note="tower, both carriages and wall stand 4 walls 30%; pinion 4 walls 100%; file default 2 walls 15%"))
    print(rows[-1]["result"], rows[-1]["name"], rows[-1]["value"])
    lay = [dict(plate=n, parts=[dict(part=p["part"], name=p["name"], x=[round(p["x0"], 1), round(p["x0"] + p["w"], 1)], y=[round(p["y0"], 1), round(p["y0"] + p["h"], 1)], high=round(p["z"], 1), turned_90=p["turn"], settings=SETNAME(p["part"]), printed=HOW[p["part"]]) for p in row]) for n, row in zip(PLATE_NAMES, PL)]
    json.dump(dict(note="Glacier Station bench set. Layout checks on the STL bounding boxes. Slicer figures are estimates. Nothing printed or tested.", checks=rows, layout=lay, slice=sl), open(HERE + "/bench_check.json", "w"), indent=1)
    print("%d checks, %d pass, %d FAIL" % (len(rows), sum(x["result"] == "pass" for x in rows), sum(x["result"] == "FAIL" for x in rows)))
    picture(PL, sl)
