"""DIFF 007 sprite (Christmas): gingerbread house on a table twice; B has 5 changes (door colour, roof candies 4->3, cookies 3->2, candle gone, chimney gone)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((800, 640), 48); b3d.lights(5)
    wall = b3d.mat("w", (0.25, 0.4, 0.3), 0.7, coat=0); table = b3d.mat("t", (0.85, 0.85, 0.9), 0.4)
    ginger = b3d.mat("g", (0.7, 0.42, 0.18), 0.6); icing = b3d.mat("i", (0.98, 0.98, 1.0), 0.4)
    door = b3d.mat("d", (0.2, 0.6, 0.3) if B else (0.85, 0.15, 0.15), 0.3)
    cand = [b3d.mat(f"c{i}", c, 0.25) for i, c in enumerate([(0.95, 0.2, 0.3), (0.2, 0.7, 0.4), (1.0, 0.8, 0.2), (0.3, 0.5, 0.95)])]
    plate = b3d.mat("p", (0.95, 0.95, 0.95), 0.2); wax = b3d.mat("wx", (0.95, 0.9, 0.8), 0.5); flame = emit("fl", (1.0, 0.7, 0.2), 6.0)
    box(wall, (5, 0.1, 3.4), (0, 1.3, 1.6), bev=0.02); box(table, (5, 2.6, 0.12), (0, 0, -0.06))
    box(ginger, (1.6, 1.2, 1.0), (0, 0.3, 0.5), bev=0.05)
    for s in (-1, 1):
        box(ginger, (0.95, 1.35, 0.1), (s * 0.42, 0.3, 1.25), rot=(0, math.radians(s * 42), 0), bev=0.03)
    box(ginger, (0.85, 1.12, 0.85), (0, 0.3, 0.95), rot=(0, math.radians(45), 0), bev=0.02)  # front/back gable fill
    box(icing, (0.12, 1.4, 0.12), (0, 0.3, 1.58), bev=0.05)
    box(door, (0.4, 0.06, 0.6), (0, -0.31, 0.3), bev=0.04)
    a = math.radians(42)
    spots = [(-1, -0.25), (-1, 0.12), (1, -0.12), (1, 0.25)]
    for k in range(3 if B else 4):
        s_, u = spots[k]
        x = s_ * 0.42 + u * math.cos(a); z = 1.25 - s_ * u * math.sin(a)
        ball(cand[k], 0.09, (x + s_ * 0.14 * math.sin(a), -0.22, z + 0.14 * math.cos(a)))
    if not B: box(ginger, (0.22, 0.22, 0.5), (0.5, 0.55, 1.3), bev=0.03)
    cyl(plate, 0.6, 0.05, (1.6, -0.4, 0.03))
    for k in range(2 if B else 3):
        cyl(ginger, 0.18, 0.06, (1.45 + 0.28 * (k % 2), -0.5 + 0.25 * (k // 2) + 0.1 * k, 0.09))
    if not B:
        cyl(wax, 0.1, 0.6, (-1.6, -0.2, 0.3)); ball(flame, 0.06, (-1.6, -0.2, 0.66), scale=(1, 1, 1.8))
    b3d.camera((0, 0, 0.75), 5.6, 1.9, 50); b3d.render(f"{OUT}/ginger-{v}.png")
print("ok")
