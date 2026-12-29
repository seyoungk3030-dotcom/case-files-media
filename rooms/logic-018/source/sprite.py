"""LOGIC 018 sprite: truth-tellers always tell truth, liars always lie. A: 'B가 자기는 거짓말쟁이라고 했어요' (impossible) -> A liar; C 'A는 거짓말쟁이' true; B 'C 말이 맞아요' true."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "신년회 경품 추첨함이 열려 있다!", font=S.F("Bold", 42), fill=(255, 100, 100, 255), anchor="mm")
d.rounded_rectangle([290, 130, 570, 330], 18, fill=(220, 50, 60, 255)); d.polygon([(290, 130), (380, 90), (660, 90), (570, 130)], fill=(240, 90, 100, 255))
d.text((430, 230), "경품", font=S.F("Bold", 56), fill=(255, 236, 140, 255), anchor="mm")
d.text((W // 2, 385), "진실만 말하는 사람 · 거짓만 말하는 사람", font=S.F("Bold", 32), fill=(255, 236, 140, 255), anchor="mm")
rows = [("A", "B가 '난 거짓말쟁이'래요"), ("B", "C 말이 맞아요"), ("C", "A는 거짓말쟁이예요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 38), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/draw.png"); print("ok")
