import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
from style3d import trim
OUT = os.path.join(HERE, "..", ".build-3d")
rows = [("a", "A", "B는 거짓말쟁이야"), ("b", "B", "C는 거짓말쟁이야"), ("c", "C", "A, B 둘 다 거짓말쟁이야")]
im = Image.new("RGBA", (920, 3 * 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, (f, lab, said) in enumerate(rows):
    y = i * 170; fig = trim(Image.open(f"{OUT}/{f}.png").convert("RGBA")); fig = fig.resize((round(fig.width * 150 / fig.height), 150), Image.LANCZOS)
    im.alpha_composite(fig, (10, y + 5))
    d.text((150, y + 80), lab, font=S.F("Bold", 64), fill=S.YEL, anchor="mm")
    d.rounded_rectangle([200, y + 25, 910, y + 140], 34, fill=(245, 247, 252, 255))
    d.polygon([(200, y + 70), (175, y + 85), (200, y + 100)], fill=(245, 247, 252, 255))
    d.text((555, y + 83), f"“{said}”", font=S.F("Bold", 50), fill=(16, 28, 44), anchor="mm")
im.save(f"{OUT}/logic.png"); print("ok")
