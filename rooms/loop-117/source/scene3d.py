"""LOOP 117 sprite: an empty microwave with door closed, running (lit inside), a warning spark."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 850), 48); b3d.lights(5)
body = b3d.mat("body", (0.9, 0.9, 0.92), 0.3); dark = b3d.mat("dk", b3d.PAL["dark"], 0.3); glow = alpha(emit("glow", (1.0, 0.6, 0.15), 1.0), 0.9); plate = b3d.mat("pl", (0.95, 0.95, 1.0), 0.05)
spark = emit("sp", (0.4, 0.8, 1.0), 8); btn = b3d.mat("btn", b3d.PAL["coral"], 0.3)
box(body, (3.2, 2.0, 1.9), (0, 0, 0.95), bev=0.15)
box(dark, (2.3, 0.06, 1.55), (-0.4, -1.02, 1.0), bev=0.05); box(glow, (2.0, 0.06, 1.3), (-0.4, -1.05, 1.0), bev=0.04)
box(dark, (0.55, 0.08, 1.4), (1.15, -1.01, 1.0), bev=0.04)
for z in (1.4, 1.1, 0.8): cyl(btn, 0.1, 0.06, (1.15, -1.06, z), (math.radians(90), 0, 0))
cyl(plate, 0.7, 0.05, (-0.4, -0.3, 0.2), v=48)
for i, (x, z) in enumerate(((-0.3, 1.35), (-0.55, 1.2), (-0.15, 1.15))): bpy.ops.mesh.primitive_ico_sphere_add(radius=0.12 - 0.02 * i, subdivisions=1, location=(x, -1.25, z)); put(spark)
b3d.camera((0, 0, 1.0), 10, 1.6, 50); b3d.render(f"{OUT}/micro.png"); print("ok")
