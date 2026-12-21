"""CHALK 003 sprite: chalk-line kitchen scale with a glass of water, a finger dipping into the water (not touching the glass)."""
import os
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (170, 220, 255, 255); Y = (255, 236, 140, 255)
im = Image.new("RGBA", (700, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([170, 340, 530, 420], 18, outline=C, width=9); d.rounded_rectangle([280, 360, 420, 400], 8, outline=Y, width=6)
d.text((350, 380), "500g", fill=Y, anchor="mm", font=__import__("PIL.ImageFont", fromlist=["x"]).truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../kit/fonts/P-Bold.otf"), 34))
d.line([(250, 140), (270, 335), (430, 335), (450, 140)], fill=C, width=9)
d.line([(262, 200), (438, 200)], fill=B, width=7)
for x in range(275, 430, 40): d.line([(x, 225), (x + 18, 225)], fill=B, width=4)
d.line([(340, 20), (340, 250)], fill=Y, width=16); d.ellipse([326, 240, 354, 266], outline=Y, width=6)
d.line([(330, 20), (300, 0)], fill=Y, width=12)
im.save(f"{OUT}/scale.png"); print("ok")
