"""BOX 001 sprite: four same parcels in a row, each with a 6-pack of water on top; box 3 is crushed under it -> the empty one."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 560; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(225, 230, 238, 255)); d.rectangle([0, 450, W, 560], fill=(150, 150, 160, 255))
K = (196, 150, 100, 255); KD = (150, 110, 70, 255); T = (230, 215, 170, 255)
d.text((W // 2, 45), "생수 한 묶음씩 올려 둔 택배 4개", font=S.F("Bold", 38), fill=(30, 34, 48, 255), anchor="mm")
def water(x0, ybot):
    for k in range(3):
        bx = x0 + 12 + k * 52
        d.rounded_rectangle([bx, ybot - 120, bx + 44, ybot], 10, fill=(170, 215, 245, 255), outline=(90, 140, 190, 255), width=3)
        d.rectangle([bx + 14, ybot - 136, bx + 30, ybot - 120], fill=(60, 110, 200, 255))
    d.rectangle([x0 + 6, ybot - 70, x0 + 170, ybot - 40], fill=(60, 110, 200, 200))
for i in range(4):
    x0 = 25 + i * 218; x1 = x0 + 182; y1 = 450
    if i == 2:
        top = 300
        d.polygon([(x0, top - 16), (x0 + 40, top), (x1 - 40, top), (x1, top - 18), (x1 + 8, 380), (x1, y1), (x0, y1), (x0 - 8, 380)], fill=K, outline=KD)
        d.line([(x0 + 20, top + 30), (x0 + 60, y1 - 30)], fill=KD, width=5); d.line([(x1 - 25, top + 30), (x1 - 70, y1 - 40)], fill=KD, width=5)
        d.rectangle([(x0 + x1) // 2 - 16, top, (x0 + x1) // 2 + 16, y1], fill=T)
        water(x0 + 4, top + 4)
    else:
        top = 250
        d.rectangle([x0, top, x1, y1], fill=K, outline=KD, width=4); d.rectangle([(x0 + x1) // 2 - 16, top, (x0 + x1) // 2 + 16, y1], fill=T)
        water(x0 + 4, top)
    d.ellipse([x0 + 66, 470, x0 + 116, 520], fill=(40, 50, 80, 255)); d.text((x0 + 91, 495), str(i + 1), font=S.F("Bold", 30), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/boxes.png"); print("ok")
