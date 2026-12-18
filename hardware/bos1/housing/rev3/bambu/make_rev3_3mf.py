"""BOS-1 revision 3: build and slice the Bambu Studio files (X1 Carbon, PLA). Run ../make_light_parts.py first.
Uses the 3MF writer in ../../bambu/make_bambu_3mf.py and the project settings in ../../rev2/bambu/_two_fil.3mf."""
import json, os, re, shutil, subprocess, zipfile
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.dirname(HERE)
TOP = os.path.dirname(STL)
SRC = os.path.join(TOP, "bambu", "make_bambu_3mf.py")
shutil.copy2(os.path.join(TOP, "rev2", "bambu", "_two_fil.3mf"), os.path.join(HERE, "_two_fil.3mf"))
g = {"__file__": os.path.join(HERE, "make_rev3_3mf.py"), "__name__": "writer"}
exec(compile(open(SRC, encoding="utf-8").read().split("# Plate 1: two colours.")[0], SRC, "exec"), g)
d = json.load(open(os.path.join(HERE, "presets", "filament_white_PLA.json"), encoding="utf-8"))
d.update(filament_colour=["#000000"], name="Bambu PLA Basic Black (BOS-1)")
json.dump(d, open(os.path.join(HERE, "presets", "filament_black_PLA.json"), "w", encoding="utf-8"), indent=2)
load = lambda n: trimesh.load(os.path.join(STL, n))
BS = r"C:\Program Files\Bambu Studio\bambu-studio.exe"
JOBS = [
    ("1_BLACK_light_shield_and_carrier.3mf", "black",
     [("Light shield", [("light shield", load("1_light_shield.stl"), 1)], (75, 128)),
      ("Reader carrier", [("reader carrier", load("3_reader_carrier.stl"), 1)], (180, 128))]),
    ("2_WHITE_diffuser.3mf", "white", [("Diffuser", [("diffuser", load("2_diffuser.stl"), 1)], (128, 128))]),
]
for out, col, objs in JOBS:
    src, p = os.path.join(HERE, "_src_" + out), os.path.join(HERE, out)
    if os.path.exists(p):
        os.remove(p)
    g["write_3mf"](src, objs)
    r = subprocess.run([BS, "--slice", "0", "--load-settings", "presets/machine_X1C_0.4.json;presets/process_0.20mm_BOS1.json",
                        "--load-filaments", "presets/filament_%s_PLA.json;presets/filament_blue_PLA.json" % col,
                        "--export-3mf", out, src], cwd=HERE, capture_output=True)
    if not os.path.exists(p):
        print(out, "NOT SLICED, exit", r.returncode, r.stdout[-400:]); continue
    with zipfile.ZipFile(p) as z:
        info = z.read("Metadata/slice_info.config").decode()
        open(p.replace(".3mf", "_preview.png"), "wb").write(z.read("Metadata/plate_1.png"))
        gc = any(n.endswith(".gcode") for n in z.namelist())
    t = re.search(r'key="prediction" value="(\d+)"', info); s = re.search(r'key="support_used" value="(\w+)"', info)
    print(out, "exit", r.returncode, "| gcode", gc, "| minutes", round(int(t.group(1)) / 60), "| grams", re.findall(r'used_g="([\d.]+)"', info),
          "| colours", re.findall(r'color="(#\w+)"', info), "| supports", s.group(1) if s else "?", "| warnings", re.findall(r'<warning msg="([^"]+)"', info))
