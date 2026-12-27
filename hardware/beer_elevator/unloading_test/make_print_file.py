"""One Bambu file, one sheet, any PLA. Run make_unloading_test.py first.
Uses the 3MF writer and X1 Carbon presets from order_station, with 2 walls, 10 % infill and 0.24 mm layers."""
import io, json, re, subprocess, sys, zipfile
from pathlib import Path
import trimesh
from PIL import Image

HERE = Path(__file__).resolve().parent
OSB = HERE.parent / "order_station" / "bambu"
SRC, P = OSB / "make_bambu_3mf.py", OSB / "presets"
g = {"__file__": str(SRC), "__name__": "writer"}
exec(compile(SRC.read_text(encoding="utf-8").split("# Plate 1: two colours.")[0], str(SRC), "exec"), g)
OUT = "BEER_UNLOADING_TEST_V4_PRINT_THIS.3mf"
src, dst, prc = HERE / "_src.3mf", HERE / OUT, HERE / "_process.json"
dst.unlink(missing_ok=True)
pj = json.loads((P / "process_0.20mm_BOS1.json").read_text(encoding="utf-8"))
pj.update(layer_height=sys.argv[1] if len(sys.argv) > 1 else "0.24", wall_loops="2", sparse_infill_density="10%", top_shell_layers="3", bottom_shell_layers="3")
prc.write_text(json.dumps(pj), encoding="utf-8")


def part(name, stl, xy):
    return name, [(name, trimesh.load(HERE / "stl" / (stl + ".stl")), 1)], xy


turn = trimesh.transformations.rotation_matrix(1.5707963267948966, [0, 0, 1])
fl = part("Tilting floor", "tilting_floor", (70, 196)); fl[1][0][1].apply_transform(turn)
g["write_3mf"](str(src), [part("Ramp stand", "ramp_stand", (62, 82)), part("Bumper stand", "bumper_stand", (115, 82)), fl, part("Angle prop", "angle_prop", (160, 50)),
                          part("Triangle strip 1", "triangle_strip", (140, 160)), part("Triangle strip 2", "triangle_strip", (155, 160))] + [part("Shim %d" % i, "shim", (180 + 16 * i, 160)) for i in range(1, 5)])
r = subprocess.run([r"C:\Program Files\Bambu Studio\bambu-studio.exe", "--slice", "0", "--load-settings", "%s;%s" % (P / "machine_X1C_0.4.json", prc),
                    "--load-filaments", "%s;%s" % (P / "filament_white_PLA.json", P / "filament_blue_PLA.json"), "--export-3mf", OUT, str(src)],
                   cwd=HERE, capture_output=True, text=True)
if not dst.exists():
    rj = HERE / "result.json"
    sys.exit("NOT SLICED " + r.stdout[-800:] + (rj.read_text()[:600] if rj.exists() else ""))
k = "Metadata/model_settings.config"
with zipfile.ZipFile(dst) as z:
    s = z.read("Metadata/slice_info.config").decode()
    for q in re.findall(r"<plate>.*?</plate>", s, re.S):
        print("sheet", re.search(r'key="index" value="(\d+)"', q).group(1), re.findall(r'<object [^>]*name="([^"]+)"', q),
              "| minutes", round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), "| grams", re.findall(r'used_g="([\d.]+)"', q),
              "| supports", re.findall(r'key="support_used" value="(\w+)"', q), "| warnings", re.findall(r'<warning msg="([^"]+)"', q))
    j = z.read("Metadata/project_settings.config").decode()
    print({a: re.findall(r'"%s": "?([^",\n]+)' % a, j) for a in ("layer_height", "wall_loops", "sparse_infill_density", "enable_support")})
    im = Image.open(io.BytesIO(z.read("Metadata/plate_1.png"))).convert("RGBA")
    sh = Image.new("RGBA", im.size, (110, 130, 160, 255)); sh.alpha_composite(im); sh.convert("RGB").save(HERE / "print_sheet_preview.png")
    # saved unsliced: Bambu Studio slices it when opened
    keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}
keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
for n in list(keep):
    if n.endswith(".rels"):
        keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in keep.items():
        z.writestr(n, b)
for n in ("_src.3mf", "result.json", "_process.json"):
    (HERE / n).unlink(missing_ok=True)
