"""TANG 001 sprite: 3 rows x 7 tangerines; one in row 2 (6th) is a 한라봉 with the bump on top -> answer row 2. Crowd odd-one-out (ref @oongr_2 5 s bread grid)."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
random.seed(8)
W, H = 900, 560; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(250, 240, 220, 255))
OR = (250, 140, 30, 255); DK = (225, 110, 20, 255); LF = (60, 150, 70, 255)
for r in range(3):
    y = 110 + r * 165
    d.rounded_rectangle([12, y - 30, 82, y + 30], 14, fill=(90, 120, 200, 255))
    d.text((47, y), f"{r+1}줄", font=S.F("Bold", 28), fill=(255, 255, 255, 255), anchor="mm")
    for c in range(7):
        x = 150 + c * 108 + (random.randint(-6, 6)); yy = y + random.randint(-6, 6)
        d.ellipse([x - 46, yy - 40, x + 46, yy + 44], fill=OR)
        d.ellipse([x - 30, yy - 26, x - 8, yy - 10], fill=(255, 190, 110, 255))
        if r == 1 and c == 5:
            d.ellipse([x - 20, yy - 64, x + 20, yy - 30], fill=OR)
            d.ellipse([x - 6, yy - 70, x + 6, yy - 60], fill=(110, 90, 40, 255))
        else:
            d.ellipse([x - 5, yy - 46, x + 5, yy - 36], fill=(110, 90, 40, 255))
            d.polygon([(x + 2, yy - 42), (x + 26, yy - 58), (x + 14, yy - 36)], fill=LF)
im.save(f"{OUT}/tang.png"); print("ok")
