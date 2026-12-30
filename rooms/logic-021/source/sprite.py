"""LOGIC 021 sprite: 김 대리 lies only on Mondays. Today he says '어제 저는 거짓말을 했어요' and '내일도 저는 진실만 말해요'. Only Tuesday fits (brute force over 7 days)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 470], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 52), "월요일에만 거짓말하는 김 대리", font=S.F("Bold", 44), fill=(255, 100, 100, 255), anchor="mm")
days = ["월", "화", "수", "목", "금"]
for i, dn in enumerate(days):
    x = 70 + i * 150
    d.rounded_rectangle([x, 110, x + 120, 250], 16, fill=(245, 247, 252, 255))
    d.rectangle([x, 110, x + 120, 145], fill=(220, 60, 70, 255) if dn == "월" else (90, 120, 200, 255))
    d.text((x + 60, 200), dn, font=S.F("Bold", 54), fill=(30, 34, 48, 255), anchor="mm")
    d.text((x + 60, 285), "거짓말" if dn == "월" else "진실", font=S.F("Bold", 30), fill=(255, 120, 120, 255) if dn == "월" else (150, 230, 170, 255), anchor="mm")
d.text((W // 2, 360), "주말에도 진실만 말해요", font=S.F("Bold", 32), fill=(255, 236, 140, 255), anchor="mm")
d.text((W // 2, 420), "오늘 김 대리가 한 말 두 개", font=S.F("Bold", 32), fill=(255, 255, 255, 255), anchor="mm")
rows = ["어제 저는 거짓말을 했어요", "내일도 저는 진실만 말해요"]
y = 490
for i, s in enumerate(rows):
    d.rounded_rectangle([0, y, W, y + 110], 22, fill=(245, 247, 252, 255))
    d.text((W // 2, y + 55), f"“{s}”", font=S.F("Bold", 42), fill=(30, 34, 48, 255), anchor="mm"); y += 125
im.save(f"{OUT}/monday.png"); print("ok")
