"""LOGIC 007 sprite: four numbered seats in a row + three clue cards (who sits in seat 2?)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
clues = ["D는 1번 자리에 앉았다", "A는 맨 끝자리가 아니다", "B는 C 바로 다음 번호 자리다"]
im = Image.new("RGBA", (900, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i in range(4):
    x = 120 + i * 220
    d.rounded_rectangle([x - 80, 10, x + 80, 120], 24, fill=(120, 160, 255, 255)); d.rounded_rectangle([x - 90, 110, x + 90, 160], 16, fill=(90, 120, 210, 255))
    d.text((x, 65), "?", font=S.F("Black", 70), fill=(255, 255, 255), anchor="mm"); d.text((x, 190), f"{i + 1}번", font=S.F("Bold", 38), fill=(255, 210, 90), anchor="mm")
for k, c in enumerate(clues):
    y = 240 + k * 105; d.rounded_rectangle([20, y, 880, y + 88], 26, fill=(245, 247, 252, 255))
    d.text((70, y + 44), f"단서 {k + 1}", font=S.F("Bold", 36), fill=(230, 90, 80), anchor="lm"); d.text((230, y + 44), c, font=S.F("Bold", 44), fill=(16, 28, 44), anchor="lm")
im.save(f"{OUT}/seats.png"); print("ok")
