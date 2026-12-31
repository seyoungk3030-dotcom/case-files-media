"""CHALK 013 sprite: same sweet potatoes, air fryer fast-hot (200C 20 min) vs slow-low (160C 50 min). Slow is sweeter: amylase turns starch into maltose while the inside stays around 60-75C longer."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
C = (240, 240, 230, 255); Y = (255, 236, 140, 255); B = (170, 220, 255, 255); P = (230, 150, 200, 255)
F = ImageFont.truetype(os.path.join(HERE, "../../../kit/fonts/P-Bold.otf"), 34)
im = Image.new("RGBA", (760, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
def potato(cx, cy):
    d.ellipse([cx - 120, cy - 45, cx + 120, cy + 45], outline=P, width=9)
    d.line([(cx - 120, cy), (cx - 150, cy - 10)], fill=P, width=7); d.line([(cx + 120, cy), (cx + 150, cy + 8)], fill=P, width=7)
    for k in (-50, 10, 60): d.arc([cx + k - 14, cy - 18, cx + k + 14, cy + 6], 200, 340, fill=C, width=4)
potato(190, 170); potato(570, 170)
d.text((190, 270), "200도 20분", fill=Y, anchor="mm", font=F)
d.text((570, 270), "160도 50분", fill=B, anchor="mm", font=F)
d.text((190, 320), "센 불에 빨리", fill=C, anchor="mm", font=F)
d.text((570, 320), "약하게 천천히", fill=C, anchor="mm", font=F)
d.text((380, 50), "같은 고구마, 에어프라이어 두 가지", fill=Y, anchor="mm", font=F)
im.save(f"{OUT}/potato.png"); print("ok")
