"""PLANT 001 sprite: 5 office pots; pot 2 has dry cracked light soil + drooping leaves; others dark moist soil, upright leaves."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 520; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(236, 230, 214, 255)); d.rectangle([0, 380, W, 410], fill=(170, 130, 95, 255))
pots = [(200, 100, 80), (90, 130, 200), (230, 180, 60), (120, 170, 120), (190, 120, 190)]
G = (60, 150, 70, 255)
for i, pc in enumerate(pots):
    cx = 95 + i * 178; dry = i == 1
    d.polygon([(cx - 60, 270), (cx + 60, 270), (cx + 45, 380), (cx - 45, 380)], fill=pc + (255,))
    d.ellipse([cx - 60, 258, cx + 60, 282], fill=(200, 170, 120, 255) if dry else (80, 55, 35, 255))
    if dry:
        d.line([(cx - 30, 268), (cx - 5, 274), (cx + 10, 266)], fill=(140, 110, 70, 255), width=3)
        d.line([(cx + 20, 264), (cx + 35, 272)], fill=(140, 110, 70, 255), width=3)
    for a in (-50, -20, 10, 40):
        ang = math.radians(a)
        if dry:
            sx, sy = cx, 262; mx, my = cx + 55 * math.sin(ang), 215; ex, ey = cx + 95 * math.sin(ang) + (25 if a > 0 else -25), 270
            d.line([(sx, sy), (mx, my)], fill=(110, 140, 70, 255), width=7); d.line([(mx, my), (ex, ey)], fill=(110, 140, 70, 255), width=7)
            d.ellipse([ex - 14, ey - 8, ex + 14, ey + 18], fill=(160, 160, 80, 255))
        else:
            ex, ey = cx + 70 * math.sin(ang), 262 - 140 * math.cos(ang)
            d.line([(cx, 262), (ex, ey)], fill=G, width=7); d.ellipse([ex - 20, ey - 30, ex + 20, ey + 10], fill=G)
    d.ellipse([cx - 26, 430, cx + 26, 482], fill=(40, 50, 80, 255)); d.text((cx, 456), str(i + 1), font=S.F("Bold", 32), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/plants.png"); print("ok")
