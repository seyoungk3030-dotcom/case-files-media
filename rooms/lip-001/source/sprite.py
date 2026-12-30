"""LIP 001 sprite: my mug has a pink lip print on the rim; A wears red lipstick, B pink, C only clear lip balm -> B drank from it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
import style as S
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
W, H = 900, 640; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W, H], 28, fill=(46, 56, 84, 255))
d.text((W // 2, 44), "내 머그컵에 남은 자국", font=S.F("Bold", 36), fill=(255, 236, 160, 255), anchor="mm")
PINK = (255, 110, 170, 255); RED = (200, 20, 45, 255)
def lips(cx, cy, s, col):
    d.chord([cx - s, cy - s * 0.55, cx + s, cy + s * 0.55], 180, 360, fill=col)
    d.chord([cx - s, cy - s * 0.6, cx + s, cy + s * 0.6], 0, 180, fill=col)
    d.line([(cx - s, cy), (cx + s, cy)], fill=(40, 20, 30, 255), width=3)
# mug
d.rounded_rectangle([330, 90, 570, 300], 20, fill=(245, 245, 240, 255))
d.arc([540, 140, 640, 250], 270, 90, fill=(245, 245, 240, 255), width=22)
d.rectangle([330, 90, 570, 104], fill=(225, 225, 220, 255))
lips(400, 112, 34, PINK)
# three people
for i, (lab, col, note) in enumerate([("A", RED, "빨간 립스틱"), ("B", PINK, "핑크 립스틱"), ("C", (232, 180, 160, 255), "투명 립밤")]):
    cx = 160 + i * 290
    d.ellipse([cx - 80, 340, cx + 80, 500], fill=(250, 214, 180, 255))
    d.ellipse([cx - 40, 395, cx - 24, 411], fill=(40, 30, 30, 255)); d.ellipse([cx + 24, 395, cx + 40, 411], fill=(40, 30, 30, 255))
    lips(cx, 455, 30, col)
    d.text((cx, 535), note, font=S.F("Bold", 30), fill=(255, 255, 255, 255), anchor="mm")
    d.ellipse([cx - 30, 560, cx + 30, 620], fill=(90, 120, 200, 255))
    d.text((cx, 590), lab, font=S.F("Bold", 38), fill=(255, 255, 255, 255), anchor="mm")
im.save(f"{OUT}/lip.png"); print("ok")
