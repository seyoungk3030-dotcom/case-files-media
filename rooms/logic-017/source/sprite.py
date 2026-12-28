"""LOGIC 017 sprite: last rice cake gone from the pantry; each person says 2 lines, exactly one true each. -> B (and A likes 떡)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 840), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 330], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "탕비실 마지막 떡 하나가 사라졌다!", font=S.F("Bold", 42), fill=(255, 100, 100, 255), anchor="mm")
d.ellipse([290, 200, 570, 290], fill=(235, 235, 240, 255)); d.ellipse([330, 215, 530, 275], fill=(250, 250, 252, 255))
d.text((430, 245), "텅", font=S.F("Bold", 40), fill=(150, 150, 160, 255), anchor="mm")
d.text((430, 140), "각자 한 말 중 하나는 진실, 하나는 거짓", font=S.F("Bold", 32), fill=(255, 236, 140, 255), anchor="mm")
rows = [("A", "B가 먹었어요", "전 떡 싫어해요"), ("B", "C가 먹었어요", "A는 떡 좋아해요"), ("C", "전 안 먹었어요", "A가 먹었어요")]
y = 350
for lab, s1, s2 in rows:
    d.rounded_rectangle([0, y, W, y + 150], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 40, 88, y + 110], fill=(90, 120, 200, 255)); d.text((53, y + 75), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 42), f"① “{s1}”", font=S.F("Bold", 38), fill=(30, 34, 48, 255), anchor="lm")
    d.text((120, y + 108), f"② “{s2}”", font=S.F("Bold", 38), fill=(30, 34, 48, 255), anchor="lm"); y += 164
im.save(f"{OUT}/ttEOk.png"); print("ok")
