"""TONER 001 sprite: printer jammed and someone fixed it; toner powder leaves black smudges. Three people's hands: A has black toner smudges on fingertips -> A fixed it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 620; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(46, 56, 84, 255))
d.text((W // 2, 44), "걸린 종이를 누가 몰래 빼 줬을까?", font=S.F("Bold", 36), fill=(255, 236, 160, 255), anchor="mm")
# printer with open toner door and black powder
d.rounded_rectangle([300, 90, 600, 250], 18, fill=(225, 228, 235, 255))
d.rectangle([330, 110, 570, 140], fill=(180, 185, 195, 255))
d.rounded_rectangle([340, 170, 560, 235], 8, fill=(40, 40, 46, 255))
d.text((450, 202), "토너", font=S.F("Bold", 30), fill=(230, 230, 230, 255), anchor="mm")
for (x, y) in [(360, 255), (410, 262), (470, 258), (520, 266)]:
    d.ellipse([x, y, x + 22, y + 12], fill=(30, 30, 34, 255))
SK = (250, 214, 180, 255)
def hand(cx, dirty):
    d.rounded_rectangle([cx - 60, 380, cx + 60, 480], 30, fill=SK)
    for k in range(4):
        fx = cx - 52 + k * 32
        d.rounded_rectangle([fx, 320, fx + 26, 400], 13, fill=SK)
        if dirty: d.ellipse([fx + 2, 322, fx + 24, 346], fill=(35, 35, 40, 255))
    d.rounded_rectangle([cx + 50, 400, cx + 90, 430], 14, fill=SK)
    if dirty: d.ellipse([cx + 62, 402, cx + 88, 426], fill=(35, 35, 40, 255))
for i, (lab, dirty) in enumerate([("A", True), ("B", False), ("C", False)]):
    cx = 170 + i * 280
    hand(cx, dirty)
    d.ellipse([cx - 32, 510, cx + 32, 574], fill=(90, 120, 200, 255))
    d.text((cx, 542), lab, font=S.F("Bold", 40), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/toner.png"); print("ok")
