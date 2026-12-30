"""LOGIC 020 sprite: truth-tellers/liars. A: '나랑 B는 같은 편' (anyone saying this makes B a truth-teller) -> B true -> C liar -> C's 'A는 진실' false -> A liar. Liars A and C (unique by brute force)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "주말 당직실 간식 상자가 텅 비었다!", font=S.F("Bold", 40), fill=(255, 100, 100, 255), anchor="mm")
d.rounded_rectangle([280, 150, 580, 320], 10, fill=(200, 150, 90, 255)); d.polygon([(280, 150), (330, 100), (530, 100), (580, 150)], fill=(225, 180, 120, 255))
d.rectangle([300, 160, 560, 175], fill=(120, 80, 40, 255)); d.text((430, 245), "텅~", font=S.F("Bold", 60), fill=(90, 55, 25, 255), anchor="mm")
d.text((W // 2, 385), "진실만 말하는 사람 · 거짓만 말하는 사람", font=S.F("Bold", 32), fill=(255, 236, 140, 255), anchor="mm")
rows = [("A", "B랑 나는 둘 다 진실이거나 둘 다 거짓"), ("B", "C는 거짓말쟁이예요"), ("C", "A는 진실만 말해요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 36), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/snack.png"); print("ok")
