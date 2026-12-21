"""LOGIC 009 sprite (Christmas): three suspects with speech cards, only ONE tells the truth (who left the secret gift?)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
says = [("A", "B가 선물을 뒀어요"), ("B", "저는 안 뒀어요"), ("C", "저도 안 뒀어요")]
im = Image.new("RGBA", (900, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
x0 = 450; d.rectangle([x0 - 70, 20, x0 + 70, 130], fill=(230, 60, 60, 255)); d.rectangle([x0 - 12, 20, x0 + 12, 130], fill=(255, 215, 80, 255)); d.rectangle([x0 - 70, 64, x0 + 70, 86], fill=(255, 215, 80, 255))
d.text((x0, 165), "몰래 둔 선물 1개", font=S.F("Bold", 36), fill=(255, 210, 90), anchor="mm")
for k, (who, s) in enumerate(says):
    y = 220 + k * 125
    d.ellipse([30, y, 130, y + 100], fill=(120, 160, 255, 255)); d.text((80, y + 50), who, font=S.F("Black", 54), fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle([160, y + 8, 880, y + 92], 26, fill=(245, 247, 252, 255)); d.text((200, y + 50), f"“{s}”", font=S.F("Bold", 44), fill=(16, 28, 44), anchor="lm")
im.save(f"{OUT}/gift.png"); print("ok")
