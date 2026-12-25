"""Glacier Station unloader: assembly animation and step sheet.
  py -B make_assembly_guide.py still intro hold7 120 [fast]   render the listed frames (labels or numbers) to _frames/
  py -B make_assembly_guide.py all [workers] [redo]           render every frame, then the GIF and the sheet
  py -B make_assembly_guide.py gif [colours]                  GIF from _frames/
  py -B make_assembly_guide.py sheet                          assembly_steps.png
  py -B make_assembly_guide.py info
Renderer: r3d_glow.py (copy of the project's own, in _src). Writes in this folder only. Model only: nothing printed or built."""
import sys, os, math, time
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import ag_scene as S
from r3d_glow import Camera, render, to_pil
P = S.P
HERE = S.HERE; FR_DIR = HERE + "/_frames"
W, HT = 1280, 700
MW, MH, MX, MY = 1280, 528, 0, 40
INK = (30, 34, 40); BLUE = (0, 60, 160); REDT = (170, 30, 30); GREY = (90, 98, 110)
NOTE1 = "Model only, nothing printed or built yet. The room tower back window is being made taller for the electronics (design in progress,"
NOTE2 = "bdt1_electronics_v3). The assembly of the mechanism does not change. The tower part may be reissued."
SBOX = ((-540, 500), (-480, 250), (-30, 300))
LEGEND = [("rod", "steel rod 8 x 200, 2"), ("bush", "LM8LUU bushing, 4"), ("collar", "8 mm stop collar, 2"), ("pin", "steel pin 8 x 90, 4"), ("brg", "625ZZ bearing, 2"), ("brass", "M3 insert, 16"), ("wscrew", "wood screw, 16")]


def font(n, b=False): return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", int(n))


FRAMES = S.build_frames(); NF = len(FRAMES)
LABEL = {f["label"]: i for i, f in enumerate(FRAMES) if f["label"]}
PALE = ("tower", "wall_stand", "room_stand", "tie_a", "tie_b", "ramp")
_PACK = None
def packs():
    global _PACK
    if _PACK is None: _PACK = {k: S.pack(v) for k, v in S.G.items()}
    return _PACK


def shifted(g, d):
    q = dict(g); q["T"] = g["T"] + np.asarray(d, float); return q


def rotz(g, ang, origin):
    c, s = math.cos(ang), math.sin(ang); Rm = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]]); o = np.array([origin[0], origin[1], 0.0])
    q = dict(g); q["T"] = (g["T"] - o) @ Rm.T + o; q["N"] = g["N"] @ Rm.T; return q


def join(groups):
    out = {}; off = 0; ob = []
    for g in groups: ob.append(g["obj"] + off); off += int(g["obj"].max()) + 1
    for k in groups[0]: out[k] = np.concatenate(ob) if k == "obj" else np.concatenate([g[k] for g in groups])
    return out


def scene(f, ghost_alpha=0.50, ghost=None):
    Pk = packs(); t = f["travel"]; parts = []; gh = f["ghost"] if ghost is None else ghost
    for name, off in f["off"].items():
        g = Pk[name]; d = np.array(off, float)
        if S.SIDE[name] == "room": d = d + (-t, 0, 0)
        elif S.SIDE[name] == "wall": d = d + (t, 0, 0)
        if name in ("pinion", "pin_screw") and abs(t) > 1e-9: g = rotz(g, t / P.RP, (S.XP, 0.0))
        q = shifted(g, d)
        if name in gh: q["alpha"] = np.full(len(q["alpha"]), ghost_alpha)
        if name in gh and name in PALE: q["C"] = 0.55 * q["C"] + 0.45 * np.array([0.42, 0.52, 0.70])
        parts.append(q)
    if f["can"] is not None: parts.append(shifted(Pk["can"], (f["can"][0], 0.0, f["can"][1])))
    return join(parts)


def shot(f, w=MW, h=MH, fast=False, **kw):
    eye, tgt, fov = f["cam"]; cam = Camera(eye, tgt, fov, w, h)
    return to_pil(render(scene(f, **kw), cam, ss=1 if fast else 2, ao_scale=30, shadow_res=1200 if fast else 2600, shadow_box=SBOX)), cam


# ---------------- 2D ----------------
def tag(dr, cam, p3, dxy, text, f, col=None, ox=MX, oy=MY, w=MW, h=MH):
    p = cam.project([p3])[0][0]
    if not (6 < p[0] < w - 6 and 6 < p[1] < h - 6): return
    ax, ay = ox + p[0], oy + p[1]; tw = dr.textlength(text, font=f); th = f.size + 4
    tx = min(max(ax + dxy[0], ox + 6), ox + w - tw - 12); ty = min(max(ay + dxy[1], oy + 6), oy + h - th - 10)
    cx = min(max(ax, tx), tx + tw); cy = ty - 3 if ay < ty else ty + th + 2
    dr.line((ax, ay, cx, cy), fill=(255, 255, 255), width=4); dr.line((ax, ay, cx, cy), fill=INK, width=2)
    dr.ellipse((ax - 4, ay - 4, ax + 4, ay + 4), fill=(255, 255, 255), outline=INK, width=2)
    bg = (255, 255, 255) if col is None else S.RGB(col); dark = sum(bg) < 430
    dr.rounded_rectangle((tx - 6, ty - 4, tx + tw + 6, ty + th + 2), 5, fill=bg, outline=INK, width=1); dr.text((tx, ty), text, font=f, fill=(255, 255, 255) if dark else INK)


def wrap(dr, x, y, text, f, maxw, fill=INK, gap=4):
    line = ""
    for w_ in text.split():
        if dr.textlength((line + " " + w_).strip(), font=f) > maxw: dr.text((x, y), line, font=f, fill=fill); y += f.size + gap; line = w_
        else: line = (line + " " + w_).strip()
    if line: dr.text((x, y), line, font=f, fill=fill); y += f.size + gap
    return y


def info_of(f):
    n = f["step"]
    if n == 0: return dict(S.INTRO, badge="PARTS", hw="13 printed pieces, 3 plates\n(the two gauges are tools)")
    if n > S.NSTEP: return dict(S.FINAL, badge="DONE", hw="355 mL can on an HO flat car\nfor scale")
    return dict(S.STEPS[n - 1], badge=str(n))


def legend(dr, x0, y0):
    f = font(13); wd = 190; ht = 8 + 19 * len(LEGEND)
    dr.rounded_rectangle((x0, y0, x0 + wd, y0 + ht), 6, fill=(255, 255, 255), outline=GREY, width=1)
    for k, (m, txt) in enumerate(LEGEND):
        y = y0 + 6 + 19 * k; dr.rectangle((x0 + 8, y + 1, x0 + 24, y + 13), fill=S.RGB(m), outline=INK); dr.text((x0 + 31, y - 1), txt, font=f, fill=INK)


def compose(i, fast=False):
    f = FRAMES[i]; pic, cam = shot(f, fast=fast); I = info_of(f)
    im = Image.new("RGB", (W, HT), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((10, 7), "Glacier Station unloader: assembly", font=font(22, True), fill=BLUE)
    dr.text((400, 5), NOTE1, font=font(13), fill=REDT); dr.text((400, 21), NOTE2, font=font(13), fill=REDT)
    im.paste(pic, (MX, MY)); legend(dr, MX + 8, MY + 8)
    if f["tagged"]:
        ft = font(15, True)
        for p3, text, dxy, col in I["tags"]: tag(dr, cam, p3, dxy, text, ft, col)
    dr.rectangle((MX, MY, MX + MW - 1, MY + MH - 1), outline=GREY, width=2)
    by = MY + MH + 8
    dr.rounded_rectangle((8, by, 96, by + 112), 10, fill=BLUE)
    if I["badge"].isdigit():
        dr.text((18, by + 6), "STEP", font=font(15, True), fill=(255, 255, 255)); dr.text((18, by + 24), I["badge"], font=font(52, True), fill=(255, 255, 255)); dr.text((18, by + 86), "of %d" % S.NSTEP, font=font(15, True), fill=(255, 255, 255))
    else: dr.text((52 - dr.textlength(I["badge"], font=font(19, True)) / 2, by + 44), I["badge"], font=font(19, True), fill=(255, 255, 255))
    dr.text((110, by + 2), I["title"], font=font(24, True), fill=BLUE); wrap(dr, 110, by + 36, I["text"], font(17), W - 110 - 318)
    x0 = W - 300; dr.rounded_rectangle((x0, by, W - 8, by + 112), 8, fill=(246, 247, 249), outline=GREY, width=1)
    dr.text((x0 + 10, by + 5), "Hardware in this step", font=font(14, True), fill=BLUE); y = by + 25
    for ln in I["hw"].split("\n"): dr.text((x0 + 10, y), ln, font=font(14), fill=INK); y += 18
    dr.rectangle((0, HT - 5, int(W * (i + 1) / NF), HT - 1), fill=BLUE)
    return im


def render_frame(a):
    i, fast = a if isinstance(a, tuple) else (a, False)
    t = time.time(); compose(i, fast).save(FR_DIR + "/f%04d.png" % i); return i, round(time.time() - t, 1)


# ---------------- GIF ----------------
def build_gif(colours=200, name="bdt1_assembly.gif", scale=1.0):
    fr = [Image.open(FR_DIR + "/f%04d.png" % i).convert("RGB") for i in range(NF)]
    if scale != 1.0: fr = [f.resize((int(W * scale), int(HT * scale)), Image.LANCZOS) for f in fr]
    w, h = fr[0].size
    samp = fr[::6]; cols = 8; rows = (len(samp) + cols - 1) // cols
    mos = Image.new("RGB", (cols * (w // 2), rows * (h // 2)))
    for k, s in enumerate(samp): mos.paste(s.resize((w // 2, h // 2), Image.BILINEAR), ((k % cols) * (w // 2), (k // cols) * (h // 2)))
    fixed = [S.RGB(m) for m, _ in LEGEND] + [BLUE, (255, 255, 255), INK, REDT, GREY, (246, 247, 249)]
    nq = colours - len(fixed)
    base = mos.quantize(nq, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).getpalette()[:nq * 3]
    plist = base + [v for c in fixed for v in c] + [255, 0, 255] * (256 - colours)
    pal = Image.new("P", (1, 1)); pal.putpalette(plist)
    out = []; prev = None
    for f in fr:
        q = np.array(f.quantize(palette=pal, dither=Image.Dither.NONE)); d = q.copy()
        if prev is not None: d[q == prev] = 255
        prev = q; im = Image.fromarray(d, "P"); im.putpalette(plist); out.append(im)
    dur = [int(round(f["dur"] / 10.0)) * 10 for f in FRAMES]
    path = HERE + "/" + name
    out[0].save(path, save_all=True, append_images=out[1:], duration=dur, loop=0, transparency=255, disposal=1, optimize=False)
    g = Image.open(path); bad = 0
    for k in (0, NF // 3, NF // 2, NF - 1):
        g.seek(k); a = np.asarray(g.convert("RGB"), int); b = np.asarray(fr[k].quantize(palette=pal, dither=Image.Dither.NONE).convert("RGB"), int); bad = max(bad, int(np.abs(a - b).max()))
    print("gif", NF, "frames", round(sum(dur) / 1000.0, 1), "s", round(os.path.getsize(path) / 1e6, 2), "MB", (w, h), "colours", colours, "decode check, largest difference:", bad, "frames in file:", g.n_frames)
    return os.path.getsize(path)


if __name__ == "__main__":
    os.makedirs(FR_DIR, exist_ok=True)
    a = sys.argv[1:] or ["info"]
    from multiprocessing import Pool
    if a[0] == "still":
        t = time.time(); fast = "fast" in a
        ids = [LABEL[v] if v in LABEL else int(v) for v in a[1:] if v != "fast"]
        with Pool(min(len(ids), 8)) as pool: print(pool.map(render_frame, [(i, fast) for i in ids]), round(time.time() - t, 1), "s")
    elif a[0] == "all":
        todo = [i for i in range(NF) if "redo" in a or not os.path.exists(FR_DIR + "/f%04d.png" % i)]
        t = time.time()
        with Pool(int(a[1]) if len(a) > 1 and a[1].isdigit() else 8) as pool:
            for k, (i, dt) in enumerate(pool.imap_unordered(render_frame, todo)):
                if k % 25 == 0: print("done", k + 1, "of", len(todo), "frame", i, dt, "s", round(time.time() - t), "s", flush=True)
        build_gif()
    elif a[0] == "gif":
        build_gif(int(a[1]) if len(a) > 1 else 200)
    elif a[0] == "sheet":
        import make_sheet; make_sheet.sheet()
    elif a[0] == "info":
        print(NF, "frames", round(sum(f["dur"] for f in FRAMES) / 1000.0, 1), "s", LABEL)
