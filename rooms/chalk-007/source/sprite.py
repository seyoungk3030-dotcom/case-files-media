"""CHALK 007 sprite: paper cup full of water held over a camping-stove flame."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (170, 220, 255, 255); Y = (255, 236, 140, 255); O = (255, 160, 90, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 32)
im = Image.new("RGBA", (700, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
# paper cup
d.line([(240, 40), (275, 250), (425, 250), (460, 40)], fill=C, width=9); d.line([(232, 40), (468, 40)], fill=C, width=9)
d.line([(250, 80), (450, 80)], fill=B, width=7)
for x in range(268, 432, 36): d.line([(x, 110), (x + 14, 110)], fill=B, width=4)
d.text((350, 170), "물", fill=B, anchor="mm", font=F)
# flame
d.polygon([(350, 262), (310, 340), (330, 380), (370, 380), (390, 340)], outline=O, width=7)
d.polygon([(350, 300), (335, 350), (350, 372), (365, 350)], outline=Y, width=5)
# stove
d.rectangle([250, 390, 450, 440], outline=C, width=8); d.line([(300, 380), (300, 390)], fill=C, width=6); d.line([(400, 380), (400, 390)], fill=C, width=6)
d.text((560, 120), "종이컵", fill=Y, anchor="mm", font=F)
im.save(f"{OUT}/cup.png"); print("ok")
