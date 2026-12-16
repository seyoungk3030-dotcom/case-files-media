"""DIFF 004 sprite: bathroom shelf twice; B has 4 changes (toothbrush colour, soap gone, towel stripe, mirror shape)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((800, 640), 48); b3d.lights(5)
    tile = b3d.mat("w", (0.85, 0.92, 0.95), 0.3); shelf = b3d.mat("s", (0.95, 0.95, 0.95), 0.3); cup = b3d.mat("c", (0.3, 0.75, 0.7), 0.3)
    brush = b3d.mat("br", (0.95, 0.3, 0.3) if not B else (0.3, 0.5, 0.95), 0.3); soap = b3d.mat("so", (1.0, 0.85, 0.4), 0.4)
    towel = b3d.mat("to", (0.95, 0.6, 0.7), 0.7, coat=0); stripe = b3d.mat("st", (1, 1, 1) if not B else (0.3, 0.5, 0.95), 0.7, coat=0)
    mirror = b3d.mat("m", (0.8, 0.85, 0.9), 0.05, metal=0.9); frame = b3d.mat("f", (0.9, 0.75, 0.4), 0.3)
    box(tile, (4.0, 0.1, 3.4), (0, 0.6, 1.6), bev=0.02)
    box(shelf, (3.0, 0.7, 0.1), (0, 0.15, 0.6))
    cyl(cup, 0.22, 0.5, (-0.9, 0.1, 0.9)); cyl(brush, 0.04, 0.8, (-0.85, 0.1, 1.25), (0, math.radians(10), 0))
    if not B: box(soap, (0.45, 0.3, 0.18), (-0.1, 0.1, 0.75), bev=0.08)
    box(towel, (0.8, 0.12, 1.1), (1.2, 0.45, 0.1), bev=0.04); box(stripe, (0.82, 0.13, 0.12), (1.2, 0.45, -0.15), bev=0.02)
    if B:
        cyl(frame, 0.72, 0.06, (0, 0.52, 2.2), (math.radians(90), 0, 0)); cyl(mirror, 0.62, 0.07, (0, 0.5, 2.2), (math.radians(90), 0, 0))
    else:
        box(frame, (1.4, 0.06, 1.4), (0, 0.52, 2.2), bev=0.03); box(mirror, (1.22, 0.07, 1.22), (0, 0.5, 2.2), bev=0.02)
    b3d.camera((0, 0, 1.4), 5.8, 1.3, 50); b3d.render(f"{OUT}/bath-{v}.png")
print("ok")
