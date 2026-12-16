"""LOGIC 005 sprite: three clue cards about a 4-person race (who finished first?)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
clues = ["A는 B보다 먼저 들어왔다", "C는 A보다 먼저 들어왔다", "D는 B보다 늦게 들어왔다"]
cols = [(255, 120, 110), (110, 200, 170), (120, 160, 255), (255, 200, 90)]
im = Image.new("RGBA", (900, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, L in enumerate("ABCD"):
    x = 90 + i * 240; d.rounded_rectangle([x - 70, 10, x + 70, 130], 20, fill=cols[i] + (255,)); d.text((x, 70), L, font=S.F("Black", 76), fill=(20, 24, 34), anchor="mm")
for k, c in enumerate(clues):
    y = 170 + k * 115; d.rounded_rectangle([20, y, 880, y + 95], 26, fill=(245, 247, 252, 255))
    d.text((70, y + 48), f"단서 {k + 1}", font=S.F("Bold", 36), fill=(230, 90, 80), anchor="lm"); d.text((230, y + 48), c, font=S.F("Bold", 46), fill=(16, 28, 44), anchor="lm")
im.save(f"{OUT}/race.png"); print("ok")
