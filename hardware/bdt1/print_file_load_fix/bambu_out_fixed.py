"""Bambu Studio 3MF writer and command line slice for this folder.
FIXED COPY (print_file_load_fix): plate, object and part names pass through safe_name(). Bambu Studio refuses the characters
less-than, greater-than, colon, slash, backslash, bar, question mark, star and double quote in a plate name. It shows one
"Invalid name" error box per plate while the file loads and the project is not opened until each box is answered.
The command line slicer does not check names, so the old files sliced but did not open.
fix_existing_3mf() makes a corrected copy of a file written by the old writer.
The writer is the project's own, copied and merged from two places (those files are not changed):
  delivery_concepts/sensor_housings_signals/sig_build.py   write_3mf: several plates in one project
  order_station/bambu/make_bambu_3mf.py                    write_3mf: several parts with their own filament slot in one object
Added here: a filament slot per part, plate names, a flattened Bambu filament profile in any colour.
The project settings come from order_station/bambu/_two_fil.3mf and the X1C presets in order_station/bambu/presets (read only).
"""
import os, json, math, re, subprocess, uuid, zipfile
import numpy as np

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
PLATE_STEP = 256 * 1.2
EXE = "C:/Program Files/Bambu Studio/bambu-studio.exe"
PROFILES = "C:/Program Files/Bambu Studio/resources/profiles/BBL/filament"


def osb(root): return root + "/order_station/bambu"


_BAD = {":": ",", "/": "-", chr(92): "-", "|": "-", "<": "", ">": "", "?": "", "*": "", '"': ""}


def safe_name(name):
    """A name Bambu Studio accepts (a colon becomes a comma, slashes and bars a hyphen, the rest are removed). Also handles the xml forms."""
    n = str(name)
    for ent, ch in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#58;", ":"), ("&#x3a;", ":"), ("&#x3A;", ":")): n = n.replace(ent, ch)
    n = "".join(_BAD.get(ch, ch) for ch in n)
    return re.sub(r"\s+", " ", n).replace(" ,", ",").strip()


_SYS = {}


def _system_filaments():
    """{preset name: flattened system filament profile} for the profiles a user can pick (instantiation true). Read once."""
    if _SYS: return _SYS
    raw = {}
    for root, _, fs in os.walk(PROFILES):
        for f in fs:
            if f.endswith(".json"):
                try: j = json.load(open(os.path.join(root, f), encoding="utf-8"))
                except Exception: continue
                if isinstance(j, dict) and j.get("name"): raw[j["name"]] = j
    def flat(n, depth=0):
        j = raw.get(n)
        if j is None or depth > 12: return {}
        p = flat(j["inherits"], depth + 1) if j.get("inherits") else {}
        p = dict(p); p.update(j); return p
    for n, j in raw.items():
        if j.get("instantiation") == "true": _SYS[n] = flat(n)
    return _SYS


def system_parent(filament_id, printer):
    """Name of the Bambu system filament preset with this filament id that lists this printer, or None."""
    for n, j in sorted(_system_filaments().items()):
        if j.get("filament_id") == filament_id and printer in (j.get("compatible_printers") or []): return n
    return None


def set_parents(ps_bytes):
    """Project settings: give each filament preset that is not a Bambu system preset its system parent in inherits_group.
    Without a parent Bambu Studio treats the preset as customized and stops the load with a 'Customized Preset' box
    (confirm that the G-codes are safe). The settings values and the preset names are not changed. Returns (bytes, list of notes)."""
    ps = json.loads(ps_bytes); notes = []
    ids = ps.get("filament_settings_id") or []; fids = ps.get("filament_ids") or []; printer = ps.get("printer_settings_id", "")
    grp = list(ps.get("inherits_group") or [])
    while len(grp) < len(ids) + 2: grp.insert(max(len(grp) - 1, 1), "")   # order: process, filament 1..n, printer
    for i, name in enumerate(ids):
        if name in _system_filaments() or grp[1 + i]: continue
        par = system_parent(fids[i] if i < len(fids) else None, printer)
        if par: grp[1 + i] = par; notes.append("%s inherits %s" % (name, par))
        else: notes.append("%s: NO system parent found (filament id %s)" % (name, fids[i] if i < len(fids) else None))
    if grp == ps.get("inherits_group"): return ps_bytes, notes
    ps["inherits_group"] = grp
    return json.dumps(ps, indent=4).encode("utf-8"), notes


def fix_existing_3mf(src, dst):
    """Copy a project 3MF to dst with every plate, object and part name in Metadata/model_settings.config made safe and
    the filament presets given their system parent (set_parents). Nothing else changes.
    Returns the list of (old, new) names that changed, then the parent notes."""
    if os.path.exists(dst): raise FileExistsError(dst)
    changed = []
    def sub(mo):
        old = mo.group(2).decode("utf-8"); new = safe_name(old)
        if new != old: changed.append((old, new))
        return mo.group(1) + new.encode("utf-8") + mo.group(3)
    with zipfile.ZipFile(src) as z, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as o:
        for n in z.namelist():
            b = z.read(n)
            if n == "Metadata/model_settings.config": b = re.sub(rb'(<metadata key="(?:plater_name|name)" value=")([^"]*)(")', sub, b)
            if n == "Metadata/project_settings.config":
                b, notes = set_parents(b); changed += [("preset", t) for t in notes]
            o.writestr(n, b)
    return changed


def write_3mf(path, plates, ref, title="Beer elevator"):
    """plates: list of plates; a plate is a list of (object name, [(part name, trimesh, filament slot), ...], (x, y) on that plate).
    The parts of one object keep their positions to each other; the object is centred on (x, y) and stands on the bed."""
    files, top, build, cfg, rels, pl = {}, [], [], [], [], []
    cols = int(math.ceil(math.sqrt(len(plates)))); i = 0; pid = 0
    for pi, objs in enumerate(plates):
        ox, oy = (pi % cols) * PLATE_STEP, -(pi // cols) * PLATE_STEP; inst = []
        for name, parts, (x, y) in objs:
            i += 1; name = safe_name(name)
            allv = np.vstack([p[1].vertices for p in parts]); lo, hi = allv.min(0), allv.max(0); c = (lo + hi) / 2; hh = (hi[2] - lo[2]) / 2
            op = "/3D/Objects/object_%d.model" % i; meshes, comps, pcfg = [], [], []
            for pname, m, ext in parts:
                pid += 1; pname = safe_name(pname)
                v = "".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>' % tuple(q) for q in np.asarray(m.vertices) - c)
                t = "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in m.faces)
                meshes.append('<object id="%d" p:UUID="%s" type="model"><mesh><vertices>%s</vertices><triangles>%s</triangles></mesh></object>' % (pid, uuid.uuid4(), v, t))
                comps.append('<component p:path="%s" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 %.4f"/>' % (op, pid, uuid.uuid4(), hh))
                pcfg.append('<part id="%d" subtype="normal_part"><metadata key="name" value="%s"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 %.4f 0 0 0 1"/>'
                            '<metadata key="extruder" value="%d"/></part>' % (pid, pname, hh, ext))
            files[op[1:]] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="BambuStudio:3mfVersion">1</metadata>'
                             '<resources>%s</resources><build/></model>' % (NS, "".join(meshes)))
            rels.append('<Relationship Target="%s" Id="rel-%d" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>' % (op, i))
            aid = 100000 + i
            top.append('<object id="%d" p:UUID="%s" type="model"><components>%s</components></object>' % (aid, uuid.uuid4(), "".join(comps)))
            build.append('<item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.3f %.3f 0" printable="1"/>' % (aid, uuid.uuid4(), x + ox, y + oy))
            cfg.append('<object id="%d"><metadata key="name" value="%s"/><metadata key="extruder" value="%d"/>%s</object>' % (aid, name, parts[0][2], "".join(pcfg)))
            inst.append('<model_instance><metadata key="object_id" value="%d"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="%d"/></model_instance>' % (aid, 100 + i))
        pl.append('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value=""/><metadata key="locked" value="false"/>%s</plate>' % (pi + 1, "".join(inst)))
    files["3D/3dmodel.model"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s><metadata name="Application">BambuStudio-02.05.03.61</metadata>'
                                 '<metadata name="BambuStudio:3mfVersion">1</metadata><metadata name="Title">%s</metadata><resources>%s</resources>'
                                 '<build p:UUID="%s">%s</build></model>' % (NS, title, "".join(top), uuid.uuid4(), "".join(build)))
    files["3D/_rels/3dmodel.model.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s</Relationships>' % "".join(rels))
    files["Metadata/model_settings.config"] = '<?xml version="1.0" encoding="UTF-8"?>\n<config>%s%s<assemble></assemble></config>' % ("".join(cfg), "".join(pl))
    with zipfile.ZipFile(ref) as rf:
        files["Metadata/project_settings.config"] = rf.read("Metadata/project_settings.config").decode("utf-8")
    files["[Content_Types].xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                                    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                                    '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
                                    '<Default Extension="png" ContentType="image/png"/><Default Extension="gcode" ContentType="text/x.gcode"/></Types>')
    files["_rels/.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items(): z.writestr(k, v)


def filament_preset(profile, label, colour, out):
    """Flatten a Bambu Studio filament profile (follow 'inherits'), set the colour, save to out. Returns out or None."""
    def load(name):
        for root, _, fs in os.walk(PROFILES):
            if name + ".json" in fs:
                j = json.load(open(os.path.join(root, name + ".json"), encoding="utf-8"))
                p = load(j["inherits"]) if j.get("inherits") else {}
                p.update(j); return p
        raise FileNotFoundError(name)
    try: j = load(profile)
    except Exception as e: print("profile not read:", profile, e); return None
    j.pop("inherits", None); j.update(name=label, filament_settings_id=[label], default_filament_colour=[colour], filament_colour=[colour], **{"from": "User"})
    json.dump(j, open(out, "w", encoding="utf-8")); return out


def shelf_layout(keys, size_of, gap=6.0, x0=22.0, y0=8.0, xmax=250.0, ymax=248.0):
    """Shelf packing clear of the front left corner the X1 keeps free. size_of(key) -> (w, h). Returns [(key, (x, y) centre)]."""
    out, x, y, hrow = [], x0, y0, 0.0
    for k in keys:
        w, h = size_of(k)
        if x + w > xmax: x, y, hrow = x0, y + hrow + gap, 0.0
        if y + h > ymax: raise RuntimeError("plate is full at %s" % k)
        out.append((k, (x + w / 2, y + h / 2))); x += w + gap; hrow = max(hrow, h)
    return out


def slice_and_save(here, root, out, plates, names, filaments, process, title, keep_gcode=False):
    """Writes out (a Bambu Studio project, plates named). Slices with the command line if Bambu Studio is installed.
    filaments: list of preset json paths, slot 1 first. process: dict of overrides on the project's 0.20 mm process.
    Returns a list of plate results (minutes, grams per slot), or None if it did not slice. The saved file is unsliced: it slices when opened."""
    Pd = osb(root) + "/presets"; src, dst, prc = here + "/_src.3mf", here + "/" + out, here + "/_process.json"
    if os.path.exists(dst): os.remove(dst)
    pj = json.load(open(Pd + "/process_0.20mm_BOS1.json", encoding="utf-8")); pj.update(process)
    json.dump(pj, open(prc, "w", encoding="utf-8"))
    write_3mf(src, plates, osb(root) + "/_two_fil.3mf", title)
    def finish(res):
        for n in ("_src.3mf", "result.json", "_process.json"):
            if os.path.exists(here + "/" + n): os.remove(here + "/" + n)
        return res
    def name_plates(b):
        for i, pn in enumerate(names, 1):
            b = re.sub((r'(<metadata key="plater_id" value="%d"/>\s*<metadata key="plater_name" value=")[^"]*(")' % i).encode(), lambda mo, pn=safe_name(pn): mo.group(1) + pn.encode() + mo.group(2), b)
        return b
    def save_unsliced_src():
        with zipfile.ZipFile(src) as z: keep = {n: z.read(n) for n in z.namelist()}
        keep["Metadata/model_settings.config"] = name_plates(keep["Metadata/model_settings.config"])
        keep["Metadata/project_settings.config"] = set_parents(keep["Metadata/project_settings.config"])[0]
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
            for n, b in keep.items(): z.writestr(n, b)
    if not os.path.exists(EXE):
        print("Bambu Studio not found: 3MF written unsliced"); save_unsliced_src(); return finish(None)
    r = subprocess.run([EXE, "--slice", "0", "--load-settings", "%s;%s" % (Pd + "/machine_X1C_0.4.json", prc), "--load-filaments", ";".join(filaments), "--export-3mf", out, src],
                       cwd=here, capture_output=True, text=True)
    if not os.path.exists(dst):
        rj = here + "/result.json"; print("NOT SLICED", r.stdout[-800:], open(rj).read()[:600] if os.path.exists(rj) else ""); save_unsliced_src(); return finish(None)
    res = []
    with zipfile.ZipFile(dst) as z:
        s = z.read("Metadata/slice_info.config").decode()
        for q in re.findall(r"<plate>.*?</plate>", s, re.S):
            i = int(re.search(r'key="index" value="(\d+)"', q).group(1))
            fl = [(int(re.search(r'id="(\d+)"', f).group(1)), re.search(r'type="([^"]*)"', f).group(1), float(re.search(r'used_g="([\d.]+)"', f).group(1))) for f in re.findall(r"<filament [^>]*>", q)]
            used = sorted(set(int(v) + 1 for lst in re.findall(r'<layer_filament_list filament_list="([0-9 ]+)"', q) for v in lst.split()))
            if len(fl) == 1 and len(used) == 1 and used[0] != fl[0][0]:
                # the command line summary lists a one-filament plate under slot 1 with slot 1's type and density: put it under the slot it really used
                um = float(re.search(r'used_m="([0-9.]+)"', q).group(1)); fj = json.load(open(filaments[used[0] - 1], encoding="utf-8"))
                dens = float(fj["filament_density"][0]); dia = float(fj.get("filament_diameter", ["1.75"])[0])
                fl = [(used[0], fj["filament_type"][0], um * 1000 * math.pi * dia ** 2 / 4 * dens / 1000)]
            res.append(dict(plate=i, name=names[i - 1], objects=re.findall(r'<object [^>]*name="([^"]+)"', q),
                            minutes=round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), grams=round(sum(g for _, _, g in fl), 1),
                            grams_by_slot={str(a): round(g, 1) for a, t, g in fl}, filament_type={str(a): t for a, t, g in fl},
                            supports=re.findall(r'key="support_used" value="(\w+)"', q), warnings=re.findall(r'<warning msg="([^"]+)"', q)))
            print("plate", res[-1])
        keep = {n: z.read(n) for n in z.namelist() if keep_gcode or not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}   # saved unsliced: Bambu Studio slices it when opened
    k = "Metadata/model_settings.config"
    keep[k] = name_plates(re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k]))
    keep["Metadata/project_settings.config"] = set_parents(keep["Metadata/project_settings.config"])[0]
    for n in list(keep):
        if n.endswith(".rels"): keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in keep.items(): z.writestr(n, b)
    return finish(sorted(res, key=lambda d: d["plate"]))
