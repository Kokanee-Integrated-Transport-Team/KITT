"""Crop the renders onto white and make the copper picture."""
import pymupdf
from PIL import Image, ImageChops

pymupdf.open("routed.svg")[0].get_pixmap(matrix=pymupdf.Matrix(7, 7)).save("../RevH_board_copper.png")
for n in ("top", "bottom", "3d"):
    p = "../RevH_board_%s.png" % n
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, "white")
    bg.alpha_composite(im)
    b = bg.convert("RGB")
    bb = ImageChops.difference(b, Image.new("RGB", b.size, "white")).getbbox()
    b.crop((max(bb[0] - 20, 0), max(bb[1] - 20, 0), bb[2] + 20, bb[3] + 20)).save(p)
