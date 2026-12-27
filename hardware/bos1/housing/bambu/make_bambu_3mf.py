"""Build Bambu Studio 3MF files for the BOS-1 order station (X1 Carbon, 0.4 nozzle, AMS).

Plate 1 (two colours): front plate with blue logo inlay, blue nameplate with white text, diffuser.
Plate 2 (one colour): back box and reader carrier.
Plate 3 (two colours): diffuser with blue ring only (for an already printed front plate).
Plate 4 (one colour): back box only.

Filament slot 1 = white PLA, slot 2 = blue PLA. Run make_order_station.py first.
"""
import json, os, sys, zipfile, uuid
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.dirname(HERE)
PROFILES = r"C:\Program Files\Bambu Studio\resources\profiles\BBL"
OUT_PRESETS = os.path.join(HERE, "presets")
os.makedirs(OUT_PRESETS, exist_ok=True)

WHITE, BLUE = "#FFFFFF", "#0000DD"


# ---------- presets: resolve "inherits" so the command line slicer can use them ----------
def resolve(kind, name):
    with open(os.path.join(PROFILES, kind, name + ".json"), encoding="utf-8") as f:
        d = json.load(f)
    parent = d.get("inherits")
    if parent:
        base = resolve(kind, parent)
        base.update(d)
        d = base
    return d

def write_preset(d, fname):
    d = dict(d)
    d.pop("inherits", None)
    path = os.path.join(OUT_PRESETS, fname)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2)
    return path

machine = resolve("machine", "Bambu Lab X1 Carbon 0.4 nozzle")
process = resolve("process", "0.20mm Standard @BBL X1C")
process.update({"wall_loops": "3", "sparse_infill_density": "20%", "enable_support": "0"})
fil = resolve("filament", "Bambu PLA Basic @BBL X1C")
fw = dict(fil, filament_colour=[WHITE], name="Bambu PLA Basic White (BOS-1)")
fb = dict(fil, filament_colour=[BLUE], name="Bambu PLA Basic Blue (BOS-1)")
for d in (machine, process, fw, fb):
    d["from"] = "system"
machine_p = write_preset(machine, "machine_X1C_0.4.json")
process_p = write_preset(process, "process_0.20mm_BOS1.json")
white_p = write_preset(fw, "filament_white_PLA.json")
blue_p = write_preset(fb, "filament_blue_PLA.json")


# ---------- 3MF writer ----------
def load(name):
    return trimesh.load(os.path.join(STL, name))

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')

def mesh_xml(oid, m):
    v = "".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>' % tuple(p) for p in m.vertices)
    t = "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in m.faces)
    return ('<object id="%d" p:UUID="%s" type="model"><mesh><vertices>%s</vertices><triangles>%s</triangles>'
            '</mesh></object>') % (oid, uuid.uuid4(), v, t)

REF = os.path.join(HERE, "_two_fil.3mf")   # project settings made by Bambu Studio from the two presets

def write_3mf(path, objects):
    """objects: list of (name, [(part_name, mesh, extruder), ...], (x, y)) in bed mm.
    Same layout Bambu Studio writes: one 3D/Objects/object_N.model per object holding its parts."""
    files, top, build, cfg, plate, rels = {}, [], [], [], [], []
    pid = 1
    for i, (name, parts, (x, y)) in enumerate(objects, start=1):
        allv = np.vstack([p[1].vertices for p in parts])
        lo, hi = allv.min(0), allv.max(0)
        c = (lo + hi) / 2
        half_h = (hi[2] - lo[2]) / 2
        meshes, comps, pcfg = [], [], []
        opath = "/3D/Objects/object_%d.model" % i
        for pname, m, ext in parts:
            mm = m.copy(); mm.vertices = mm.vertices - c
            meshes.append(mesh_xml(pid, mm))
            comps.append('<component p:path="%s" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 %.4f"/>'
                         % (opath, pid, uuid.uuid4(), half_h))
            pcfg.append('<part id="%d" subtype="normal_part"><metadata key="name" value="%s"/>'
                        '<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 %.4f 0 0 0 1"/>'
                        '<metadata key="extruder" value="%d"/></part>' % (pid, pname, half_h, ext))
            pid += 1
        files["3D/Objects/object_%d.model" % i] = (
            '<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>'
            '<metadata name="BambuStudio:3mfVersion">1</metadata><resources>%s</resources><build/></model>'
            % (NS, "".join(meshes)))
        rels.append('<Relationship Target="%s" Id="rel-%d" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>'
                    % (opath, i))
        aid = 1000 + i
        top.append('<object id="%d" p:UUID="%s" type="model"><components>%s</components></object>'
                   % (aid, uuid.uuid4(), "".join(comps)))
        build.append('<item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.3f %.3f 0" printable="1"/>'
                     % (aid, uuid.uuid4(), x, y))
        cfg.append('<object id="%d"><metadata key="name" value="%s"/><metadata key="extruder" value="%d"/>%s</object>'
                   % (aid, name, parts[0][2], "".join(pcfg)))
        plate.append('<model_instance><metadata key="object_id" value="%d"/><metadata key="instance_id" value="0"/>'
                     '<metadata key="identify_id" value="%d"/></model_instance>' % (aid, 100 + i))
    files["3D/3dmodel.model"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>'
        '<metadata name="Application">BambuStudio-02.05.03.61</metadata>'
        '<metadata name="BambuStudio:3mfVersion">1</metadata>'
        '<metadata name="Title">BOS-1 Beer Order Station</metadata>'
        '<resources>%s</resources><build p:UUID="%s">%s</build></model>' % (NS, "".join(top), uuid.uuid4(), "".join(build)))
    files["3D/_rels/3dmodel.model.rels"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '%s</Relationships>' % "".join(rels))
    files["Metadata/model_settings.config"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<config>%s<plate><metadata key="plater_id" value="1"/>'
        '<metadata key="plater_name" value=""/><metadata key="locked" value="false"/>%s</plate>'
        '<assemble></assemble></config>') % ("".join(cfg), "".join(plate))
    with zipfile.ZipFile(REF) as ref:
        files["Metadata/project_settings.config"] = ref.read("Metadata/project_settings.config").decode("utf-8")
    files["[Content_Types].xml"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Default Extension="gcode" ContentType="text/x.gcode"/></Types>')
    files["_rels/.rels"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Target="/3D/3dmodel.model" Id="rel-1" '
        'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items():
            z.writestr(k, v)
    print("wrote", path)

# Plate 1: two colours. Slot 1 white, slot 2 blue.
plate1 = [
    ("Front plate", [("front plate", load("1_front_plate.stl"), 1),
                     ("Flow logo inlay", load("1b_front_plate_logo.stl"), 2)], (75, 120)),
    ("Nameplate", [("nameplate", load("5_nameplate.stl"), 2),
                   ("nameplate text", load("5b_nameplate_text.stl"), 1)], (185, 40)),
    ("Diffuser", [("diffuser", load("2_diffuser.stl"), 1),
                  ("diffuser blue ring", load("2b_diffuser_ring.stl"), 2)], (185, 115)),
]
# Plate 3 (two colours): diffuser with the blue ring on its own, to fit an already printed front plate.
plate3 = [
    ("Diffuser", [("diffuser", load("2_diffuser.stl"), 1),
                  ("diffuser blue ring", load("2b_diffuser_ring.stl"), 2)], (128, 128)),
]
plate2 = [
    ("Back box", [("back box", load("4_back_box.stl"), 1)], (80, 128)),
    ("Reader carrier", [("reader carrier", load("3_reader_carrier.stl"), 1)], (185, 128)),
]
src1 = os.path.join(HERE, "_src_plate1.3mf")
src2 = os.path.join(HERE, "_src_plate2.3mf")
write_3mf(src1, plate1)
write_3mf(src2, plate2)
write_3mf(os.path.join(HERE, "_src_plate3.3mf"), plate3)
# Plate 4 (one colour): back box on its own (reprint after a board post change)
write_3mf(os.path.join(HERE, "_src_plate4.3mf"), [("Back box", [("back box", load("4_back_box.stl"), 1)], (128, 128))])
print(json.dumps({"machine": machine_p, "process": process_p, "white": white_p, "blue": blue_p}))
