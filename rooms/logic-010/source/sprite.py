"""LOGIC 010 sprite: tense cold open - office window smashed by a snowball (cracks, shards, snowball), three suspects with statements. Exactly one liar -> C."""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W = 860; im = Image.new("RGBA", (W, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
# scene panel
d.rounded_rectangle([0, 0, W, 400], 28, fill=(32, 44, 72, 255))
# window frame + snowy outside
d.rectangle([200, 40, 660, 330], fill=(150, 185, 225, 255)); 
random.seed(10)
for _ in range(60):
    x, y = random.randint(205, 655), random.randint(45, 325); r = random.randint(3, 7); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 230))
d.rectangle([200, 270, 660, 330], fill=(245, 248, 255, 255))
d.rectangle([200, 40, 660, 330], outline=(235, 235, 240, 255), width=14); d.line([(430, 40), (430, 330)], fill=(235, 235, 240, 255), width=12)
# crack star on right pane
cx, cy = 545, 160
for k in range(11):
    a = k * 2 * math.pi / 11 + 0.2; L = 70 + (k % 3) * 30
    pts = [(cx, cy)]
    for s in range(1, 4):
        pts.append((cx + math.cos(a + 0.15 * (-1) ** s) * L * s / 3, cy + math.sin(a + 0.15 * (-1) ** s) * L * s / 3))
    d.line(pts, fill=(255, 255, 255, 255), width=4)
d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(20, 28, 48, 255))
# shards + snowball on the floor
for x, y in ((470, 365), (520, 375), (610, 360), (580, 382)):
    d.polygon([(x, y), (x + 18, y - 10), (x + 26, y + 6)], fill=(200, 225, 250, 255))
d.ellipse([360, 340, 412, 392], fill=(250, 252, 255, 255), outline=(200, 210, 230, 255), width=3)
d.text((110, 110), "쨍그랑!", font=S.F("Bold", 52), fill=(255, 90, 90, 255), anchor="mm")
# suspects
rows = [("A", "B가 깼어요"), ("B", "C가 깼어요"), ("C", "B는 안 깼어요")]
y = 420
for lab, t in rows:
    d.rounded_rectangle([0, y, W, y + 98], 22, fill=(245, 247, 252, 255))
    d.ellipse([18, y + 14, 88, y + 84], fill=(90, 120, 200, 255)); d.text((53, y + 49), lab, font=S.F("Bold", 42), fill=(255, 255, 255, 255), anchor="mm")
    d.text((112, y + 49), f"“{t}”", font=S.F("Bold", 42), fill=(30, 34, 48, 255), anchor="lm"); y += 112
im.save(f"{OUT}/window.png"); print("ok")
