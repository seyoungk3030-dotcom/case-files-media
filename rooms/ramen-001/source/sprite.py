"""RAMEN 001 sprite: three bowls of the same ramen cooked at the same time; C's noodles have soaked up nearly all the broth and swollen thick -> C left it longest."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 560; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(70, 52, 40, 255))
d.text((W // 2, 46), "같은 라면, 같은 시간에 끓였어요", font=S.F("Bold", 36), fill=(255, 236, 160, 255), anchor="mm")
RIM = 150; R = 130; IN = 114
# label, broth surface y, noodle width, noodle rows start y, rows
bowls = [("A", 162, 7, 190, 5), ("B", 185, 11, 178, 5), ("C", 238, 20, 150, 6)]
for i, (lab, broth, th, ny, rows) in enumerate(bowls):
    cx = 160 + i * 290
    d.chord([cx - R, RIM - R, cx + R, RIM + R], 0, 180, fill=(238, 232, 224, 255))
    for yy in range(RIM, RIM + IN):
        half = int(math.sqrt(IN ** 2 - (yy - RIM) ** 2))
        col = (210, 72, 40, 255) if yy >= RIM + (broth - 150) else (120, 96, 80, 255)
        d.line([(cx - half, yy), (cx + half, yy)], fill=col)
    for k in range(rows):
        y0 = RIM + (ny - 150) + k * (th + 5)
        pts = []
        for x in range(cx - IN, cx + IN, 5):
            yy = y0 + 5 * math.sin((x + k * 23) / 13)
            lim = math.sqrt(max(0, IN ** 2 - max(0, yy - RIM) ** 2)) - th
            if abs(x - cx) < lim: pts.append((x, yy))
        if len(pts) > 1: d.line(pts, fill=(252, 222, 140, 255), width=th, joint="curve")
    if lab == "C":  # swollen noodles poking above the rim
        for k in range(3):
            pts = [(x, RIM - 6 - k * 14 + 5 * math.sin(x / 11 + k)) for x in range(cx - 90, cx + 90, 5)]
            d.line(pts, fill=(252, 222, 140, 255), width=th, joint="curve")
    d.rectangle([cx - R - 6, RIM - 6, cx + R + 6, RIM + 6], fill=(250, 248, 242, 255))
    d.ellipse([cx - 34, 330, cx + 34, 398], fill=(90, 120, 200, 255))
    d.text((cx, 364), lab, font=S.F("Bold", 44), fill=(255, 255, 255, 255), anchor="mm")
d.text((W // 2, 450), "국물 높이와 면 굵기를 보세요", font=S.F("Bold", 32), fill=(255, 255, 255, 235), anchor="mm")
im.save(f"{OUT}/ramen.png"); print("ok")
