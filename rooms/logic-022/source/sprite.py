"""LOGIC 022 sprite: photo of the office tree, top = north. Long shadow points west -> sun low in the east -> morning. A 아침 9시 true; B 12시 (shadow would be short, pointing north); C 오후 5시 (shadow would point east)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 46), "회사 앞 사진, 언제 찍었을까?", font=S.F("Bold", 40), fill=(255, 100, 100, 255), anchor="mm")
d.rounded_rectangle([60, 90, 600, 400], 14, fill=(150, 200, 120, 255))
# tree at x=470, shadow long to the west (left)
d.polygon([(470, 300), (470, 270), (120, 262), (120, 300)], fill=(70, 100, 60, 255))
d.ellipse([90, 245, 200, 315], fill=(70, 100, 60, 255))
d.rectangle([460, 190, 482, 300], fill=(110, 70, 40, 255))
d.ellipse([410, 110, 532, 215], fill=(40, 130, 60, 255))
# compass
cx, cy = 720, 230
d.ellipse([cx - 95, cy - 95, cx + 95, cy + 95], outline=(255, 255, 255, 255), width=4)
d.polygon([(cx, cy - 80), (cx - 14, cy), (cx + 14, cy)], fill=(255, 90, 90, 255))
d.polygon([(cx, cy + 80), (cx - 14, cy), (cx + 14, cy)], fill=(220, 220, 230, 255))
for t, (dx, dy) in [("북", (0, -122)), ("남", (0, 122)), ("동", (122, 0)), ("서", (-122, 0))]:
    d.text((cx + dx, cy + dy), t, font=S.F("Bold", 30), fill=(255, 236, 140, 255), anchor="mm")
d.text((330, 372), "그림자가 길게 서쪽으로", font=S.F("Bold", 28), fill=(30, 40, 30, 255), anchor="mm")
rows = [("A", "아침 9시에 찍었어요"), ("B", "점심 12시에 찍었어요"), ("C", "오후 5시에 찍었어요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 40), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/shadow.png"); print("ok")
