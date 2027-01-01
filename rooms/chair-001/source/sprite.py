"""CHAIR 001 sprite: 5 meeting-room chairs with soft cushions; chair 2's cushion still has a fresh dent (someone just stood up), others flat -> 2번."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 560; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(235, 228, 214, 255))
d.text((W // 2, 44), "회의실 의자 5개, 방석은 폭신한 메모리폼", font=S.F("Bold", 32), fill=(70, 60, 50, 255), anchor="mm")
cols = [(70, 110, 170, 255), (190, 80, 80, 255), (60, 140, 110, 255), (150, 110, 180, 255), (210, 150, 60, 255)]
for i, c in enumerate(cols):
    x = 40 + i * 168
    dk = tuple(int(v * 0.7) for v in c[:3]) + (255,)
    d.rounded_rectangle([x + 20, 90, x + 130, 260], 20, fill=c)  # backrest
    d.rounded_rectangle([x, 270, x + 150, 340], 24, fill=c)  # seat
    if i == 1:
        d.ellipse([x + 22, 280, x + 72, 318], fill=dk); d.ellipse([x + 78, 280, x + 128, 318], fill=dk)
    d.rectangle([x + 68, 340, x + 82, 420], fill=(90, 90, 95, 255))
    for dx in (-50, 0, 50):
        d.line([(x + 75, 420), (x + 75 + dx, 445)], fill=(90, 90, 95, 255), width=8)
    d.ellipse([x + 49, 470, x + 101, 522], fill=(255, 255, 255, 255))
    d.text((x + 75, 496), str(i + 1), font=S.F("Bold", 32), fill=(70, 60, 50, 255), anchor="mm")
im.save(f"{OUT}/chair.png"); print("ok")
