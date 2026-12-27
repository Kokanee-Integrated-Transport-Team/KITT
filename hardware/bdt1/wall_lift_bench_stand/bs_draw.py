"""bench_stand_3d.png.  Run: py -B bs_draw.py   The lift drawing functions are read from ../wall_lift_v2/wl2_draw.py (not edited)."""
import sys, json
sys.dont_write_bytecode = True
import bs_model as S
import wl2_draw as D
from bs_model import W, Manifold
from PIL import Image, ImageDraw
D.mat("wood", D._s((0.86, 0.70, 0.47)), 0.05, 8, 1); D.mat("ply", D._s((0.74, 0.55, 0.34)), 0.05, 8, 1); D.mat("red", D._s((0.85, 0.08, 0.08)), 0.3, 30, 1); D.mat("yel", D._s((0.95, 0.80, 0.10)), 0.2, 30, 1); D.mat("jug", D._s((0.45, 0.62, 0.80)), 0.2, 30, 1)
Mm, tag, title, font, INK = D.Mm, D.tag, D.title, D.font, D.INK
body, head = S.stop_button()
def stand(only=None):
    o = [Mm(m, "wood" if k in ("upright", "block") else "ply") for k, m in S.WOOD.items()]
    o += [Mm(S.HOLDER, "print"), Mm(S.pads(), "print"), Mm(body, "yel"), Mm(head, "red")]
    return o
def jugs(): return [Mm(W.rod_z(75, -25, k * 195, S.S_FOOT, S.S_FOOT + 230) + W.rod_z(22, -25, k * 195, S.S_FOOT + 230, S.S_FOOT + 265), "jug") for k in (1, -1)]
floor = lambda: Mm(W.box(-900, 900, -900, 900, S.S_FLOOR - 10, S.S_FLOOR), "wall")
T, P = W.S_PC_TOP, W.S_PC_PICK
wa, wb, H = 1500, 1300, 2400; hb = H // 2
lift = lambda at, **k: D.fixed(wall=False, cart_at=at, **k)
a, ca = D.shot([floor()] + stand() + jugs() + lift(T) + D.cart(T, can=True), (4300, 3300, 1500), (-20, 0, 735), wa, H, 23, light=(0.6, 0.4, 0.75))
tag(a, ca, (95, 71, T + 40), "gondola with a full can\nat the top position", 150, -150)
tag(a, ca, (-19, 70, 1250), "2x6, 1600 long, flat\nface to the rail", 200, -40)
tag(a, ca, (10, 60, 950), "the 8 wall brackets of the\nlift, screwed to the 2x6", 230, 20)
tag(a, ca, (-19, 158, S.STOP_S), "STOP button in the\nprinted holder", 130, 60)
tag(a, ca, (0, 88, 300), "plywood gusset,\none each side", 260, -80)
tag(a, ca, (-25, -195, 150), "about 5 kg each side\n(water jug or weights)", -330, -260)
tag(a, ca, (280, -100, S.S_FOOT), "plywood foot 610 x 610 x 18", -330, 130)
tag(a, ca, (270, 285, S.S_FLOOR + 4), "printed pad,\n4 corners", -60, 110)
tag(a, ca, (-38, 0, 1505), "cord to a wall or door frame\nfor the drop test", -480, -90)
title(a, "A  Bench stand with the whole lift", "same brackets and spacings as on the wall; rail bottom end 116 mm above the floor")
b, cb = D.shot([floor()] + stand() + lift(T, s1=330), (-1150, 900, 520), (-110, 0, 120), wb, hb, 32, light=(-0.5, 0.5, 0.75))
tag(b, cb, (-279, 10, S.S_FOOT + 22), "2x6 offcut 242 long, flat on the\nfoot board between the gussets", -560, 100)
tag(b, cb, (-120, 88, 200), "gusset 280 x 600,\n18 plywood", 180, -150)
tag(b, cb, (-38, 0, 340), "2x6 upright", 260, -40)
tag(b, cb, (-290, -190, S.S_FOOT), "foot board", 10, -130)
title(b, "B  Foot, seen from behind")
c, cc = D.shot(stand() + lift(T, s1=1300), (620, 760, 1010), (0, 70, 885), wb, hb, 30, light=(0.5, 0.6, 0.7))
tag(c, cc, (-19, 146, S.STOP_S + 5), "STOP faces sideways, away\nfrom the gondola", 60, -260)
tag(c, cc, (-10, 105, S.STOP_S - 26), "printed holder, 22 mount,\n2 wood screws", -40, 260)
tag(c, cc, (10, 60, 950), "wall bracket", -470, -60)
tag(c, cc, (30, 40, 800), "C-beam", -430, 90)
title(c, "C  STOP button holder")
im = Image.new("RGB", (wa + wb, H), "white"); im.paste(a, (0, 0)); im.paste(b, (wa, 0)); im.paste(c, (wa, hb))
dr = ImageDraw.Draw(im); dr.line((wa, 0, wa, H), fill="white", width=6); dr.line((wa, hb, wa + wb, hb), fill="white", width=6)
im.save(S.HERE + "/bench_stand_3d.png"); print(im.size)
