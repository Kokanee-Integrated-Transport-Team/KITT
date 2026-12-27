"""One Bambu file, two sheets, any PLA. Run make_unloading_test.py first.
Uses the 3MF writer and X1 Carbon presets from order_station."""
import io, re, subprocess, sys, zipfile
from pathlib import Path
import trimesh
from PIL import Image

HERE = Path(__file__).resolve().parent
OSB = HERE.parent / "order_station" / "bambu"
SRC, P = OSB / "make_bambu_3mf.py", OSB / "presets"
g = {"__file__": str(SRC), "__name__": "writer"}
exec(compile(SRC.read_text(encoding="utf-8").split("# Plate 1: two colours.")[0], str(SRC), "exec"), g)
OUT = "BEER_UNLOADING_TEST_PRINT_THIS.3mf"
src, dst = HERE / "_src.3mf", HERE / OUT
dst.unlink(missing_ok=True)
S = 256 * 1.2                             # Bambu Studio spaces plates 1.2 bed widths apart


def part(name, stl, xy):
    return name, [(name, trimesh.load(HERE / "stl" / (stl + ".stl")), 1)], xy


SHEETS = [("1 Track plate, ramp, wall", [part("Track plate", "track_plate", (200, 128)), part("Ramp block", "ramp_block", (122, 160)),
                                         part("Catch wall", "catch_wall", (50, 175))]),
          ("2 Floor, angle block, triangles", [part("Tilting floor", "tilting_floor", (80 + S, 130)), part("Angle block", "angle_block", (175 + S, 80)),
                                               part("Triangles 1", "saddle", (175 + S, 135)), part("Triangles 2", "saddle", (175 + S, 160))])]
g["write_3mf"](str(src), [p for _, q in SHEETS for p in q])
with zipfile.ZipFile(src) as z:
    files = {n: z.read(n) for n in z.namelist()}
k = "Metadata/model_settings.config"
t = files[k].decode()
inst = re.findall(r"<model_instance>.*?</model_instance>", t, re.S)
assert len(inst) == 7
pl, i = "", 0
for n, (name, q) in enumerate(SHEETS, 1):
    pl += ('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value="%s"/><metadata key="locked" value="false"/>%s</plate>'
           % (n, name, "".join(inst[i:i + len(q)])))
    i += len(q)
files[k] = re.sub(r"<plate>.*</plate>", lambda m: pl, t, flags=re.S).encode()
with zipfile.ZipFile(src, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in files.items():
        z.writestr(n, b)
r = subprocess.run([r"C:\Program Files\Bambu Studio\bambu-studio.exe", "--slice", "0",
                    "--load-settings", "%s;%s" % (P / "machine_X1C_0.4.json", P / "process_0.20mm_BOS1.json"),
                    "--load-filaments", "%s;%s" % (P / "filament_white_PLA.json", P / "filament_blue_PLA.json"), "--export-3mf", OUT, str(src)],
                   cwd=HERE, capture_output=True, text=True)
if not dst.exists():
    rj = HERE / "result.json"
    sys.exit("NOT SLICED " + r.stdout[-800:] + (rj.read_text()[:600] if rj.exists() else ""))
with zipfile.ZipFile(dst) as z:
    s = z.read("Metadata/slice_info.config").decode()
    for q in re.findall(r"<plate>.*?</plate>", s, re.S):
        print("sheet", re.search(r'key="index" value="(\d+)"', q).group(1), re.findall(r'<object [^>]*name="([^"]+)"', q),
              "| minutes", round(int(re.search(r'key="prediction" value="(\d+)"', q).group(1)) / 60), "| grams", re.findall(r'used_g="([\d.]+)"', q),
              "| supports", re.findall(r'key="support_used" value="(\w+)"', q), "| warnings", re.findall(r'<warning msg="([^"]+)"', q))
    j = z.read("Metadata/project_settings.config").decode()
    print({a: re.findall(r'"%s": "?([^",\n]+)' % a, j) for a in ("sparse_infill_density", "wall_loops", "layer_height", "brim_type", "enable_support", "curr_bed_type")})
    im = [Image.open(io.BytesIO(z.read("Metadata/plate_%d.png" % n))).convert("RGBA") for n in (1, 2)]
    sh = Image.new("RGBA", (im[0].width * 2, im[0].height), (110, 130, 160, 255))
    for n, m in enumerate(im):
        sh.alpha_composite(m, (n * im[0].width, 0))
    sh.convert("RGB").save(HERE / "print_sheets_preview.png")
    # saved unsliced: Bambu Studio slices it when opened
    keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}
keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
for n in list(keep):
    if n.endswith(".rels"):
        keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in keep.items():
        z.writestr(n, b)
for n in ("_src.3mf", "result.json"):
    (HERE / n).unlink(missing_ok=True)
