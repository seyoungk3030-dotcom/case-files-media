"""LOGIC 023 sprite: 박 주임 alternates truth and lie with every sentence (first unknown). '제 컵은 A가 아니에요 / B가 아니에요 / C가 아니에요'. Only pattern T,F,T with cup B fits (brute force)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "탕비실 텀블러 주인 찾기", font=S.F("Bold", 42), fill=(255, 100, 100, 255), anchor="mm")
for i, (lab, c) in enumerate([("A", (230, 90, 90)), ("B", (90, 160, 230)), ("C", (120, 200, 120))]):
    x = 180 + i * 250
    d.rounded_rectangle([x - 50, 110, x + 50, 290], 18, fill=c + (255,))
    d.rounded_rectangle([x - 56, 100, x + 56, 130], 10, fill=(230, 230, 235, 255))
    d.text((x, 210), lab, font=S.F("Bold", 56), fill=(255, 255, 255, 255), anchor="mm")
d.text((W // 2, 340), "박 주임은 한 마디마다 진실·거짓을 번갈아 말해요", font=S.F("Bold", 30), fill=(255, 236, 140, 255), anchor="mm")
d.text((W // 2, 388), "(첫 마디가 진실인지는 몰라요)", font=S.F("Bold", 28), fill=(255, 255, 255, 220), anchor="mm")
rows = ["제 텀블러는 A가 아니에요", "제 텀블러는 B가 아니에요", "제 텀블러는 C가 아니에요"]
y = 450
for k, s in enumerate(rows):
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.text((40, y + 52), ["첫째", "둘째", "셋째"][k], font=S.F("Bold", 32), fill=(90, 120, 200, 255), anchor="lm")
    d.text((160, y + 52), f"“{s}”", font=S.F("Bold", 38), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/tumbler.png"); print("ok")
