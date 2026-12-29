"""MIX 001 sprite: last coffee-mix stick in the pantry bin; A drinks light-brown mix coffee, B black americano, C green tea -> A."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 640; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(240, 234, 222, 255))
d.text((W // 2, 46), "마지막 커피믹스를 몰래 먹은 사람은?", font=S.F("Bold", 36), fill=(200, 40, 40, 255), anchor="mm")
d.rounded_rectangle([360, 90, 540, 120], 8, fill=(240, 200, 60, 255)); d.text((450, 105), "커피믹스 0개", font=S.F("Bold", 22), fill=(80, 50, 20, 255), anchor="mm")
d.polygon([(390, 140), (510, 140), (495, 240), (405, 240)], fill=(160, 165, 175, 255)); d.rectangle([425, 120, 445, 160], fill=(240, 200, 60, 255))
drinks = [(200, 150, 100), (40, 25, 15), (150, 190, 90)]
for i, lab in enumerate("ABC"):
    cx = 160 + i * 290
    d.ellipse([cx - 45, 280, cx + 45, 370], fill=(255, 220, 190, 255))
    d.rounded_rectangle([cx - 75, 375, cx + 75, 560], 30, fill=[(90, 120, 200, 255), (90, 170, 120, 255), (200, 120, 90, 255)][i])
    x0 = cx + 40
    d.rounded_rectangle([x0, 425, x0 + 64, 510], 8, fill=(255, 255, 255, 255), outline=(90, 90, 100, 255), width=3)
    d.ellipse([x0 + 4, 418, x0 + 60, 438], fill=drinks[i] + (255,))
    d.arc([x0 + 52, 440, x0 + 84, 490], 270, 90, fill=(90, 90, 100, 255), width=5)
    d.ellipse([cx - 32, 575, cx + 32, 635], fill=(40, 50, 80, 255)); d.text((cx, 605), lab, font=S.F("Bold", 36), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/mix.png"); print("ok")
