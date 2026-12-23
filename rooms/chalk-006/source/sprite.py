"""CHALK 006 sprite: two identical glasses (fresh water / salt water), same ice cube floating in each."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); B = (170, 220, 255, 255); Y = (255, 236, 140, 255); W = (255, 255, 255, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 36)
im = Image.new("RGBA", (700, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for x0, lab in ((60, "맹물"), (390, "소금물")):
    d.line([(x0, 120), (x0 + 25, 400), (x0 + 225, 400), (x0 + 250, 120)], fill=C, width=9)
    d.line([(x0 + 10, 180), (x0 + 240, 180)], fill=B, width=7)
    for xx in range(x0 + 30, x0 + 220, 40): d.line([(xx, 210), (xx + 16, 210)], fill=B, width=4)
    d.rounded_rectangle([x0 + 85, 150, x0 + 165, 215], 10, outline=W, width=7)
    d.text((x0 + 125, 440), lab, fill=Y, anchor="mm", font=F)
d.text((350, 60), "같은 얼음 · 같은 온도", fill=C, anchor="mm", font=F)
im.save(f"{OUT}/ice2.png"); print("ok")
