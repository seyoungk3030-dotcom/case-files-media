import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
from style3d import trim
OUT = os.path.join(HERE, "..", ".build-3d")
p = trim(Image.open(f"{OUT}/desk.png").convert("RGBA")); p = p.crop((0, int(p.height*0.12), p.width, int(p.height*0.78))); w = 860; p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
rows = [("A", "왼손잡이 · 커피만 마심"), ("B", "오른손잡이 · 녹차만 마심"), ("C", "왼손잡이 · 녹차만 마심")]
rh = 60; im = Image.new("RGBA", (w, p.height + 20 + len(rows) * (rh + 8)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width - 1, p.height - 1], 26, fill=255); im.paste(p, (0, 0), m)
y = p.height + 20
for lab, t in rows:
    d.rounded_rectangle([0, y, w, y + rh], 18, fill=(245, 247, 252, 255))
    d.ellipse([14, y + 7, 60, y + 53], fill=(90, 120, 200, 255)); d.text((37, y + 30), lab, font=S.F("Bold", 36), fill=(255, 255, 255, 255), anchor="mm")
    d.text((80, y + 30), t, font=S.F("Bold", 32), fill=(30, 34, 48, 255), anchor="lm"); y += rh + 8
im.save(f"{OUT}/sprite.png"); print("ok")
