"""NOTE 001 sprite: monitor edge with 5 sticky notes; 4 old ones curl up at the bottom, note 4 lies flat (stuck this morning)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 600; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(30, 32, 40, 255))
d.rounded_rectangle([30, 30, W - 30, H - 30], 16, fill=(40, 70, 130, 255))
cols = [(255, 235, 110, 255), (255, 170, 200, 255), (150, 220, 160, 255), (255, 200, 120, 255), (160, 200, 255, 255)]
pos = [(70, 70), (400, 60), (690, 80), (180, 320), (540, 320)]
memo = ["회의 3시", "택배", "보고서", "점심 약속", "전화하기"]
flat = 3
for i, ((x, y), c) in enumerate(zip(pos, cols)):
    s = 190
    if i == flat:
        d.rectangle([x, y, x + s, y + s], fill=c)
    else:
        cut = 70
        d.polygon([(x, y), (x + s, y), (x + s, y + s - cut), (x, y + s - cut - 10)], fill=c)
        lc = tuple(max(0, v - 45) for v in c[:3]) + (255,)
        d.polygon([(x, y + s - cut - 10), (x + s, y + s - cut), (x + s - 12, y + s - cut + 38), (x + 10, y + s - cut + 26)], fill=lc)
        d.line([(x + 10, y + s - cut + 30), (x + s - 12, y + s - cut + 42)], fill=(20, 20, 30, 120), width=6)
    d.text((x + s // 2, y + 60), memo[i], font=S.F("Bold", 30), fill=(40, 40, 50, 255), anchor="mm")
    d.ellipse([x + s // 2 - 24, y - 26, x + s // 2 + 24, y + 22], fill=(240, 240, 245, 255))
    d.text((x + s // 2, y - 2), str(i + 1), font=S.F("Bold", 30), fill=(30, 32, 40, 255), anchor="mm")
im.save(f"{OUT}/notes.png"); print("ok")
