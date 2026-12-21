"""DIFF 005 sprite: office desk twice; B has 5 changes (mug colour, sticky notes 3->2, one pencil gone, plant pot colour, book stack 3->2)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((800, 600), 48); b3d.lights(5)
    wall = b3d.mat("w", (0.88, 0.9, 0.95), 0.6, coat=0); desk = b3d.mat("d", (0.75, 0.55, 0.35), 0.4)
    dark = b3d.mat("k", (0.12, 0.13, 0.16), 0.3); screen = b3d.mat("sc", (0.08, 0.12, 0.25), 0.2)
    mug = b3d.mat("m", (0.2, 0.7, 0.35) if B else (0.95, 0.5, 0.1), 0.3); note = b3d.mat("n", (1.0, 0.9, 0.3), 0.7, coat=0)
    pen = b3d.mat("p", (0.95, 0.75, 0.1), 0.4); holder = b3d.mat("h", (0.3, 0.3, 0.35), 0.3)
    pot = b3d.mat("pt", (0.35, 0.45, 0.95) if B else (0.85, 0.35, 0.25), 0.4); leaf = b3d.mat("l", (0.2, 0.6, 0.3), 0.5)
    books = [b3d.mat(f"b{i}", c, 0.5) for i, c in enumerate([(0.85, 0.2, 0.25), (0.2, 0.45, 0.85), (0.3, 0.7, 0.4)])]
    box(wall, (4.6, 0.1, 3.2), (0, 0.9, 1.4), bev=0.02)
    box(desk, (4.2, 1.5, 0.12), (0, 0.1, 0.0))
    box(dark, (0.12, 0.12, 0.5), (0, 0.5, 0.3)); box(dark, (0.7, 0.35, 0.05), (0, 0.5, 0.08))
    box(dark, (1.9, 0.1, 1.15), (0, 0.48, 1.05)); box(screen, (1.75, 0.04, 1.0), (0, 0.42, 1.05), bev=0.01)
    for i, x in enumerate((-0.7, -0.35, 0.0)):
        if B and i == 1: continue
        box(note, (0.28, 0.03, 0.28), (x + 0.75 if i else 0.65, 0.39, 1.45 - 0.0 * i) if False else (0.25 + 0.32 * i, 0.39, 1.4), bev=0.01)
    box(dark, (1.3, 0.45, 0.05), (0, -0.25, 0.08), bev=0.02)
    cyl(mug, 0.18, 0.38, (-1.3, -0.15, 0.25)); bpy.ops.mesh.primitive_torus_add(major_radius=0.11, minor_radius=0.03, location=(-1.12, -0.15, 0.27), rotation=(math.radians(90), 0, 0)); put(mug)
    cyl(holder, 0.14, 0.35, (1.25, 0.0, 0.24))
    for i, (dx, tilt) in enumerate(((-0.04, -12), (0.04, 10), (0.0, 0))):
        if B and i == 2: continue
        cyl(pen, 0.025, 0.6, (1.25 + dx, 0.0, 0.5), (0, math.radians(tilt), 0))
    cyl(pot, 0.2, 0.3, (1.75, 0.45, 0.21))
    for a in range(5):
        ball(leaf, 0.14, (1.75 + 0.15 * math.cos(a * 1.26), 0.45 + 0.15 * math.sin(a * 1.26), 0.5 + 0.05 * a), scale=(1, 1, 1.4))
    for i in range(2 if B else 3):
        box(books[i], (0.7, 0.5, 0.12), (-1.6, 0.4, 0.12 + 0.13 * i), rot=(0, 0, math.radians(8 * i)))
    b3d.camera((0, 0, 0.75), 5.4, 1.7, 50); b3d.render(f"{OUT}/desk-{v}.png")
print("ok")
