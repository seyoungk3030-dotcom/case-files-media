"""NEWS 001 sprite: a toy car on a wet road with a lightning bolt striking its roof."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
b3d.reset((960, 560), 48); b3d.lights(6)
body = b3d.mat("b", (0.15, 0.4, 0.85), 0.25, metal=0.3); glass = b3d.mat("g", (0.6, 0.8, 0.95), 0.1); tire = b3d.mat("t", (0.08, 0.08, 0.09), 0.7, coat=0)
road = b3d.mat("r", (0.22, 0.24, 0.28), 0.2); bolt = emit("l", (1.0, 0.95, 0.5), 8.0)
box(road, (6.0, 2.6, 0.1), (0, 0, 0.0), bev=0.02)
box(body, (2.6, 1.2, 0.55), (0, 0, 0.6), bev=0.15); box(body, (1.5, 1.1, 0.5), (-0.1, 0, 1.1), bev=0.15)
box(glass, (1.3, 1.12, 0.36), (-0.1, 0, 1.12), bev=0.1)
for x in (-0.85, 0.85):
    for y in (-0.6, 0.6): cyl(tire, 0.3, 0.22, (x, y, 0.32), (math.radians(90), 0, 0))
pts = [(0.2, 0, 4.2), (-0.3, 0, 3.3), (0.25, 0, 2.6), (-0.15, 0, 1.4)]
for a, b in zip(pts, pts[1:]):
    mid = [(p + q) / 2 for p, q in zip(a, b)]; L = math.dist(a, b); ang = math.atan2(b[0] - a[0], a[2] - b[2])
    cyl(bolt, 0.06, L, mid, (0, ang, 0), v=12)
b3d.camera((0, 0, 1.6), 9.0, 1.6, 50); b3d.render(f"{OUT}/car.png"); print("ok")
