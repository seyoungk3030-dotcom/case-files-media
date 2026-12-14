"""DIFF 002 sprite: a kitchen counter rendered twice; version B has 3 changes (kettle colour, one egg gone, mug handle side)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((800, 560), 48); b3d.lights(5)
    top = b3d.mat("t", (0.92, 0.92, 0.95), 0.4); ket = b3d.mat("k", (0.35, 0.55, 1.0) if B else b3d.PAL["coral"], 0.25); egg = b3d.mat("e", (0.98, 0.93, 0.85), 0.5, coat=0)
    bowl = b3d.mat("bw", b3d.PAL["mint"], 0.3); mug = b3d.mat("m", (1.0, 0.8, 0.2), 0.3); dark = b3d.mat("d", b3d.PAL["dark"], 0.4)
    box(top, (4.4, 2.0, 0.25), (0, 0, 0.12), bev=0.06)
    cyl(ket, 0.5, 0.8, (-1.4, 0, 0.65), v=40); ball(ket, 0.5, (-1.4, 0, 1.05), (1, 1, 0.5)); cyl(dark, 0.08, 0.15, (-1.4, 0, 1.35))
    cyl(ket, 0.08, 0.55, (-0.85, -0.1, 0.8), (0, math.radians(-55), 0))
    cyl(bowl, 0.6, 0.3, (0.2, 0, 0.4), v=40)
    for i, x in enumerate((-0.15, 0.2, 0.55)):
        if B and i == 2: continue
        ball(egg, 0.17, (x, -0.1, 0.65), (1, 1, 1.3))
    cyl(mug, 0.32, 0.6, (1.5, 0, 0.55), v=32)
    s = 1 if B else -1
    bpy.ops.mesh.primitive_torus_add(major_radius=0.18, minor_radius=0.05, location=(1.5 + s * 0.36, 0, 0.55), rotation=(math.radians(90), 0, 0)); put(mug)
    b3d.camera((0, 0, 0.6), 6.4, 2.2, 50); b3d.render(f"{OUT}/kit-{v}.png")
print("ok")
