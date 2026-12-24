import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
from style3d import trim
OUT = os.path.join(HERE, "..", ".build-3d")
a, b = (trim(Image.open(f"{OUT}/pantry-{v}.png").convert("RGBA")) for v in "ab")
w = 440; a = a.resize((w, round(a.height * w / a.width)), Image.LANCZOS); b = b.resize(a.size, Image.LANCZOS)
im = Image.new("RGBA", (2 * w + 60, a.height + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, (img, lab) in enumerate(((a, "A"), (b, "B"))):
    x = i * (w + 60); d.rounded_rectangle([x, 60, x + w, 60 + a.height + 10], 26, fill=(235, 242, 252, 255)); im.alpha_composite(img, (x, 65))
    d.text((x + w // 2, 28), lab, font=S.F("Bold", 56), fill=S.YEL, anchor="mm")
im.save(f"{OUT}/diff.png"); print("ok")
