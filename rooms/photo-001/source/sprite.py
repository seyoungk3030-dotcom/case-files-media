"""PHOTO 001 sprite (11:30 test, ref @pebby_choice secret-couple photo): fictional office year-end group photo, 8 numbered people.
Secret couple = 3 and 6: same mint bracelet AND they glance at each other while everyone else looks at the camera.
Decoys: 2 and 5 hold the same red mug (but look at the camera); 1 and 8 wear the same hat colour (but look at the camera)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 860, 600
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(248, 236, 214, 255))
d.rounded_rectangle([170, 22, 690, 92], 16, fill=(200, 40, 50, 255)); d.text((430, 57), "2026 송년회 🎉".replace(" 🎉", ""), font=S.F("Bold", 40), fill=(255, 255, 255, 255), anchor="mm")
for x in range(30, W, 70): d.ellipse([x, 100, x + 14, 114], fill=[(255, 200, 60, 255), (90, 180, 230, 255), (230, 90, 120, 255)][(x // 70) % 3])
SKIN = [(255, 220, 190, 255), (240, 200, 165, 255), (225, 180, 145, 255)]
SHIRT = [(70, 110, 190), (120, 170, 90), (230, 150, 60), (150, 100, 180), (60, 160, 160), (200, 90, 90), (90, 90, 110), (210, 170, 60)]
MINT = (80, 220, 190, 255); RED = (220, 40, 40, 255); HAT = (40, 60, 140, 255)
def person(n, cx, cy, s, look=(0, 0), band=None, mug=False, hat=False):
    sk = SKIN[n % 3]; sh = SHIRT[n - 1] + (255,)
    for side in (-1, 1):
        x0 = cx + side * 54 * s
        d.rounded_rectangle([x0 - 13 * s, cy + 52 * s, x0 + 13 * s, cy + 128 * s], int(12 * s), fill=sh)
        d.ellipse([x0 - 12 * s, cy + 120 * s, x0 + 12 * s, cy + 144 * s], fill=sk)
        if band == side: d.rectangle([x0 - 14 * s, cy + 108 * s, x0 + 14 * s, cy + 120 * s], fill=MINT)
        if mug and side == 1: d.rounded_rectangle([x0 - 4 * s, cy + 104 * s, x0 + 30 * s, cy + 146 * s], int(6 * s), fill=RED)
    d.rounded_rectangle([cx - 46 * s, cy + 40 * s, cx + 46 * s, cy + 150 * s], int(28 * s), fill=sh)
    d.ellipse([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s], fill=sk)
    d.pieslice([cx - 42 * s, cy - 46 * s, cx + 42 * s, cy + 20 * s], 180, 360, fill=(50, 35, 30, 255))
    if hat:
        d.polygon([(cx - 40 * s, cy - 26 * s), (cx + 40 * s, cy - 26 * s), (cx + 10 * s, cy - 88 * s)], fill=(210, 30, 40, 255))
        d.rounded_rectangle([cx - 44 * s, cy - 34 * s, cx + 44 * s, cy - 20 * s], int(7 * s), fill=(255, 255, 255, 255)); d.ellipse([cx + 2 * s, cy - 98 * s, cx + 20 * s, cy - 80 * s], fill=(255, 255, 255, 255))
    for ex in (-15, 15):
        d.ellipse([cx + ex * s - 8 * s, cy - 2 * s, cx + ex * s + 8 * s, cy + 14 * s], fill=(255, 255, 255, 255))
        px, py = cx + ex * s + look[0] * 4 * s, cy + 6 * s + look[1] * 3 * s
        d.ellipse([px - 4.5 * s, py - 4.5 * s, px + 4.5 * s, py + 4.5 * s], fill=(25, 25, 35, 255))
    d.arc([cx - 14 * s, cy + 12 * s, cx + 14 * s, cy + 30 * s], 20, 160, fill=(150, 60, 60, 255), width=max(2, int(3 * s)))
    by = cy + 80 * s
    d.ellipse([cx - 18, by - 18, cx + 18, by + 18], fill=(255, 255, 255, 235)); d.text((cx, by), str(n), font=S.F("Bold", 26), fill=(30, 34, 48, 255), anchor="mm")
back = [(5, 170), (6, 340), (7, 510), (8, 680)]; front = [(1, 125), (2, 315), (3, 505), (4, 715)]
for n, x in back:
    person(n, x, 200, 0.85, look=(1, 1) if n == 6 else (0, 0), band=1 if n == 6 else None, mug=(n == 5), hat=(n == 8))
for n, x in front:
    person(n, x, 390, 1.0, look=(-1, -1) if n == 3 else (0, 0), band=-1 if n == 3 else None, mug=(n == 2), hat=(n == 1))
im.save(f"{OUT}/photo.png"); print("ok")
