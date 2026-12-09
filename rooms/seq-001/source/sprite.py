"""SEQ 001 sprite: number tiles 2 3 5 9 17 ? (PIL, no Blender)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
nums = ["2", "3", "5", "9", "17", "?"]; tw, th, gap = 250, 190, 30
im = Image.new("RGBA", (3 * tw + 2 * gap + 20, 2 * th + gap + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, n in enumerate(nums):
    x, y = (i % 3) * (tw + gap), (i // 3) * (th + gap)
    q = n == "?"
    d.rounded_rectangle([x + 8, y + 12, x + tw + 8, y + th + 12], 36, fill=(0, 0, 0, 110))
    d.rounded_rectangle([x, y, x + tw, y + th], 36, fill=(255, 205, 80, 255) if q else (245, 247, 252, 255), outline=(255, 255, 255, 255), width=4)
    d.text((x + tw / 2, y + th / 2), n, font=S.F("Bold", 120), fill=(16, 28, 44), anchor="mm")
im.save(f"{OUT}/seq.png"); print("ok")
