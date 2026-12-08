"""LOOP 122 sprite: an elevator car falling in a shaft with motion lines, a small figure jumping inside."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((800, 1000), 48); b3d.lights(5)
shaft = b3d.mat("sh", (0.35, 0.38, 0.45), 0.6, coat=0); car = b3d.mat("car", (0.85, 0.87, 0.9), 0.25, metal=0.4); inside = b3d.mat("in", (1.0, 0.95, 0.8), 0.5, coat=0); fig = b3d.mat("fig", b3d.PAL["coral"], 0.3); line = b3d.mat("ln", (1, 1, 1), 0.5, coat=0)
for x in (-1.3, 1.3): box(shaft, (0.2, 1.2, 5.0), (x, 0.3, 2.5))
box(car, (2.2, 1.6, 2.2), (0, 0, 2.0), bev=0.1); box(inside, (1.8, 0.05, 1.8), (0, -0.8, 2.0), bev=0.03)
ball(fig, 0.18, (0, -0.85, 2.55)); cyl(fig, 0.14, 0.55, (0, -0.85, 2.15))
for x in (-0.7, 0, 0.7): cyl(line, 0.03, 0.9, (x, -0.6, 3.7))
b3d.camera((0, 0, 2.3), 10, 2.0, 50); b3d.render(f"{OUT}/elev.png"); print("ok")
