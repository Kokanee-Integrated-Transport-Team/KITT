"""BOS-1: light insert that keeps the printed front plate, back box and reader carrier. Only the insert and diffuser are printed.
Same shield as make_light_parts.py without the tongue, so it closes against the flat front of the existing carrier.
Black electrical tape over the front of the carrier stops light going back through it. Run: python make_insert.py"""
import os, re, subprocess, sys, zipfile, json
import numpy as np
import trimesh
import make_light_parts as m

insert = m.shield ^ m.cyl(60, -1, 1 + m.CAR_Z - 0.1)
I = m.save(insert, "1_light_insert.stl")
old = trimesh.load(os.path.join(m.REV2, "3_reader_carrier.stl"))
tape = trimesh.creation.cylinder(radius=39.5, height=0.15, sections=128)
tape.vertices += [0, m.RING_Y, m.CAR_Z + 0.075]
p = {k: v for k, v in m.parts.items() if k not in ("shield", "carrier", "screw heads")}
p["insert"] = m.moved(I, y=m.RING_Y)
p["existing carrier"] = m.moved(old, m.CAR_Z, m.RING_Y)
names, bad = list(p), 0
for i, a in enumerate(names):
    for b in names[i + 1:]:
        v = m.vol(p[a], p[b])
        if v > 0.5 and not {a, b} == {"LED ring", "existing carrier"}:
            bad += 1; print("  CLASH", a, "/", b, round(v, 2))
print("INSERT clashes:", bad)


def rays(opaque):
    hit = trimesh.util.concatenate(opaque).ray.intersects_any(m.o, m.d)
    f = ~hit
    t = -m.o[f][:, 2] / m.d[f][:, 2]
    q = m.o[f] + m.d[f] * t[:, None]
    front = (t > 0) & (np.hypot(q[:, 0], q[:, 1] - m.RING_Y) < m.VIEW_R + 0.05)
    return int(front.sum()), int((~front).sum())


print("with tape: window %d, elsewhere %d" % rays([p["insert"], p["LED ring"], tape]))
print("no tape (white carrier counted as clear): window %d, elsewhere %d" % rays([p["insert"], p["LED ring"]]))

# ---------- print files ----------
HERE = m.HERE
BAM = os.path.join(HERE, "bambu")
SRC = os.path.join(os.path.dirname(HERE), "bambu", "make_bambu_3mf.py")
g = {"__file__": os.path.join(BAM, "x.py"), "__name__": "writer"}
exec(compile(open(SRC, encoding="utf-8").read().split("# Plate 1: two colours.")[0], SRC, "exec"), g)
proc = json.load(open(os.path.join(BAM, "presets", "process_0.20mm_BOS1.json"), encoding="utf-8"))
proc.update(sparse_infill_density="100%", sparse_infill_pattern="zig-zag")
json.dump(proc, open(os.path.join(BAM, "presets", "process_solid.json"), "w", encoding="utf-8"), indent=2)
for out, fil, pr, part, stl in (("1_BLUE_OR_BLACK_light_insert.3mf", "blue", "solid", "Light insert", "1_light_insert.stl"),
                                ("2_WHITE_diffuser.3mf", "white", "0.20mm_BOS1", "Diffuser", "2_diffuser.stl")):
    src, dst = os.path.join(BAM, "_src_" + out), os.path.join(BAM, out)
    if os.path.exists(dst):
        os.remove(dst)
    g["write_3mf"](src, [(part, [(part, trimesh.load(os.path.join(HERE, stl)), 1)], (128, 128))])
    subprocess.run([r"C:\Program Files\Bambu Studio\bambu-studio.exe", "--slice", "0",
                    "--load-settings", "presets/machine_X1C_0.4.json;presets/process_%s.json" % pr,
                    "--load-filaments", "presets/filament_%s_PLA.json;presets/filament_white_PLA.json" % fil, "--export-3mf", out, src],
                   cwd=BAM, capture_output=True)
    with zipfile.ZipFile(dst) as z:
        s = z.read("Metadata/slice_info.config").decode()
        print(out, "| gcode", any(n.endswith(".gcode") for n in z.namelist()), "| minutes", round(int(re.search(r'key="prediction" value="(\d+)"', s).group(1)) / 60),
              "| grams", re.findall(r'used_g="([\d.]+)"', s), re.findall(r'color="(#\w+)"', s), "| supports", re.findall(r'key="support_used" value="(\w+)"', s), re.findall(r'<warning msg="([^"]+)"', s))
