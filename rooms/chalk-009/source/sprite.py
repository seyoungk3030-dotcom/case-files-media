"""CHALK 009 sprite: flat A4 sheet vs crumpled A4 ball dropped from the same height (same mass). Crumpled lands first (air resistance)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); Y = (255, 236, 140, 255); B = (170, 220, 255, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 36)
im = Image.new("RGBA", (760, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.polygon([(110, 70), (290, 60), (300, 90), (120, 100)], outline=C, width=7)
d.text((205, 150), "그대로 A4", fill=Y, anchor="mm", font=F)
pts = [(570, 40), (610, 55), (625, 95), (600, 130), (560, 135), (530, 105), (535, 60)]
d.polygon(pts, outline=C, width=7); d.line([(545, 70), (600, 110)], fill=C, width=4); d.line([(590, 60), (560, 120)], fill=C, width=4)
d.text((580, 170), "꽉 구긴 A4", fill=B, anchor="mm", font=F)
for x in (205, 580):
    for y in range(200, 360, 30): d.line([(x, y), (x, y + 14)], fill=C, width=5)
    d.polygon([(x - 14, 360), (x + 14, 360), (x, 384)], fill=C)
d.line([(40, 405), (720, 405)], fill=C, width=8)
im.save(f"{OUT}/paper.png"); print("ok")
