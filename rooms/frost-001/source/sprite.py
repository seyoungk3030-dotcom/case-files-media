"""FROST 001 sprite: winter morning parking lot, 5 cars. Cars parked overnight have frosted white windshields; car 3's is clear -> it just arrived (warm car, no time to frost)."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
random.seed(5)
W, H = 900, 600; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(60, 64, 74, 255))
d.text((W // 2, 44), "영하 5도, 아침 8시 회사 주차장", font=S.F("Bold", 36), fill=(200, 230, 255, 255), anchor="mm")
cols = [(200, 60, 60, 255), (60, 150, 100, 255), (40, 40, 48, 255), (70, 120, 200, 255), (150, 150, 160, 255)]
pos = [(40, 100), (330, 100), (620, 100), (180, 350), (470, 350)]
for i, ((x, y), c) in enumerate(zip(pos, cols)):
    w, h = 240, 200
    d.line([(x - 10, y - 10), (x - 10, y + h + 10)], fill=(240, 240, 240, 200), width=4)
    d.rounded_rectangle([x, y + 60, x + w, y + h - 10], 30, fill=c)
    d.polygon([(x + 40, y + 62), (x + 70, y + 10), (x + w - 70, y + 10), (x + w - 40, y + 62)], fill=c)
    ws = [(x + 50, y + 60), (x + 76, y + 20), (x + w - 76, y + 20), (x + w - 50, y + 60)]
    if i == 2:
        d.polygon(ws, fill=(60, 110, 160, 255))
        d.line([(x + 90, y + 52), (x + 110, y + 28)], fill=(200, 230, 255, 255), width=5)
    else:
        d.polygon(ws, fill=(236, 242, 248, 255))
        for _ in range(14):
            px = random.randint(x + 70, x + w - 70); py = random.randint(y + 26, y + 56)
            d.line([(px, py), (px + 8, py - 6)], fill=(200, 212, 225, 255), width=2)
    d.ellipse([x + 20, y + 100, x + 60, y + 125], fill=(255, 240, 180, 255)); d.ellipse([x + w - 60, y + 100, x + w - 20, y + 125], fill=(255, 240, 180, 255))
    d.ellipse([x + w // 2 - 26, y + h + 2, x + w // 2 + 26, y + h + 54], fill=(240, 240, 245, 255))
    d.text((x + w // 2, y + h + 28), str(i + 1), font=S.F("Bold", 34), fill=(30, 32, 40, 255), anchor="mm")
im.save(f"{OUT}/cars.png"); print("ok")
