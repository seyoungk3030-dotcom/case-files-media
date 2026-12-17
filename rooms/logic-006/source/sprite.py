"""LOGIC 006 sprite: two villagers A and B with speech bubbles (knights & knaves)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
rows = [("A", (255, 120, 110), "B는 진실만 말해요"), ("B", (120, 160, 255), "우리 둘은 서로 달라요")]
im = Image.new("RGBA", (900, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, (L, c, said) in enumerate(rows):
    y = i * 170; d.ellipse([10, y + 10, 150, y + 150], fill=c + (255,)); d.text((80, y + 80), L, font=S.F("Black", 76), fill=(20, 24, 34), anchor="mm")
    d.rounded_rectangle([190, y + 25, 890, y + 135], 34, fill=(245, 247, 252, 255)); d.polygon([(190, y + 65), (165, y + 80), (190, y + 95)], fill=(245, 247, 252, 255))
    d.text((540, y + 80), f"“{said}”", font=S.F("Bold", 50), fill=(16, 28, 44), anchor="mm")
im.save(f"{OUT}/kk.png"); print("ok")
