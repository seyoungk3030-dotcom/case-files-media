"""MARKER 001 sprite: 5 whiteboard markers each drew a line; marker 1 was left uncapped overnight, its tip dried and the line is faint and broken -> answer 1번."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
random.seed(3)
W, H = 900, 600; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(120, 124, 132, 255))
d.rounded_rectangle([24, 24, W - 24, 400], 14, fill=(250, 250, 252, 255))
d.text((W // 2, 60), "아침에 마커 5개로 한 줄씩 그어 봤어요", font=S.F("Bold", 32), fill=(60, 60, 70, 255), anchor="mm")
cols = [(30, 30, 40), (210, 40, 50), (40, 90, 200), (30, 140, 70), (30, 30, 40)]
cols = [(40, 90, 200), (30, 30, 40), (210, 40, 50), (30, 140, 70), (120, 60, 170)]
for i, c in enumerate(cols):
    y = 110 + i * 58
    d.ellipse([50, y - 18, 86, y + 18], fill=(90, 120, 200, 255)); d.text((68, y), str(i + 1), font=S.F("Bold", 26), fill=(255, 255, 255, 255), anchor="mm")
    if i == 0:
        x = 110
        while x < 820:
            seg = random.randint(18, 50)
            col = c + (random.randint(60, 120),)
            d.line([(x, y + random.randint(-1, 1)), (x + seg, y + random.randint(-1, 1))], fill=col, width=random.randint(5, 9))
            x += seg + random.randint(6, 20)
    else:
        d.line([(110, y), (820, y)], fill=c + (255,), width=14)
for i, c in enumerate(cols):
    x = 110 + i * 150
    d.rounded_rectangle([x, 450, x + 110, 490], 12, fill=(245, 245, 245, 255))
    d.rounded_rectangle([x + 110, 456, x + 140, 484], 6, fill=c + (255,))
    d.text((x + 50, 530), f"{i+1}번", font=S.F("Bold", 28), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/marker.png"); print("ok")
