"""SPILL 001 sprite: coffee spilled on the copier; A holds an empty cup with a drip down its side, B a lidded full cup, C a full mug with tea tag. -> A."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 640; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(232, 236, 242, 255))
CO = (110, 70, 40, 255)
d.rounded_rectangle([300, 40, 600, 200], 16, fill=(200, 204, 212, 255), outline=(120, 125, 135, 255), width=5)
d.rectangle([330, 60, 570, 90], fill=(70, 75, 90, 255))
d.ellipse([360, 120, 520, 175], fill=CO); d.ellipse([500, 150, 540, 180], fill=CO); d.ellipse([340, 165, 370, 185], fill=CO)
d.text((450, 228), "복사기에 커피를 쏟고 도망간 사람은?", font=S.F("Bold", 32), fill=(200, 40, 40, 255), anchor="mm")
for i, lab in enumerate("ABC"):
    cx = 160 + i * 290
    d.ellipse([cx - 45, 280, cx + 45, 370], fill=(255, 220, 190, 255))
    d.rounded_rectangle([cx - 75, 375, cx + 75, 560], 30, fill=[(90, 120, 200, 255), (90, 170, 120, 255), (200, 120, 90, 255)][i])
    x0 = cx + 40
    if lab == "A":
        d.polygon([(x0, 420), (x0 + 60, 420), (x0 + 52, 510), (x0 + 8, 510)], fill=(250, 250, 250, 255), outline=(90, 90, 100, 255))
        d.line([(x0 + 20, 422), (x0 + 16, 500)], fill=CO, width=6); d.ellipse([x0 + 10, 498, x0 + 24, 514], fill=CO)
    elif lab == "B":
        d.polygon([(x0, 420), (x0 + 60, 420), (x0 + 52, 510), (x0 + 8, 510)], fill=(250, 250, 250, 255), outline=(90, 90, 100, 255))
        d.rectangle([x0 - 4, 410, x0 + 64, 424], fill=(40, 40, 48, 255))
    else:
        d.rounded_rectangle([x0, 425, x0 + 60, 510], 8, fill=(255, 255, 255, 255), outline=(90, 90, 100, 255), width=3)
        d.ellipse([x0 + 4, 420, x0 + 56, 436], fill=(190, 140, 60, 255)); d.line([(x0 + 50, 425), (x0 + 72, 470)], fill=(120, 120, 120, 255), width=3)
        d.rectangle([x0 + 66, 468, x0 + 82, 486], fill=(240, 200, 60, 255))
    d.ellipse([cx - 32, 575, cx + 32, 635], fill=(40, 50, 80, 255)); d.text((cx, 605), lab, font=S.F("Bold", 36), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/spill.png"); print("ok")
