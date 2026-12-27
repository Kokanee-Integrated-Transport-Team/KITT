"""Bambu Studio 3MF plates for the in-line train control panel, devices standing vertical (X1 Carbon, 0.4 nozzle, AMS: slot 1 white, slot 2 blue).
Run make_vertical_panel.py first. Reuses the 3MF writer and presets from the order station Bambu script."""
import os, subprocess, zipfile, re
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
OS_BAMBU = os.path.join(HERE, "..", "order_station", "bambu")
src = open(os.path.join(OS_BAMBU, "make_bambu_3mf.py"), encoding="utf-8").read().split("# Plate 1: two colours.")[0]
ns = {"__file__": os.path.join(OS_BAMBU, "make_bambu_3mf.py"), "__name__": "enclosure"}
exec(src, ns)
write_3mf = ns["write_3mf"]
STL = os.path.join(HERE, "stl_vertical")
OUT = os.path.join(HERE, "bambu_vertical")
os.makedirs(OUT, exist_ok=True)

def load(name):
    return trimesh.load(os.path.join(STL, name))

plates = {
    "1_box_left": [
        ("Box left", [("box left", load("box_left.stl"), 1)], (100, 118)),
        ("Gland plate left (power entry)", [("gland plate left", load("gland_plate_left.stl"), 1)], (100, 228)),
        ("Splice plate", [("splice plate", load("splice_plate.stl"), 1)], (215, 60)),
    ],
    "2_box_right": [
        ("Box right", [("box right", load("box_right.stl"), 1)], (128, 118)),
        ("Gland plate right", [("gland plate right", load("gland_plate_right.stl"), 1)], (128, 228)),
    ],
    "3_lid_right": [("Lid right", [("lid right", load("lid_right.stl"), 1), ("labels", load("lid_right_labels.stl"), 2)], (128, 100))],
    "4_lid_left": [("Lid left", [("lid left", load("lid_left.stl"), 1), ("labels", load("lid_left_labels.stl"), 2)], (110, 100))],
    "5_trays": [
        ("Mega tray", [("mega tray", load("tray_mega.stl"), 1)], (60, 90)),
        ("Pi tray", [("pi tray", load("tray_pi5.stl"), 1)], (140, 90)),
        ("EX-CSB1 tray", [("ex-csb1 tray", load("tray_ex_csb1.stl"), 1)], (215, 70)),
        ("Power tray", [("power tray", load("tray_power.stl"), 1)], (215, 170)),
    ],
}

BAMBU = r"C:\Program Files\Bambu Studio\bambu-studio.exe"
P = os.path.join(OS_BAMBU, "presets")
settings = os.path.join(P, "machine_X1C_0.4.json") + ";" + os.path.join(P, "process_0.20mm_BOS1.json")
fils = os.path.join(P, "filament_white_PLA.json") + ";" + os.path.join(P, "filament_blue_PLA.json")
NO_TOWER = os.path.join(HERE, "bambu", "presets", "process_0.20mm_no_prime_tower.json")
NO_TOWER_PLATES = set()          # fill in if a lid plate has no room for the prime tower
for name, objs in plates.items():
    proc = NO_TOWER if name in NO_TOWER_PLATES else os.path.join(P, "process_0.20mm_BOS1.json")
    settings = os.path.join(P, "machine_X1C_0.4.json") + ";" + proc
    srcf = os.path.join(OUT, "_src_" + name + ".3mf")
    outf = os.path.join(OUT, "PANEL_VERTICAL_" + name + ".3mf")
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
