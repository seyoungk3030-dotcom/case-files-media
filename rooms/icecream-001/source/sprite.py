"""ICECREAM 001 sprite: 5 ice-cream bars in a freezer; bar 4 melted and refroze: slumped shape, puddle frozen at the bottom, frost crystals -> answer 4번."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
random.seed(4)
W, H = 900, 600; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(190, 220, 240, 255))
d.text((W // 2, 46), "회사 냉동실 아이스크림 5개", font=S.F("Bold", 36), fill=(30, 60, 100, 255), anchor="mm")
cols = [(250, 200, 220, 255), (150, 100, 70, 255), (250, 240, 200, 255), (170, 220, 150, 255), (255, 210, 120, 255)]
for i, c in enumerate(cols):
    x = 60 + i * 165
    d.rectangle([x + 58, 400, x + 82, 470], fill=(220, 190, 140, 255))
    if i == 3:
        d.ellipse([x - 5, 380, x + 145, 420], fill=c)
        d.polygon([(x + 20, 395), (x + 30, 240), (x + 70, 215), (x + 120, 250), (x + 125, 395)], fill=c)
        for _ in range(16):
            px = random.randint(x + 20, x + 120); py = random.randint(230, 400)
            d.line([(px - 6, py), (px + 6, py)], fill=(255, 255, 255, 255), width=3); d.line([(px, py - 6), (px, py + 6)], fill=(255, 255, 255, 255), width=3)
    else:
        d.rounded_rectangle([x + 20, 160, x + 120, 400], 40, fill=c)
    d.ellipse([x + 44, 490, x + 96, 542], fill=(255, 255, 255, 255))
    d.text((x + 70, 516), str(i + 1), font=S.F("Bold", 32), fill=(30, 60, 100, 255), anchor="mm")
im.save(f"{OUT}/ice.png"); print("ok")
