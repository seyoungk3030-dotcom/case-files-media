"""LIFT 001 sprite: elevator button panel 1-12; labels on 1 and 8 worn off (most pressed). Question excludes 1 -> 8."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 860, 700; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 30, fill=(150, 156, 166, 255))
d.rounded_rectangle([14, 14, W - 14, H - 14], 24, fill=(190, 196, 206, 255))
d.rounded_rectangle([250, 30, 610, 100], 12, fill=(20, 22, 30, 255))
d.text((430, 65), "▲  12", font=S.F("Bold", 44), fill=(255, 80, 80, 255), anchor="mm")
worn = {1: 70, 8: 60}
n = 12
for i in range(n):
    f = n - i; col = i % 3; row = i // 3
    cx = 200 + col * 230; cy = 180 + row * 130
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=(225, 228, 234, 255), outline=(110, 115, 125, 255), width=6)
    if f in worn:
        d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(242, 238, 225, 255))
        d.text((cx, cy), str(f), font=S.F("Bold", 50), fill=(205, 205, 205, 255), anchor="mm")
    else:
        d.text((cx, cy), str(f), font=S.F("Bold", 50), fill=(40, 44, 56, 255), anchor="mm")
im.save(f"{OUT}/panel.png"); print("ok")
