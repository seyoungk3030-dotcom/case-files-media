"""LOGIC 011 sprite: tense cold open - warehouse door left open at night, one trail of footprints in fresh snow (zigzag sole, size 270).
Suspects' soles: A zigzag 250, B wave 270, C zigzag 270 -> C."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, 430], 28, fill=(28, 36, 62, 255))
d.rectangle([0, 260, W, 430], fill=(236, 242, 252, 255)); d.rounded_rectangle([0, 0, W, 430], 28, outline=(28, 36, 62, 255), width=6)
# warehouse + door ajar
d.rectangle([90, 70, 430, 262], fill=(120, 90, 70, 255)); d.polygon([(70, 74), (260, 20), (450, 74)], fill=(90, 60, 45, 255))
d.rectangle([200, 140, 320, 262], fill=(10, 10, 16, 255)); d.polygon([(320, 140), (372, 128), (372, 272), (320, 262)], fill=(160, 120, 90, 255))
d.text((260, 105), "창고", font=S.F("Bold", 34), fill=(255, 236, 140, 255), anchor="mm")
d.text((640, 120), "문이 열려 있다!", font=S.F("Bold", 40), fill=(255, 100, 100, 255), anchor="mm")
def print_(cx, cy, ang, sc=1.0, zig=True, col=(150, 165, 190, 255)):
    pts = []
    for k in range(24):
        t = 2 * math.pi * k / 24; x = 13 * sc * math.cos(t); y = 30 * sc * math.sin(t) * (1.0 if math.sin(t) < 0 else 0.85)
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
    d.polygon(pts, fill=col)
# trail from door to bottom right
for k in range(6):
    side = 1 if k % 2 else -1
    print_(270 + k * 75 + side * 12, 285 + k * 22, math.radians(-60), 0.8)
# close-up of one print
d.rounded_rectangle([600, 190, 840, 410], 18, fill=(255, 255, 255, 255))
cx, cy = 690, 300
d.rounded_rectangle([cx - 34, cy - 85, cx + 34, cy + 85], 34, fill=(150, 165, 190, 255))
for y in range(cy - 70, cy + 75, 18): d.line([(cx - 26, y), (cx, y + 9), (cx + 26, y)], fill=(80, 95, 125, 255), width=5)
d.line([(780, cy - 85), (780, cy + 85)], fill=(30, 34, 48, 255), width=4)
for y in (cy - 85, cy + 85): d.line([(770, y), (790, y)], fill=(30, 34, 48, 255), width=4)
d.text((808, cy), "270", font=S.F("Bold", 28), fill=(30, 34, 48, 255), anchor="mm")
# suspects' soles
rows = [("A", "지그재그 무늬", "250"), ("B", "물결 무늬", "270"), ("C", "지그재그 무늬", "270")]
y = 450
for lab, pat, size in rows:
    d.rounded_rectangle([0, y, W, y + 104], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 17, 88, y + 87], fill=(90, 120, 200, 255)); d.text((53, y + 52), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    sx, sy = 150, y + 52
    d.rounded_rectangle([sx - 18, sy - 44, sx + 18, sy + 44], 18, fill=(150, 165, 190, 255))
    for yy in range(sy - 34, sy + 38, 14):
        if pat.startswith("지그"): d.line([(sx - 12, yy), (sx, yy + 6), (sx + 12, yy)], fill=(80, 95, 125, 255), width=4)
        else: d.arc([sx - 14, yy - 4, sx + 14, yy + 8], 200, 340, fill=(80, 95, 125, 255), width=4)
    d.text((200, y + 52), f"{pat} · {size}mm", font=S.F("Bold", 40), fill=(30, 34, 48, 255), anchor="lm"); y += 116
im.save(f"{OUT}/snow.png"); print("ok")
