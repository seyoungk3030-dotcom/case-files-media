"""LOGIC 014 sprite: vending machine change tray holds 300원 (three 100원 coins). A paid 1000 for 700 (300 change), B 500 for 500 (0), C 1000 for 600 (400) -> A."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 48), "자판기에 두고 간 거스름돈!", font=S.F("Bold", 44), fill=(255, 100, 100, 255), anchor="mm")
d.rounded_rectangle([60, 95, 400, 420], 22, fill=(200, 40, 50, 255))
d.rounded_rectangle([85, 120, 375, 300], 12, fill=(220, 235, 250, 255))
for r in range(2):
    for c in range(4):
        x = 105 + c * 68; y = 140 + r * 80
        d.rounded_rectangle([x, y, x + 46, y + 60], 8, fill=[(90, 160, 230, 255), (250, 200, 60, 255), (120, 200, 120, 255), (240, 120, 60, 255)][c])
d.rounded_rectangle([140, 330, 320, 400], 12, fill=(40, 40, 48, 255))
d.text((230, 365), "거스름돈", font=S.F("Bold", 24), fill=(200, 200, 210, 255), anchor="mm")
d.rounded_rectangle([470, 120, 820, 400], 22, fill=(245, 247, 252, 255))
d.text((645, 160), "반환구 확대", font=S.F("Bold", 30), fill=(30, 34, 48, 255), anchor="mm")
for k in range(3):
    cx = 545 + k * 100
    d.ellipse([cx - 42, 220, cx + 42, 304], fill=(200, 200, 205, 255), outline=(120, 120, 130, 255), width=5)
    d.text((cx, 262), "100", font=S.F("Bold", 28), fill=(70, 70, 80, 255), anchor="mm")
d.text((645, 355), "= 300원", font=S.F("Bold", 40), fill=(220, 40, 40, 255), anchor="mm")
rows = [("A", "천 원 넣고 700원 커피"), ("B", "500원 넣고 500원 생수"), ("C", "천 원 넣고 600원 주스")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 40), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/vend.png"); print("ok")
