"""LOGIC 019 sprite: microwave stopped mid-run showing 0:45 left; A 30s (impossible, <0:45), B 3분 (ran 2:15, food would be hot), C 1분 (ran 0:15, food still cold) -> C."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "누가 전자레인지를 돌리다 말고 갔다!", font=S.F("Bold", 40), fill=(255, 100, 100, 255), anchor="mm")
d.rounded_rectangle([120, 100, 740, 400], 24, fill=(235, 236, 240, 255))
d.rounded_rectangle([150, 130, 560, 370], 16, fill=(40, 44, 56, 255)); d.ellipse([280, 220, 430, 300], fill=(120, 90, 60, 255))
d.rounded_rectangle([590, 140, 715, 210], 10, fill=(10, 20, 14, 255)); d.text((652, 175), "0:45", font=S.F("Bold", 44), fill=(80, 255, 120, 255), anchor="mm")
d.text((652, 250), "남은 시간", font=S.F("Bold", 26), fill=(60, 60, 70, 255), anchor="mm")
d.text((652, 320), "도시락은", font=S.F("Bold", 26), fill=(40, 90, 200, 255), anchor="mm"); d.text((652, 355), "아직 차갑다", font=S.F("Bold", 26), fill=(40, 90, 200, 255), anchor="mm")
rows = [("A", "전 30초만 돌려요"), ("B", "전 3분 맞췄어요"), ("C", "전 1분 맞췄어요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 40), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/micro.png"); print("ok")
