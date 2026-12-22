"""CHALK 004 sprite: chalk-line cup of juice, two straws in one mouth: one straw in the juice, one outside the cup in the air."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (255, 190, 120, 255); Y = (255, 236, 140, 255); P = (255, 160, 190, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 30)
im = Image.new("RGBA", (700, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
# cup
d.line([(170, 200), (195, 440), (375, 440), (400, 200)], fill=C, width=9)
d.line([(180, 260), (390, 260)], fill=B, width=7)
for x in range(200, 370, 38): d.line([(x, 290), (x + 16, 290)], fill=B, width=4)
# mouth (lips) top right
d.ellipse([430, 20, 560, 80], outline=P, width=8); d.line([(440, 50), (550, 50)], fill=P, width=5)
# straw 1: into the juice
d.line([(470, 58), (300, 400)], fill=Y, width=14)
# straw 2: outside the cup, open end in the air
d.line([(510, 62), (600, 330)], fill=C, width=14)
d.text((600, 370), "컵 밖", fill=C, anchor="mm", font=F)
d.text((285, 420), "주스", fill=B, anchor="mm", font=F)
im.save(f"{OUT}/straws.png"); print("ok")
