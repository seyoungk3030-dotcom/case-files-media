"""LOOP 124 sprite: a cookie dropped on a kitchen floor tile with a stopwatch showing 5."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 850), 48); b3d.lights(5)
t1 = b3d.mat("t1", (0.92, 0.9, 0.86), 0.4); t2 = b3d.mat("t2", (0.8, 0.78, 0.74), 0.4); ck = b3d.mat("ck", (0.85, 0.6, 0.3), 0.6, coat=0); chip = b3d.mat("ch", (0.3, 0.17, 0.08), 0.4); face = b3d.mat("f", (0.98, 0.98, 0.98), 0.3); ring = b3d.mat("r", b3d.PAL["coral"], 0.3); hand = b3d.mat("h", b3d.PAL["dark"], 0.3)
for i in range(4):
    for j in range(3): box(t1 if (i + j) % 2 == 0 else t2, (1.0, 1.0, 0.15), (-1.5 + i, -1.0 + j, 0.075), bev=0.03)
cyl(ck, 0.5, 0.14, (-0.6, -0.4, 0.22), v=48)
for x, y in ((-0.75, -0.3), (-0.45, -0.55), (-0.55, -0.2), (-0.8, -0.6)): ball(chip, 0.07, (x, y, 0.3))
for x, y in ((-0.1, -0.1), (0.05, -0.5)): ball(ck, 0.06, (x, y, 0.18))
cyl(ring, 0.6, 0.2, (1.1, 0.4, 0.9), (math.radians(80), 0, 0), 64); cyl(face, 0.5, 0.22, (1.1, 0.38, 0.9), (math.radians(80), 0, 0), 64); cyl(ring, 0.12, 0.2, (1.1, 0.44, 1.6))
cyl(hand, 0.03, 0.38, (1.25, 0.25, 0.98), (math.radians(80), math.radians(-60), 0))
b3d.camera((0.2, 0, 0.5), 8, 3.5, 50); b3d.render(f"{OUT}/cookie.png"); print("ok")
