"""DIFF 008 sprite: office pantry counter twice; B has 5 changes (kettle colour, cups 4->3, oranges 3->2, wall frame colour, microwave display colour)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((800, 600), 48); b3d.lights(5)
    wall = b3d.mat("w", (0.92, 0.9, 0.84), 0.6, coat=0); top = b3d.mat("t", (0.85, 0.85, 0.88), 0.3)
    cab = b3d.mat("c", (0.55, 0.4, 0.28), 0.4); white = b3d.mat("wh", (0.95, 0.95, 0.95), 0.3)
    dark = b3d.mat("k", (0.12, 0.13, 0.16), 0.3)
    kettle = b3d.mat("ke", (0.2, 0.45, 0.9) if B else (0.9, 0.2, 0.2), 0.25)
    disp = b3d.mat("dp", (0.3, 1.0, 0.4) if B else (1.0, 0.35, 0.2), 0.2)
    frame = b3d.mat("fr", (0.95, 0.75, 0.15) if B else (0.2, 0.5, 0.35), 0.4)
    pic = b3d.mat("pi", (0.6, 0.8, 0.95), 0.6, coat=0)
    cupc = [b3d.mat(f"cu{i}", c, 0.3) for i, c in enumerate([(0.15, 0.3, 0.75), (1.0, 0.8, 0.2), (0.15, 0.3, 0.75), (1.0, 0.8, 0.2)])]
    orange = b3d.mat("o", (1.0, 0.5, 0.05), 0.5); bowl = b3d.mat("bw", (0.3, 0.3, 0.38), 0.3)
    box(wall, (4.6, 0.1, 3.2), (0, 0.9, 1.4), bev=0.02)
    box(cab, (4.2, 1.4, 0.9), (0, 0.15, -0.45))
    box(top, (4.3, 1.5, 0.1), (0, 0.15, 0.03))
    # microwave
    box(white, (1.3, 0.9, 0.75), (-1.35, 0.4, 0.46), bev=0.04); box(dark, (0.8, 0.04, 0.55), (-1.5, -0.06, 0.46), bev=0.02)
    box(disp, (0.25, 0.04, 0.1), (-0.85, -0.06, 0.65), bev=0.01)
    # kettle
    cyl(kettle, 0.24, 0.5, (-0.25, 0.25, 0.33)); cyl(dark, 0.26, 0.06, (-0.25, 0.25, 0.1)); cyl(kettle, 0.1, 0.08, (-0.25, 0.25, 0.62))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.15, minor_radius=0.035, location=(-0.02, 0.25, 0.38), rotation=(math.radians(90), 0, 0)); put(kettle)
    # cups row
    for i in range(3 if B else 4):
        if B and i == 3: continue
        cyl(cupc[i], 0.13, 0.26, (0.3 + 0.32 * i, -0.2, 0.21))
    # fruit bowl
    cyl(bowl, 0.38, 0.12, (1.6, 0.25, 0.14))
    for k, (dx, dy, dz) in enumerate(((-0.14, 0, 0.3), (0.14, 0, 0.3), (0.0, 0.05, 0.46))):
        if B and k == 2: continue
        ball(orange, 0.15, (1.6 + dx, 0.25 + dy, dz))
    # wall frame
    box(frame, (1.1, 0.06, 0.8), (0.7, 0.82, 1.6), bev=0.02); box(pic, (0.9, 0.04, 0.6), (0.7, 0.78, 1.6), bev=0.01)
    b3d.camera((0, 0, 0.75), 5.4, 1.7, 50); b3d.render(f"{OUT}/pantry-{v}.png")
print("ok")
