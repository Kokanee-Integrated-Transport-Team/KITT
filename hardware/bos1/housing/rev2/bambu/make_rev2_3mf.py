"""BOS-1 revision 2: build and slice the Bambu Studio files (X1 Carbon, PLA).

Plate A: back box. Plate B: diffuser for a 72 mm LED ring, white with blue ring.
Uses the 3MF writer in ../../bambu/make_bambu_3mf.py. Run ../make_order_station.py (with no argument, then with 72) first.
"""
import os, re, subprocess, zipfile
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(STL), "bambu", "make_bambu_3mf.py")
code = open(SRC, encoding="utf-8").read().split("# Plate 1: two colours.")[0]
g = {"__file__": os.path.join(HERE, "make_rev2_3mf.py"), "__name__": "writer"}
exec(compile(code, SRC, "exec"), g)
load = lambda n: trimesh.load(os.path.join(STL, n))
BS = r"C:\Program Files\Bambu Studio\bambu-studio.exe"
JOBS = [
    ("BOS-1_rev2_back_box.3mf", [("Back box rev 2", [("back box", load("4_back_box.stl"), 1)], (128, 128))]),
    ("BOS-1_rev2_diffuser_72mm_ring_2colour.3mf",
     [("Diffuser 72 mm", [("diffuser", load("2_diffuser_72mm_ring.stl"), 1),
                          ("diffuser blue ring", load("2b_diffuser_ring_72mm_ring.stl"), 2)], (128, 128))]),
]
for out, objs in JOBS:
    src = os.path.join(HERE, "_src_" + out)
    g["write_3mf"](src, objs)
    r = subprocess.run([BS, "--slice", "0", "--load-settings", "presets/machine_X1C_0.4.json;presets/process_0.20mm_BOS1.json",
                        "--load-filaments", "presets/filament_white_PLA.json;presets/filament_blue_PLA.json",
                        "--export-3mf", out, src], cwd=HERE, capture_output=True)
    p = os.path.join(HERE, out)
    if not os.path.exists(p):
        print(out, "NOT SLICED, exit", r.returncode); continue
    with zipfile.ZipFile(p) as z:
        info = z.read("Metadata/slice_info.config").decode()
        gcode = [n for n in z.namelist() if n.endswith(".gcode")]
        for n in z.namelist():
            if re.fullmatch(r"Metadata/plate_1\.png", n):
                open(p.replace(".3mf", "_preview.png"), "wb").write(z.read(n))
    t = re.search(r'key="prediction" value="(\d+)"', info); s = re.search(r'key="support_used" value="(\w+)"', info)
    print(out, "exit", r.returncode, "| gcode", bool(gcode), "| minutes", round(int(t.group(1)) / 60) if t else "?",
          "| grams", re.findall(r'used_g="([\d.]+)"', info), "| supports", s.group(1) if s else "?", "| warnings", re.findall(r'<warning msg="([^"]+)"', info))
