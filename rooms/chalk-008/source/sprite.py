"""CHALK 008 sprite: two glasses, hot vs cold water, one ink drop each. Ink spreads faster in hot water."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (170, 220, 255, 255); R = (255, 140, 120, 255); I = (150, 170, 255, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 40)
im = Image.new("RGBA", (760, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k, (cx, lab, col) in enumerate(((190, "뜨거운 물", R), (570, "차가운 물", B))):
    d.line([(cx - 110, 60), (cx - 90, 330), (cx + 90, 330), (cx + 110, 60)], fill=C, width=9)
    d.line([(cx - 104, 110), (cx + 104, 110)], fill=col, width=7)
    d.ellipse([cx - 14, 20, cx + 14, 52], outline=I, width=6)
    d.line([(cx, 60), (cx, 95)], fill=I, width=5)
    if k == 0:
        for j in range(3): d.arc([cx - 60 + j * 40, -10, cx - 30 + j * 40, 40], 200, 340, fill=C, width=4)
    d.text((cx, 380), lab, fill=col, anchor="mm", font=F)
im.save(f"{OUT}/ink.png"); print("ok")
