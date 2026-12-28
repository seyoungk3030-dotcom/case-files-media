"""CHALK 011 sprite: hot tteokguk - same soup in a deep bowl vs poured into a wide plate. Wide plate cools fastest (surface area + evaporation)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); Y = (255, 236, 140, 255); B = (170, 220, 255, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 34)
im = Image.new("RGBA", (760, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.arc([60, 120, 320, 340], 0, 180, fill=C, width=9); d.line([(60, 230), (320, 230)], fill=C, width=7)
d.text((190, 370), "깊은 그릇 그대로", fill=Y, anchor="mm", font=F)
d.arc([430, 200, 730, 300], 0, 180, fill=C, width=9); d.line([(430, 250), (730, 250)], fill=C, width=7)
d.text((580, 370), "넓은 접시에 옮기기", fill=B, anchor="mm", font=F)
for x0 in (130, 190, 250, 500, 580, 660):
    for j in range(3):
        y = 190 - j * 30 if x0 < 400 else 220 - j * 30
        d.line([(x0, y), (x0 + (8 if j % 2 else -8), y - 24)], fill=C, width=5)
d.text((380, 40), "똑같이 뜨거운 떡국 한 그릇", fill=Y, anchor="mm", font=F)
im.save(f"{OUT}/soup.png"); print("ok")
