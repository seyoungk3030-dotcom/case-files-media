import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
from style3d import trim
OUT = os.path.join(HERE, "..", ".build-3d")
ic = {k: trim(Image.open(f"{OUT}/{k}.png").convert("RGBA")) for k in ("apple", "lemon", "grape")}
for k in ic: ic[k] = ic[k].resize((round(ic[k].width * 105 / ic[k].height), 105), Image.LANCZOS)
rows = [(["apple", "+", "apple", "+", "apple"], "30"), (["apple", "+", "lemon", "+", "lemon"], "18"),
        (["lemon", "−", "grape"], "2"), (["grape", "+", "apple", "×", "lemon"], "?")]
im = Image.new("RGBA", (920, 4 * 135), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = S.F("Bold", 78)
for r, (items, res) in enumerate(rows):
    y = r * 135 + 65; x = 20
    d.rounded_rectangle([0, y - 62, 920, y + 62], 30, fill=(245, 247, 252, 30 if res != "?" else 60))
    for it in items:
        if it in ic: im.alpha_composite(ic[it], (x, y - 52)); x += ic[it].width + 8
        else: d.text((x + 30, y), it, font=f, fill=S.WHITE, anchor="mm"); x += 66
    d.text((x + 30, y), "=", font=f, fill=S.WHITE, anchor="mm")
    d.text((x + 130, y), res, font=f, fill=S.YEL if res == "?" else S.WHITE, anchor="mm")
im.save(f"{OUT}/iq.png"); print("ok", x)
