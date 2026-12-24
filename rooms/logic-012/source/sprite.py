"""LOGIC 012 sprite: three identical mugs of the same coffee left on desks A/B/C. Steam: A thick, B thin, C none -> C made coffee first."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 300], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 70), "탕비실 커피 3잔, 주인들은 회의 중", font=S.F("Bold", 42), fill=(255, 236, 140, 255), anchor="mm")
d.text((W // 2, 140), "같은 머그 · 같은 커피 · 같은 양", font=S.F("Bold", 36), fill=(255, 255, 255, 255), anchor="mm")
d.text((W // 2, 220), "가장 먼저 커피를 탄 사람은?", font=S.F("Bold", 44), fill=(255, 110, 110, 255), anchor="mm")
d.rounded_rectangle([0, 320, W, 760], 28, fill=(245, 240, 230, 255))
d.rectangle([0, 640, W, 700], fill=(170, 130, 95, 255))
steam = {"A": 3, "B": 1, "C": 0}
for i, lab in enumerate("ABC"):
    cx = 150 + i * 280; top = 520
    d.rounded_rectangle([cx - 75, top, cx + 75, 640], 16, fill=(255, 255, 255, 255), outline=(60, 60, 70, 255), width=5)
    d.arc([cx + 50, top + 25, cx + 115, top + 95], 270, 90, fill=(60, 60, 70, 255), width=9)
    d.ellipse([cx - 68, top - 10, cx + 68, top + 16], fill=(110, 70, 40, 255))
    for k in range(steam[lab]):
        x0 = cx - 40 + k * 40
        for j in range(5):
            y = top - 30 - j * 26; dx = 10 if j % 2 else -10
            d.line([(x0, y), (x0 + dx, y - 26)], fill=(150, 150, 165, 255), width=7)
    d.ellipse([cx - 36, 690, cx + 36, 752], fill=(90, 120, 200, 255))
    d.text((cx, 721), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/mugs.png"); print("ok")
