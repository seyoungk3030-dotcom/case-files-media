"""CHALK 010 sprite: two glasses stuck nested. Fix: cold water inside the inner glass, warm water around the outer glass."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); Y = (255, 236, 140, 255); R = (255, 140, 120, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 36)
im = Image.new("RGBA", (700, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.line([(220, 120), (250, 400), (450, 400), (480, 120)], fill=C, width=9)
d.line([(240, 60), (268, 360), (432, 360), (460, 60)], fill=Y, width=9)
d.text((350, 30), "안쪽 컵", fill=Y, anchor="mm", font=F)
d.text((570, 300), "바깥 컵", fill=C, anchor="mm", font=F)
d.text((350, 220), "꽉 끼었다!", fill=R, anchor="mm", font=F)
for x in (175, 525):
    d.line([(x - 20, 180), (x + 20, 200)], fill=R, width=6); d.line([(x + 20, 180), (x - 20, 200)], fill=R, width=6)
im.save(f"{OUT}/glass.png"); print("ok")
