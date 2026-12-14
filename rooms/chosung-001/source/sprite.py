"""CHOSUNG 001 sprite: three consonant tiles ㅈ ㅈ ㄱ + hint card (PIL)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
tw, gap = 240, 40
im = Image.new("RGBA", (3 * tw + 2 * gap + 20, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, ch in enumerate("ㅈㅈㄱ"):
    x = i * (tw + gap)
    d.rounded_rectangle([x + 8, 12, x + tw + 8, tw + 12], 40, fill=(0, 0, 0, 110))
    d.rounded_rectangle([x, 0, x + tw, tw], 40, fill=(255, 205, 80, 255), outline=(255, 255, 255), width=5)
    d.text((x + tw / 2, tw / 2), ch, font=S.F("Bold", 150), fill=(16, 28, 44), anchor="mm")
d.rounded_rectangle([0, 300, im.width - 20, 500], 36, fill=(245, 247, 252, 255))
d.text(((im.width - 20) / 2, 365), "힌트", font=S.F("Bold", 44), fill=(220, 90, 70), anchor="mm")
d.text(((im.width - 20) / 2, 440), "겨울에 문고리 잡으면 따끔!", font=S.F("Bold", 56), fill=(16, 28, 44), anchor="mm")
im.save(f"{OUT}/chosung.png"); print("ok")
