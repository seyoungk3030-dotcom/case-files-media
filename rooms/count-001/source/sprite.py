"""COUNT 001 sprite: a 3x3 window grid; how many squares in total (answer 14)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
from PIL import Image, ImageDraw
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
N, c, m = 3, 180, 30
im = Image.new("RGBA", (N * c + 2 * m, N * c + 2 * m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, im.width, im.height], 36, fill=(245, 247, 252, 255))
for i in range(N + 1):
    d.line([(m + i * c, m), (m + i * c, m + N * c)], fill=(30, 40, 60), width=12)
    d.line([(m, m + i * c), (m + N * c, m + i * c)], fill=(30, 40, 60), width=12)
im.save(f"{OUT}/grid.png"); print("ok")
