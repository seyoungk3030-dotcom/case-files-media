"""LOGIC 016 sprite: empty year-end dues envelope; A '우리 중 1명이 거짓말', B '2명이 거짓말', C '3명 다 거짓말'. Only B consistent."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "송년회 회비 봉투가 텅 비었다!", font=S.F("Bold", 42), fill=(255, 100, 100, 255), anchor="mm")
d.polygon([(250, 130), (610, 130), (610, 360), (250, 360)], fill=(245, 235, 210, 255))
d.polygon([(250, 130), (430, 250), (610, 130)], fill=(225, 210, 175, 255), outline=(170, 150, 110, 255))
d.text((430, 310), "송년회 회비", font=S.F("Bold", 38), fill=(180, 40, 40, 255), anchor="mm")
d.text((430, 400), "거짓말쟁이는 몇 명일까?", font=S.F("Bold", 32), fill=(255, 236, 140, 255), anchor="mm")
rows = [("A", "우리 중 1명이 거짓말해요"), ("B", "우리 중 2명이 거짓말해요"), ("C", "우리 3명 다 거짓말해요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 38), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/dues.png"); print("ok")
