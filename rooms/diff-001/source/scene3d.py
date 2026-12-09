"""DIFF 001 sprite: a small desk scene rendered twice; version B has 4 changes (mug colour, no pencil, clock hand, plant leaf)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((700, 600), 48); b3d.lights(5)
    wood = b3d.mat("w", (0.75, 0.55, 0.35), 0.5, coat=0); mug = b3d.mat("m", b3d.PAL["mint"] if B else b3d.PAL["coral"], 0.3)
    book = b3d.mat("bk", (0.35, 0.5, 0.95), 0.4); pen = b3d.mat("p", (1.0, 0.8, 0.15), 0.3); pot = b3d.mat("pt", (0.85, 0.5, 0.3), 0.5); leaf = b3d.mat("lf", (0.25, 0.7, 0.35), 0.4)
    face = b3d.mat("f", (0.98, 0.98, 0.98), 0.3); hand = b3d.mat("h", b3d.PAL["dark"], 0.3)
    box(wood, (4.0, 2.2, 0.2), (0, 0, 0.1), bev=0.06)
    cyl(mug, 0.35, 0.7, (-1.3, -0.2, 0.55), v=40)
    box(book, (1.1, 0.8, 0.25), (0.0, -0.3, 0.33), bev=0.05)
    if not B: cyl(pen, 0.05, 1.0, (0.1, -0.85, 0.27), (0, math.radians(90), math.radians(15)))
    cyl(pot, 0.3, 0.45, (1.4, 0.2, 0.42), v=32)
    for k, a in enumerate((0, 120, 240) if not B else (0, 120)):
        ball(leaf, 0.38, (1.4 + 0.25 * math.cos(math.radians(a)), 0.2 + 0.25 * math.sin(math.radians(a)), 0.95 + 0.1 * k), (1, 0.55, 0.4))
    cyl(face, 0.5, 0.1, (0.1, 0.8, 1.2), (math.radians(90), 0, 0), 48)
    ang = math.radians(90 if B else 0)
    box(hand, (0.09, 0.06, 0.36), (0.1 + 0.17 * math.sin(ang), 0.7, 1.2 + 0.17 * math.cos(ang)), rot=(0, ang, 0))
    cyl(hand, 0.025, 0.25, (0.1, 0.72, 1.32), (math.radians(90), 0, 0)) if False else None
    b3d.camera((0, 0, 0.7), 6.2, 2.2, 50); b3d.render(f"{OUT}/desk-{v}.png")
print("ok")
