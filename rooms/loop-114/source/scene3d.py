"""LOOP 114 sprite: a sink tap with a red (hot) and a blue (cold) handle, steam on one side, a bar of soap with foam."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 900), 48); b3d.lights(5)
steel = b3d.mat("st", (0.82, 0.84, 0.88), 0.2, metal=0.5); red = b3d.mat("r", b3d.PAL["coral"], 0.3); blue = b3d.mat("bl", (0.2, 0.5, 0.95), 0.3)
sink = b3d.mat("sink", (0.95, 0.95, 0.95), 0.2); water = alpha(b3d.mat("w", (0.5, 0.8, 1.0), 0.05), 0.6); soap = b3d.mat("soap", (0.6, 0.9, 0.75), 0.3); foam = b3d.mat("f", (1, 1, 1), 0.6, coat=0)
steam = alpha(b3d.mat("steam", (1, 1, 1), 0.8, coat=0), 0.5)
box(sink, (3.6, 2.0, 0.3), (0, 0.2, 0.15), bev=0.15)
cyl(steel, 0.14, 1.4, (0, 0.6, 1.0)); cyl(steel, 0.11, 0.9, (0, 0.2, 1.65), (math.radians(90), 0, 0)); cyl(water, 0.06, 1.2, (0, -0.22, 1.0))
for x, m in ((-0.6, red), (0.6, blue)): cyl(m, 0.16, 0.35, (x, 0.6, 1.3))
for i in range(3): ball(steam, 0.18 + 0.05 * i, (-0.8 - 0.1 * i, 0.4, 1.8 + 0.35 * i))
box(soap, (0.7, 0.45, 0.25), (1.3, -0.3, 0.42), bev=0.12)
for dx in (-0.15, 0.05, 0.2): ball(foam, 0.12, (1.3 + dx, -0.3, 0.6))
b3d.camera((0, 0, 1.0), 10, 3.0, 50); b3d.render(f"{OUT}/tap.png"); print("ok")
