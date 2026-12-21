"""DIFF 006 sprite (Christmas): tree with gifts twice; B has 5 changes (star colour, one gift gone, one ornament colour, stocking gone, candy cane flipped side)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((720, 760), 48); b3d.lights(5)
    wall = b3d.mat("w", (0.85, 0.8, 0.72), 0.7, coat=0); floor = b3d.mat("f", (0.55, 0.35, 0.22), 0.5)
    tree = b3d.mat("t", (0.1, 0.45, 0.22), 0.6); trunk = b3d.mat("tr", (0.4, 0.25, 0.12), 0.6)
    star = b3d.mat("s", (0.85, 0.85, 0.9) if B else (1.0, 0.8, 0.15), 0.25, metal=0.5)
    red = b3d.mat("r", (0.9, 0.12, 0.12), 0.25); gold = b3d.mat("g", (1.0, 0.75, 0.2), 0.25, metal=0.4); blue = b3d.mat("bl", (0.2, 0.45, 0.95), 0.25)
    white = b3d.mat("wh", (0.97, 0.97, 0.97), 0.4)
    gifts = [b3d.mat(f"gf{i}", c, 0.4) for i, c in enumerate([(0.9, 0.15, 0.2), (0.15, 0.6, 0.35), (0.25, 0.45, 0.95)])]
    box(wall, (4.6, 0.1, 3.8), (0, 1.0, 1.8), bev=0.02); box(floor, (4.6, 2.4, 0.1), (0, 0, -0.05), bev=0.02)
    cyl(trunk, 0.15, 0.4, (0, 0.3, 0.2))
    for k, (r, z) in enumerate(((1.1, 0.9), (0.85, 1.6), (0.6, 2.25))):
        bpy.ops.mesh.primitive_cone_add(radius1=r, depth=1.0, location=(0, 0.3, z)); put(tree)
    bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.22, depth=0.08, location=(0, 0.2, 2.95), rotation=(math.radians(90), 0, 0)); put(star)
    orns = [((-0.55, -0.2, 0.8), red), ((0.5, -0.25, 0.75), gold), ((-0.3, -0.25, 1.5), blue), ((0.35, -0.2, 1.45), red), ((0.0, -0.15, 2.1), gold), ((0.6, -0.3, 1.0), blue if B else red)]
    for loc, m in orns: ball(m, 0.1, loc)
    for i, (x, s) in enumerate(((-1.0, 0.45), (0.95, 0.4), (0.4, 0.3))):
        if B and i == 2: continue
        box(gifts[i], (s, s, s), (x, -0.5, s / 2), bev=0.03); box(gold, (s + 0.02, 0.06, s + 0.02), (x, -0.5, s / 2), bev=0.01)
    if not B:
        box(red, (0.25, 0.06, 0.45), (-1.7, 0.92, 2.0), bev=0.05); box(white, (0.3, 0.07, 0.12), (-1.7, 0.92, 2.25), bev=0.03)
    cx = 1.7 if not B else -1.25
    cyl(red, 0.05, 0.7, (cx, 0.9, 1.3)); bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.05, location=(cx + 0.12, 0.9, 1.65), rotation=(math.radians(90), 0, 0)); put(red)
    b3d.camera((0, 0, 1.4), 6.6, 1.4, 50); b3d.render(f"{OUT}/xmas-{v}.png")
print("ok")
