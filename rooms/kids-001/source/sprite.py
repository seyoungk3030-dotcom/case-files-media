"""KIDS 001 sprite: the digit-holes puzzle table (8809=6 ... 2581=?), PIL only."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
rows = [("8809", "6"), ("7111", "0"), ("6666", "4"), ("9312", "1"), ("0000", "4"), ("7662", "2"), ("2581", "?")]
im = Image.new("RGBA", (900, 2 * 0 + 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = S.F("Bold", 66)
d.rounded_rectangle([0, 0, 900, 600], 40, fill=(250, 246, 232, 255))
for i, (a, b) in enumerate(rows[:6]):
    c, r = i % 2, i // 2; x, y = 60 + c * 430, 70 + r * 120
    d.text((x, y), f"{a} = {b}", font=f, fill=(30, 40, 60), anchor="lm")
d.line([(60, 420), (840, 420)], fill=(200, 190, 160), width=4)
d.text((450, 505), "2581 = ?", font=S.F("Bold", 96), fill=(220, 70, 60), anchor="mm")
im.save(f"{OUT}/kids.png"); print("ok")
