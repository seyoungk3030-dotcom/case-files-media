import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d")
a, b = (Image.open(f"{OUT}/yard-{v}.png").convert("RGBA") for v in "ab")
w = 860; a = a.resize((w, round(a.height * w / a.width)), Image.LANCZOS); b = b.resize(a.size, Image.LANCZOS)
h = a.height; gap = 24
im = Image.new("RGBA", (w + 70, 2 * h + gap), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, (img, lab) in enumerate(((a, "A"), (b, "B"))):
    y = i * (h + gap); m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=255)
    im.paste(img, (70, y), m)
    d.text((32, y + h // 2), lab, font=S.F("Bold", 56), fill=S.YEL, anchor="mm")
# zones on B: 3 vertical strips
y0 = h + gap
for k in (1, 2):
    x = 70 + k * w // 3
    for yy in range(y0 + 6, y0 + h - 6, 22): d.line([(x, yy), (x, yy + 12)], fill=(255, 255, 255, 230), width=5)
for k in range(3):
    cx = 70 + k * w // 3 + 40; cy = y0 + 40
    d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(20, 28, 48, 220), outline=S.YEL, width=4)
    d.text((cx, cy + 1), str(k + 1), font=S.F("Bold", 36), fill=S.YEL, anchor="mm")
im.save(f"{OUT}/odd.png"); print("ok")
