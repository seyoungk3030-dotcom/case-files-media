"""CHALK 012 sprite: fresh bungeoppang - crust vs red-bean filling right off the grill. Filling stays hotter (wet sugary paste holds far more heat, crust is thin and dry and loses heat fast)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); Y = (255, 236, 140, 255); B = (170, 220, 255, 255); R = (255, 160, 160, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 34)
im = Image.new("RGBA", (760, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
# fish body outline
d.ellipse([140, 130, 520, 330], outline=C, width=9)
d.polygon([(520, 230), (640, 150), (640, 310)], outline=C, width=9)
d.ellipse([190, 190, 214, 214], fill=C)
for x in range(300, 480, 40):
    d.arc([x, 160, x + 60, 300], 300, 60, fill=C, width=5)
# bitten corner showing filling
d.pieslice([360, 200, 470, 300], 0, 360, fill=(150, 60, 60, 255))
d.ellipse([360, 200, 470, 300], outline=C, width=6)
d.text((415, 375), "속 팥", fill=R, anchor="mm", font=F)
d.line([(415, 300), (415, 350)], fill=R, width=4)
d.text((180, 375), "겉 반죽", fill=Y, anchor="mm", font=F)
d.line([(180, 330), (180, 350)], fill=Y, width=4)
for x0 in (250, 330, 410):
    for j in range(2):
        y = 118 - j * 26
        d.line([(x0, y), (x0 + (8 if j % 2 else -8), y - 22)], fill=C, width=5)
d.text((380, 26), "방금 나온 붕어빵 한 마리", fill=Y, anchor="mm", font=F)
im.save(f"{OUT}/fish.png"); print("ok")
