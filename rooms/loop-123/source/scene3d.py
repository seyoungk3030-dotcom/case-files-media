"""LOOP 123 sprite: a toy car interior with a helium balloon on a string, arrow showing car accelerating."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 900), 48); b3d.lights(5)
car = b3d.mat("car", b3d.PAL["mint"], 0.2); dark = b3d.mat("dk", b3d.PAL["dark"], 0.4); win = alpha(b3d.mat("win", (0.7, 0.85, 1.0), 0.05), 0.35); bal = b3d.mat("bal", b3d.PAL["coral"], 0.1); st = b3d.mat("st", (1, 1, 1), 0.5, coat=0); arr = emit("arr", (1.0, 0.8, 0.2), 2)
box(car, (3.4, 1.5, 0.8), (0, 0, 0.8), bev=0.25)
box(win, (2.4, 1.4, 1.3), (-0.1, 0, 1.85), bev=0.3)
for x in (-1.1, 1.1):
    for y in (-0.72, 0.72): cyl(dark, 0.38, 0.2, (x, y, 0.4), (math.radians(90), 0, 0))
ball(bal, 0.4, (-0.1, 0, 2.05), (1, 1, 1.15)); cyl(st, 0.012, 0.9, (-0.1, 0, 1.25))
cyl(arr, 0.07, 1.2, (2.6, -0.8, 1.0), (0, math.radians(90), 0)); bpy.ops.mesh.primitive_cone_add(radius1=0.2, depth=0.35, location=(3.35, -0.8, 1.0), rotation=(0, math.radians(90), 0)); put(arr)
b3d.camera((0.4, 0, 1.2), 11, 2.2, 50); b3d.render(f"{OUT}/car.png"); print("ok")
