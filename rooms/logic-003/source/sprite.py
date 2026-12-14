import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
from style3d import trim
OUT = os.path.join(HERE, "..", ".build-3d")
bx = trim(Image.open(f"{OUT}/box.png").convert("RGBA")); bx = bx.resize((280, round(bx.height * 280 / bx.width)), Image.LANCZOS)
labels = [("사과", (230, 70, 70)), ("귤", (245, 150, 30)), ("사과+귤", (120, 90, 200))]
im = Image.new("RGBA", (3 * 300, bx.height + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, (t, col) in enumerate(labels):
    x = i * 300 + 10; im.alpha_composite(bx, (x, 30))
    cx, cy = x + 140, 30 + bx.height * 0.62
    d.rounded_rectangle([cx - 120, cy - 42, cx + 120, cy + 42], 18, fill=(255, 255, 255, 255), outline=col, width=6)
    d.text((cx, cy), t, font=S.F("Bold", 48), fill=col, anchor="mm")
    d.text((cx, 14), "ABC"[i], font=S.F("Bold", 48), fill=S.YEL, anchor="mm")
im.save(f"{OUT}/boxes.png"); print("ok")
