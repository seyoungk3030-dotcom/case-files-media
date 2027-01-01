"""TOWEL 001 sprite: 5 hand towels on hooks in the office restroom; towel 4 is wet: darker colour, drips, hangs heavy and limp -> 4번."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 580; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(210, 228, 236, 255))
d.text((W // 2, 44), "화장실 손수건 걸이", font=S.F("Bold", 36), fill=(40, 70, 90, 255), anchor="mm")
cols = [(120, 170, 230), (240, 170, 190), (140, 210, 160), (250, 210, 110), (190, 160, 230)]
d.rectangle([40, 96, W - 40, 110], fill=(150, 150, 160, 255))
for i, c in enumerate(cols):
    x = 60 + i * 164
    d.ellipse([x + 52, 92, x + 72, 112], fill=(120, 120, 130, 255))
    if i == 3:
        dk = tuple(int(v * 0.72) for v in c) + (255,)
        d.polygon([(x + 30, 110), (x + 94, 110), (x + 104, 400), (x + 20, 400)], fill=dk)
        for k, dy in enumerate((425, 455, 490)):
            d.ellipse([x + 40 + k * 20, dy, x + 52 + k * 20, dy + 18], fill=(80, 150, 220, 255))
    else:
        d.polygon([(x + 12, 110), (x + 112, 110), (x + 118, 330), (x + 6, 330)], fill=c + (255,))
        d.line([(x + 14, 300), (x + 116, 300)], fill=(255, 255, 255, 200), width=5)
    d.ellipse([x + 36, 516, x + 88, 568], fill=(255, 255, 255, 255))
    d.text((x + 62, 542), str(i + 1), font=S.F("Bold", 32), fill=(40, 70, 90, 255), anchor="mm")
im.save(f"{OUT}/towel.png"); print("ok")
