"""BOS-1 revision 4: one Bambu Studio file, three sheets. Run make_case.py and make_light_parts.py first.
  sheet 1  front plate, one piece          white with blue lettering (filament 2 white, filament 1 blue)
  sheet 2  light shield, reader carrier  blue or black (filament 1), solid infill
  sheet 3  back box and diffuser         white (filament 2)
Uses the 3MF writer in ../bambu/make_bambu_3mf.py."""
import io, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path
import trimesh

HERE = Path(__file__).resolve().parent
BAM = HERE / "bambu"
SRC = HERE.parent / "bambu" / "make_bambu_3mf.py"
g = {"__file__": str(BAM / "x.py"), "__name__": "writer"}
exec(compile(SRC.read_text(encoding="utf-8").split("# Plate 1: two colours.")[0], str(SRC), "exec"), g)
OUT = "BOS-1_rev4_PRINT_THIS.3mf"
src, dst = BAM / ("_src_" + OUT), BAM / OUT
dst.unlink(missing_ok=True)
S = 256 * 1.2                             # Bambu Studio spaces sheets 1.2 bed widths apart, two per row
ORG = [(0, 0), (S, 0), (0, -S)]
load = lambda n: trimesh.load(HERE / n)


def obj(name, parts, sheet, xy):
    return name, [(pn, load(stl), ext) for pn, stl, ext in parts], (xy[0] + ORG[sheet][0], xy[1] + ORG[sheet][1])


OBJS = [obj("Front plate with light shield and diffuser",
            [("front plate", "6_front_white.stl", 2), ("lettering", "1b_front_plate_logo.stl", 1),
             ("light shield", "6_front_shield.stl", 1), ("diffuser", "6_front_diffuser.stl", 2)], 0, (128, 128)),
        obj("Reader carrier", [("reader carrier", "3_reader_carrier.stl", 1)], 1, (128, 128)),
        obj("Back box", [("back box", "4_back_box.stl", 2)], 2, (128, 128))]
SHEETS = [("1 Front plate, shield, diffuser - WHITE and BLUE", 1), ("2 Reader carrier - BLUE or BLACK", 1), ("3 Back box - WHITE", 1)]
g["write_3mf"](str(src), OBJS)
with zipfile.ZipFile(src) as z:
    files = {n: z.read(n) for n in z.namelist()}
k = "Metadata/model_settings.config"
t = files[k].decode()
for nm in ("light shield", "Reader carrier"):       # solid, so no light passes
    a = '<metadata key="name" value="%s"/>' % nm
    assert a in t
    t = t.replace(a, a + '<metadata key="sparse_infill_density" value="100%"/>', 1)
inst = re.findall(r"<model_instance>.*?</model_instance>", t, re.S)
assert len(inst) == 3
plates, i = "", 0
for n, (name, cnt) in enumerate(SHEETS):
    plates += ('<plate><metadata key="plater_id" value="%d"/><metadata key="plater_name" value="%s"/>'
               '<metadata key="locked" value="false"/>%s</plate>' % (n + 1, name, "".join(inst[i:i + cnt])))
    i += cnt
files[k] = re.sub(r"<plate>.*</plate>", lambda m: plates, t, flags=re.S).encode()
with zipfile.ZipFile(src, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in files.items():
        z.writestr(n, b)
r = subprocess.run([r"C:\Program Files\Bambu Studio\bambu-studio.exe", "--slice", "0",
                    "--load-settings", "presets/machine_X1C_0.4.json;presets/process_0.20mm_BOS1.json",
                    "--load-filaments", "presets/filament_blue_PLA.json;presets/filament_white_PLA.json", "--export-3mf", OUT, str(src)],
                   cwd=BAM, capture_output=True)
if not dst.exists():
    raise SystemExit("NOT SLICED: exit %s %s" % (r.returncode, (BAM / "result.json").read_text()[:800] if (BAM / "result.json").exists() else r.stdout[-500:]))
with zipfile.ZipFile(dst) as z:
    s = z.read("Metadata/slice_info.config").decode()
    for p in re.findall(r"<plate>.*?</plate>", s, re.S):
        print("sheet", re.search(r'key="index" value="(\d+)"', p).group(1), re.findall(r'<object [^>]*name="([^"]+)"', p),
              "| minutes", round(int(re.search(r'key="prediction" value="(\d+)"', p).group(1)) / 60),
              "| grams", re.findall(r'used_g="([\d.]+)"', p), re.findall(r'color="(#\w+)"', p),
              "| supports", re.findall(r'key="support_used" value="(\w+)"', p), "| warnings", re.findall(r'<warning msg="([^"]+)"', p))
    print("gcode:", [n for n in z.namelist() if n.endswith(".gcode")])
    from PIL import Image
    im = [Image.open(io.BytesIO(z.read("Metadata/plate_%d.png" % i))).convert("RGBA") for i in (1, 2, 3)]
    sheet = Image.new("RGBA", (im[0].width * 3, im[0].height), (170, 185, 200, 255))
    for i, m in enumerate(im):
        sheet.alpha_composite(m, (i * im[0].width, 0))
    sheet.convert("RGB").save(HERE / "rev4_print_sheets.png")
    keep = {n: z.read(n) for n in z.namelist() if not re.search(r"plate_\d+\.gcode|slice_info|plate_\d+\.json", n)}
# saved without the sliced data, so Bambu Studio slices each sheet with the filament chosen at the printer
keep[k] = re.sub(rb'\s*<metadata key="gcode_file"[^>]*/>', b"", keep[k])
for n in list(keep):
    if n.endswith(".rels"):
        keep[n] = re.sub(rb"<Relationship [^>]*gcode[^>]*/>", b"", keep[n])
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in keep.items():
        z.writestr(n, b)
print("names:", re.findall(r'key="plater_name" value="([^"]*)"', keep[k].decode()))
print("solid parts:", keep[k].decode().count('sparse_infill_density'))
shutil.copy2(dst, HERE.parent / OUT)
shutil.copy2(dst, Path.home() / "Downloads" / OUT)
print("saved", HERE.parent / OUT)
