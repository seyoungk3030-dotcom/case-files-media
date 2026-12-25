"""LOGIC 015 sprite: birthday cake, 4 long + 2 short = 42. A 24 (digits swapped), B 42, C 34 -> B."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 46), "깜짝 생일 케이크, 주인공은?", font=S.F("Bold", 42), fill=(255, 236, 140, 255), anchor="mm")
d.text((W - 150, 110), "긴 초 = 10살", font=S.F("Bold", 28), fill=(255, 255, 255, 255), anchor="mm")
d.text((W - 150, 150), "짧은 초 = 1살", font=S.F("Bold", 28), fill=(255, 255, 255, 255), anchor="mm")
d.ellipse([90, 370, 690, 420], fill=(235, 235, 240, 255))
d.rounded_rectangle([170, 250, 610, 390], 20, fill=(250, 220, 230, 255)); d.ellipse([170, 230, 610, 280], fill=(255, 240, 245, 255))
for k in range(5): d.ellipse([190 + k * 85, 268, 230 + k * 85, 300], fill=(230, 60, 80, 255))
def candle(x, ybase, h, col):
    d.rectangle([x - 9, ybase - h, x + 9, ybase], fill=col); d.polygon([(x, ybase - h - 34), (x - 10, ybase - h - 8), (x + 10, ybase - h - 8)], fill=(255, 190, 60, 255))
for x in (220, 300, 380, 460): candle(x, 255, 120, (120, 170, 255, 255))
for x in (530, 580): candle(x, 255, 55, (255, 170, 90, 255))
rows = [("A", "제 나이 스물넷이에요"), ("B", "전 마흔둘이요"), ("C", "저는 서른넷이에요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 40), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/cake.png"); print("ok")
