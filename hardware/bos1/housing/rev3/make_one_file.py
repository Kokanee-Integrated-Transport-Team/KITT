"""One Bambu file, two plates: plate 1 = light insert, front liner and back liner (filament 1, blue or black),
plate 2 = diffuser (filament 2, white). Run make_insert.py and make_liners.py first."""
import json, re, shutil, subprocess, zipfile
from pathlib import Path
import trimesh

HERE = Path(__file__).resolve().parent
BAM = HERE / "bambu"
SRC = HERE.parent / "bambu" / "make_bambu_3mf.py"
g = {"__file__": str(BAM / "x.py"), "__name__": "writer"}
exec(compile(SRC.read_text(encoding="utf-8").split("# Plate 1: two colours.")[0], str(SRC), "exec"), g)
OUT = "BOS-1_PRINT_THIS.3mf"
src, dst = BAM / ("_src_" + OUT), BAM / OUT
dst.unlink(missing_ok=True)
STRIDE = 256 * 1.2                        # Bambu Studio spaces plates 1.2 bed widths apart
TURN = trimesh.transformations.rotation_matrix(1.5707963267948966, [0, 0, 1])


def part(name, stl, ext, xy, turn=False):
    mm = trimesh.load(HERE / stl)
    if turn:
        mm.apply_transform(TURN)
    return name, [(name, mm, ext)], xy


g["write_3mf"](str(src), [part("Light insert", "1_light_insert.stl", 1, (200, 185)),
                          part("Front liner", "4_front_liner.stl", 1, (85, 185), True),
                          part("Back liner", "5_back_liner.stl", 1, (100, 80), True),
                          part("Diffuser", "2_diffuser.stl", 2, (128 + STRIDE, 128))])
with zipfile.ZipFile(src) as z:
    files = {n: z.read(n) for n in z.namelist()}
k = "Metadata/model_settings.config"
t = files[k].decode()
inst = re.findall(r"<model_instance>.*?</model_instance>", t, re.S)
assert len(inst) == 4
inst = ["".join(inst[:3]), inst[3]]
plates = "".join('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value="%s"/>'
                 '<metadata key="locked" value="false"/>%s</plate>' % (i + 1, n, inst[i])
                 for i, n in enumerate(("1 Insert and liners - BLUE or BLACK", "2 Diffuser - WHITE")))
files[k] = re.sub(r"<plate>.*</plate>", lambda m: plates, t, flags=re.S).encode()
with zipfile.ZipFile(src, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in files.items():
        z.writestr(n, b)
subprocess.run([r"C:\Program Files\Bambu Studio\bambu-studio.exe", "--slice", "0",
                "--load-settings", "presets/machine_X1C_0.4.json;presets/process_solid.json",
                "--load-filaments", "presets/filament_blue_PLA.json;presets/filament_white_PLA.json", "--export-3mf", OUT, str(src)],
               cwd=BAM, capture_output=True)
if not dst.exists():
    raise SystemExit("NOT SLICED: " + (BAM / "result.json").read_text()[:600])
with zipfile.ZipFile(dst) as z:
    s = z.read("Metadata/slice_info.config").decode()
    for p in re.findall(r"<plate>.*?</plate>", s, re.S):
        print("plate", re.search(r'key="index" value="(\d+)"', p).group(1), re.findall(r'<object [^>]*name="([^"]+)"', p),
              "| minutes", round(int(re.search(r'key="prediction" value="(\d+)"', p).group(1)) / 60),
              "| grams", re.findall(r'used_g="([\d.]+)"', p), re.findall(r'color="(#\w+)"', p),
              "| supports", re.findall(r'key="support_used" value="(\w+)"', p), "| warnings", re.findall(r'<warning msg="([^"]+)"', p))
    print("gcode:", [n for n in z.namelist() if n.endswith(".gcode")])
    print("names:", re.findall(r'key="plater_name" value="([^"]*)"', z.read(k).decode()))
    from PIL import Image
    import io
    im = [Image.open(io.BytesIO(z.read("Metadata/plate_%d.png" % i))).convert("RGBA") for i in (1, 2)]
    sheet = Image.new("RGBA", (im[0].width * 2, im[0].height), (170, 185, 200, 255))
    for i, m in enumerate(im):
        sheet.alpha_composite(m, (i * im[0].width, 0))
    sheet.convert("RGB").save(BAM / "BOS-1_PRINT_THIS_preview.png")

# The command line slicer labels plate 2 as filament 1 in the sliced file, so the project is saved without the sliced
# data: Bambu Studio slices it when opened, with the right filament on each plate.
with zipfile.ZipFile(dst) as z:
    keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}
keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
for n in list(keep):
    if n.endswith(".rels"):
        keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in keep.items():
        z.writestr(n, b)

down = Path.home() / "Downloads"
for d in (HERE.parent / "PRINT THESE", down / "BOS-1 PRINT THESE"):
    shutil.rmtree(d, ignore_errors=True)
shutil.copy2(dst, HERE.parent / OUT)
shutil.copy2(dst, down / OUT)
p = HERE / "README.md"
t = p.read_text(encoding="utf-8")
t = t.replace("Print the two files in `order_station/PRINT THESE`: the light insert", "Print `order_station/BOS-1_PRINT_THIS.3mf`, one sheet per part: the light insert") \
     .replace("`make_insert.py` makes both.", "`make_insert.py`, then `make_one_file.py`, make it.")
p.write_text(t, encoding="utf-8", newline="\n")
p = HERE.parents[1] / "KITT_HANDOFF.md"
t = p.read_text(encoding="utf-8").replace("Print files in `order_station/PRINT THESE` on the desktop", "Print file `order_station/BOS-1_PRINT_THIS.3mf` on the desktop")
p.write_text(t, encoding="utf-8", newline="\n")
shutil.copy2(p, down / "KITT_HANDOFF.md")
