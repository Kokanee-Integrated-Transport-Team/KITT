"""Bambu Studio 3MF plates for the control panel (X1 Carbon, 0.4 nozzle, AMS: slot 1 white, slot 2 blue).
Run make_panel.py first. Reuses the 3MF writer and presets from the order station Bambu script."""
import os, subprocess, zipfile, re
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
OS_BAMBU = os.path.join(HERE, "..", "order_station", "bambu")
src = open(os.path.join(OS_BAMBU, "make_bambu_3mf.py"), encoding="utf-8").read().split("# Plate 1: two colours.")[0]
ns = {"__file__": os.path.join(OS_BAMBU, "make_bambu_3mf.py"), "__name__": "panel"}
exec(src, ns)
write_3mf = ns["write_3mf"]
STL = os.path.join(HERE, "stl")
OUT = os.path.join(HERE, "bambu")
os.makedirs(OUT, exist_ok=True)

def load(name, rot=0):
    m = trimesh.load(os.path.join(STL, name))
    if rot:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(rot), [0, 0, 1]))
    return m

def module_plate(tray, rot, tray_xy, extras):
    objs = [("Back plate", [("back plate", load("back_plate.stl"), 1)], (85, 128)),
            (tray, [(tray, load(tray + ".stl", rot), 1)], tray_xy)]
    return objs + extras

keys = [("Joiner key", [("joiner key", load("joiner_key.stl"), 1)], (195 + 25 * i, 26)) for i in range(2)]
plates = {
    "1_module_command_station": module_plate("tray_ex_csb1", 0, (208, 170),
        keys + [("Clamp tab", [("clamp tab", load("clamp_tab.stl"), 1)], (195 + 25 * i, 60)) for i in range(2)]),
    "2_module_controller": module_plate("tray_mega", 90, (210, 140), keys),
    "3_module_raspberry_pi": module_plate("tray_pi5", 90, (213, 140), keys),
    "4_cover_command_station": [("Cover command station", [("cover", load("cover_command_station.stl"), 1),
                                                            ("label", load("cover_command_station_label.stl"), 2)], (128, 128))],
    "5_cover_controller": [("Cover controller", [("cover", load("cover_controller.stl"), 1),
                                                  ("label", load("cover_controller_label.stl"), 2)], (128, 128))],
    "6_cover_raspberry_pi": [("Cover raspberry pi", [("cover", load("cover_raspberry_pi.stl"), 1),
                                                      ("label", load("cover_raspberry_pi_label.stl"), 2)], (128, 128))],
    "7_cable_channels": [("Channel %d" % (i + 1), [("channel", load("cable_channel.stl"), 1)], (128, 30 + 38 * i)) for i in range(3)]
                       + [("Lid %d" % (i + 1), [("lid", load("cable_channel_lid.stl"), 1)], (128, 144 + 38 * i)) for i in range(3)],
}

BAMBU = r"C:\Program Files\Bambu Studio\bambu-studio.exe"
P = os.path.join(OS_BAMBU, "presets")
settings = os.path.join(P, "machine_X1C_0.4.json") + ";" + os.path.join(P, "process_0.20mm_BOS1.json")
fils = os.path.join(P, "filament_white_PLA.json") + ";" + os.path.join(P, "filament_blue_PLA.json")
for name, objs in plates.items():
    srcf = os.path.join(OUT, "_src_" + name + ".3mf")
    outf = os.path.join(OUT, "PANEL_" + name + ".3mf")
    write_3mf(srcf, objs)
    r = subprocess.run([BAMBU, "--slice", "0", "--load-settings", settings, "--load-filaments", fils,
                        "--export-3mf", outf, srcf], capture_output=True, text=True, cwd=OUT)
    z = zipfile.ZipFile(outf)
    si = z.read("Metadata/slice_info.config").decode()
    t = int(re.findall(r'key="prediction" value="(\d+)"', si)[0])
    fl = re.findall(r'filament id="(\d)"[^>]*used_g="([\d.]+)"', si)
    print("%-28s exit %d  %d h %02d min  %s" % (name, r.returncode, t // 3600, t % 3600 // 60,
                                                ", ".join("slot %s %s g" % f for f in fl)))
    open(os.path.join(OUT, name + "_preview.png"), "wb").write(z.read("Metadata/plate_1.png"))
    os.remove(srcf)
for f in ("result.json",):
    p = os.path.join(OUT, f)
    if os.path.exists(p):
        os.remove(p)
