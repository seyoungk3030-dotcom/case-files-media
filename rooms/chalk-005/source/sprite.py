"""CHALK 005 sprite: chalk-line 1.5L bottle held upside down over a sink, water inside, question mark."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (170, 220, 255, 255); Y = (255, 236, 140, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 34)
im = Image.new("RGBA", (700, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
# upside-down bottle: body top, neck pointing down
d.rounded_rectangle([270, 10, 430, 250], 30, outline=C, width=9)
d.line([(270, 230), (325, 300), (325, 345)], fill=C, width=9); d.line([(430, 230), (375, 300), (375, 345)], fill=C, width=9)
d.line([(318, 345), (382, 345)], fill=C, width=9)
for y in range(40, 240, 34): d.line([(292, y), (408, y)], fill=B, width=4)
d.text((350, 130), "1.5L", fill=Y, anchor="mm", font=F)
# sink
d.line([(150, 380), (190, 450), (510, 450), (550, 380)], fill=C, width=9)
d.line([(130, 380), (570, 380)], fill=C, width=9)
# stopwatch
d.ellipse([520, 60, 640, 180], outline=Y, width=8); d.line([(580, 120), (580, 82)], fill=Y, width=7); d.line([(580, 120), (608, 132)], fill=Y, width=7)
d.line([(565, 52), (595, 52)], fill=Y, width=8)
im.save(f"{OUT}/bottle.png"); print("ok")
