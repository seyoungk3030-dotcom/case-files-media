"""LOGIC 008 sprite: four people A-D with '?' cups + three clue cards (who drank the americano?)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
clues = ["A는 커피를 안 마신다", "B는 우유 들어간 음료만 마신다", "C는 녹차를 마셨다"]
drinks = ["아메리카노", "라떼", "녹차", "핫초코"]
im = Image.new("RGBA", (900, 660), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i in range(4):
    x = 120 + i * 220
    d.ellipse([x - 55, 10, x + 55, 120], fill=(120, 160, 255, 255)); d.text((x, 65), "ABCD"[i], font=S.F("Black", 60), fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle([x - 45, 140, x + 45, 220], 14, fill=(245, 247, 252, 255)); d.arc([x + 30, 155, x + 70, 200], -90, 90, fill=(245, 247, 252, 255), width=10)
    d.text((x, 180), "?", font=S.F("Black", 50), fill=(230, 90, 80), anchor="mm")
d.text((450, 262), " · ".join(drinks), font=S.F("Bold", 38), fill=(255, 210, 90), anchor="mm")
for k, c in enumerate(clues):
    y = 320 + k * 105; d.rounded_rectangle([20, y, 880, y + 88], 26, fill=(245, 247, 252, 255))
    d.text((70, y + 44), f"단서 {k + 1}", font=S.F("Bold", 36), fill=(230, 90, 80), anchor="lm"); d.text((230, y + 44), c, font=S.F("Bold", 42), fill=(16, 28, 44), anchor="lm")
im.save(f"{OUT}/cafe.png"); print("ok")
