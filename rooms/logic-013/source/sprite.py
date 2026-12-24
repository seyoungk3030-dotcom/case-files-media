"""LOGIC 013 sprite: printer tray stack (newest on top): C quote / SECRET / A report. A first, C last, B right after A -> secret = B."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.text((W // 2, 50), "프린터에 남은 '기밀' 문서!", font=S.F("Bold", 44), fill=(255, 100, 100, 255), anchor="mm")
d.rounded_rectangle([60, 110, 420, 330], 24, fill=(220, 224, 232, 255)); d.rectangle([90, 140, 390, 170], fill=(60, 64, 76, 255))
d.rectangle([100, 300, 380, 330], fill=(150, 155, 165, 255))
stack = [("C 견적서", (255, 255, 255, 255), (30, 34, 48, 255)), ("기밀", (255, 240, 240, 255), (220, 40, 40, 255)), ("A 보고서", (255, 255, 255, 255), (30, 34, 48, 255))]
for k, (t, f, tc) in enumerate(stack):
    y = 160 + k * 80
    d.rounded_rectangle([470, y, 800, y + 70], 10, fill=f, outline=(120, 125, 140, 255), width=3)
    d.text((635, y + 35), t, font=S.F("Bold", 36), fill=tc, anchor="mm")
d.text((635, 135), "맨 위 = 마지막 출력", font=S.F("Bold", 26), fill=(255, 236, 140, 255), anchor="mm")
d.line([(430, 200), (465, 200)], fill=(255, 236, 140, 255), width=5)
d.text((240, 380), "출력물 쌓인 순서", font=S.F("Bold", 30), fill=(255, 255, 255, 255), anchor="mm")
rows = [("A", "제가 제일 먼저 뽑았어요"), ("B", "저는 A 바로 다음에요"), ("C", "전 마지막에 뽑았어요")]
y = 450
for lab, s in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((120, y + 52), f"“{s}”", font=S.F("Bold", 40), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/printer.png"); print("ok")
