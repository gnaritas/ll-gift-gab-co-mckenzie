#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 + favicon-32.png for ll-gift-gab-co-mckenzie.
Identity: berry wrapping-paper field with polka-dot confetti, marigold ribbon arc,
cream serif headline, gift-box glyph. Shop identity only (ruling uid 3034) — no studio,
no banner text. 2026-11-28."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

SERIF_CAND = [
    "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "/System/Library/Fonts/Supplemental/Palatino.ttc",
    "/System/Library/Fonts/Times.ttc",
]
SANS_CAND = [
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/Supplemental/HelveticaNeue.ttc",
]

def load(cands, size):
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

W, H = 1200, 630
img = Image.new("RGB", (W, H))
dr = ImageDraw.Draw(img)

# berry wrap gradient
for y in range(H):
    t = y / (H - 1)
    r = int(87 + (122 - 87) * t)
    g = int(31 + (63 - 31) * t)
    b = int(56 + (77 - 56) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# polka-dot confetti (two offset grids, cream + marigold)
for gy in range(-20, H + 20, 34):
    for gx in range(-20, W + 20, 34):
        ox = ((gy // 34) % 2) * 17
        dr.ellipse([gx + ox, gy, gx + ox + 6, gy + 6], fill=(246, 239, 225))
for gy in range(-10, H + 20, 52):
    for gx in range(-10, W + 20, 52):
        ox = ((gy // 52) % 2) * 26
        dr.ellipse([gx + ox, gy, gx + ox + 5, gy + 5], fill=(201, 133, 43))

# marigold ribbon arcs along the bottom
pts1 = [(x, 545 + 26 * __import__("math").sin(x / 140.0)) for x in range(0, W + 1, 6)]
dr.line(pts1, fill=(201, 133, 43), width=4)
pts2 = [(x, 575 + 22 * __import__("math").sin(x / 120.0 + 2)) for x in range(0, W + 1, 6)]
dr.line(pts2, fill=(229, 169, 90), width=2)

# gift box glyph, right side
bx, by, s = 952, 150, 3.4
def P(x, y): return (bx + x * s, by + y * s)
dr.rectangle([P(6, 16)[0], P(6, 16)[1], P(38, 36)[0], P(38, 36)[1]], outline=(246, 239, 225), width=int(2.2 * s))
dr.line([P(22, 16), P(22, 36)], fill=(201, 133, 43), width=int(2.2 * s))
dr.line([P(6, 22), P(38, 22)], fill=(246, 239, 225), width=int(2.2 * s))
dr.ellipse([P(20.3, 14.3)[0], P(20.3, 14.3)[1], P(23.7, 17.7)[0], P(23.7, 17.7)[1]], fill=(246, 239, 225))
dr.arc([P(14, 8)[0], P(14, 8)[1], P(22, 16)[0], P(22, 16)[1]], start=180, end=330, fill=(201, 133, 43), width=int(2 * s))
dr.arc([P(22, 8)[0], P(22, 8)[1], P(30, 16)[0], P(30, 16)[1]], start=210, end=360, fill=(201, 133, 43), width=int(2 * s))

f_kicker = load(SANS_CAND, 24)
f_brand = load(SERIF_CAND, 84)
f_cat = load(SERIF_CAND, 40)
f_addr = load(SANS_CAND, 30)

dr.text((84, 92), "GIFT SHOP  ·  MCKENZIE, TENNESSEE", font=f_kicker, fill=(229, 169, 90))
dr.text((84, 140), "LL Gift & Gab Co.", font=f_brand, fill=(246, 239, 225))
dr.text((84, 262), "Antiques · Collectibles · Handmade Crafts", font=f_cat, fill=(217, 194, 205))
dr.text((84, 448), "2388 Cedar Street · Grand opening November 27, 2026", font=f_addr, fill=(217, 194, 205))

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")

fav = Image.new("RGBA", (32, 32), (87, 31, 56, 255))
fd = ImageDraw.Draw(fav)
fd.rectangle([4, 13, 27, 27], outline=(246, 239, 225), width=2)
fd.line([(16, 13), (16, 27)], fill=(201, 133, 43), width=2)
fd.line([(4, 17), (27, 17)], fill=(246, 239, 225), width=2)
fav.save(os.path.join(HERE, "public", "favicon-32.png"), "PNG", optimize=True)
print("wrote favicon-32.png", os.path.getsize(os.path.join(HERE, "public", "favicon-32.png")), "bytes")
