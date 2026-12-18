"""Bambu Studio 3MF plates for the train control enclosure (X1 Carbon, 0.4 nozzle, AMS: slot 1 white, slot 2 blue).
Run make_enclosure.py first. Reuses the 3MF writer and presets from the order station Bambu script."""
import os, subprocess, zipfile, re
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
OS_BAMBU = os.path.join(HERE, "..", "order_station", "bambu")
src = open(os.path.join(OS_BAMBU, "make_bambu_3mf.py"), encoding="utf-8").read().split("# Plate 1: two colours.")[0]
ns = {"__file__": os.path.join(OS_BAMBU, "make_bambu_3mf.py"), "__name__": "enclosure"}
exec(src, ns)
write_3mf = ns["write_3mf"]
STL = os.path.join(HERE, "stl")
OUT = os.path.join(HERE, "bambu")
os.makedirs(OUT, exist_ok=True)

def load(name):
    return trimesh.load(os.path.join(STL, name))

plates = {
    "1_back_box": [("Back box", [("back box", load("enclosure_back_box.stl"), 1)], (128, 128))],
    "2_lid": [("Lid", [("lid", load("enclosure_lid.stl"), 1), ("labels", load("enclosure_lid_labels.stl"), 2)], (128, 128))],
    "3_trays_and_gland_plate": [
        ("Gland plate", [("gland plate", load("enclosure_gland_plate.stl"), 1)], (128, 27)),
        ("Mega tray", [("mega tray", load("tray_mega.stl"), 1)], (70, 92)),
        ("EX-CSB1 tray", [("ex-csb1 tray", load("tray_ex_csb1.stl"), 1)], (186, 92)),
        ("Pi tray", [("pi tray", load("tray_pi5.stl"), 1)], (82, 180)),
        ("Clamp tab 1", [("clamp tab", load("clamp_tab.stl"), 1)], (175, 165)),
        ("Clamp tab 2", [("clamp tab", load("clamp_tab.stl"), 1)], (200, 165)),
    ],
}

BAMBU = r"C:\Program Files\Bambu Studio\bambu-studio.exe"
P = os.path.join(OS_BAMBU, "presets")
settings = os.path.join(P, "machine_X1C_0.4.json") + ";" + os.path.join(P, "process_0.20mm_BOS1.json")
fils = os.path.join(P, "filament_white_PLA.json") + ";" + os.path.join(P, "filament_blue_PLA.json")
NO_TOWER = os.path.join(OUT, "presets", "process_0.20mm_no_prime_tower.json")
for name, objs in plates.items():
    # the lid fills the bed, so its colour changes purge into the X1C waste chute instead of a prime tower
    proc = NO_TOWER if name == "2_lid" else os.path.join(P, "process_0.20mm_BOS1.json")
    settings = os.path.join(P, "machine_X1C_0.4.json") + ";" + proc
    srcf = os.path.join(OUT, "_src_" + name + ".3mf")
    outf = os.path.join(OUT, "ENCLOSURE_" + name + ".3mf")
    write_3mf(srcf, objs)
    r = subprocess.run([BAMBU, "--slice", "0", "--load-settings", settings, "--load-filaments", fils,
                        "--export-3mf", outf, srcf], capture_output=True, text=True, cwd=OUT)
    z = zipfile.ZipFile(outf)
    si = z.read("Metadata/slice_info.config").decode()
    t = int(re.findall(r'key="prediction" value="(\d+)"', si)[0])
    fl = re.findall(r'filament id="(\d)"[^>]*used_g="([\d.]+)"', si)
    print("%-26s exit %d  %d h %02d min  %s" % (name, r.returncode, t // 3600, t % 3600 // 60,
                                                ", ".join("slot %s %s g" % f for f in fl)))
    open(os.path.join(OUT, name + "_preview.png"), "wb").write(z.read("Metadata/plate_1.png"))
    os.remove(srcf)
if os.path.exists(os.path.join(OUT, "result.json")):
    os.remove(os.path.join(OUT, "result.json"))
