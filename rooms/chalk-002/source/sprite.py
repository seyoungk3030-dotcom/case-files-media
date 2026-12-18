"""CHALK 002 sprite: chalk-line ice cube on a plate, '?' wrap around it."""
import os
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (170, 220, 255, 255)
im = Image.new("RGBA", (700, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
f = [(250, 140), (430, 140), (430, 320), (250, 320)]; t = [(250, 140), (320, 80), (500, 80), (430, 140)]; s = [(430, 140), (500, 80), (500, 260), (430, 320)]
for poly in (f, t, s): d.line(poly + [poly[0]], fill=B, width=10, joint="curve")
d.line([(280, 170), (330, 170)], fill=C, width=8); d.line([(280, 195), (305, 195)], fill=C, width=8)
d.ellipse([140, 330, 610, 400], outline=C, width=9)
for k, (x, y) in enumerate([(120, 150), (580, 150)]):
    d.arc([x - 60, y - 60, x + 60, y + 60], 200 if k == 0 else -20, 340 if k == 0 else 160, fill=(255, 236, 140, 255), width=9)
im.save(f"{OUT}/ice.png"); print("ok")
