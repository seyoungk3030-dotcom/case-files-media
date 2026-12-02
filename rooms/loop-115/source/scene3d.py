"""LOOP 115 sprite: a clear water bottle lying on a car seat in strong sunlight; a bright focused spot on the seat cover."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 900), 48); b3d.lights(5)
seat = b3d.mat("seat", (0.25, 0.27, 0.32), 0.7, coat=0); bottle = alpha(b3d.mat("b", (0.8, 0.92, 1.0), 0.02), 0.35); water = alpha(b3d.mat("w", (0.55, 0.8, 1.0), 0.05), 0.5)
sun = emit("sun", (1.0, 0.8, 0.2), 3); spot = emit("spot", (1.0, 0.6, 0.15), 6); ray = alpha(emit("ray", (1.0, 0.9, 0.5), 1.5), 0.35); cap = b3d.mat("cap", (0.2, 0.45, 0.9), 0.3)
box(seat, (3.6, 2.0, 0.6), (0, 0, 0.3), bev=0.25); box(seat, (3.6, 0.5, 2.0), (0, 1.0, 1.3), rot=(math.radians(-10), 0, 0), bev=0.25)
cyl(bottle, 0.35, 1.8, (0, -0.2, 0.95), (0, math.radians(90), 0), 48); cyl(water, 0.32, 1.7, (0, -0.2, 0.95), (0, math.radians(90), 0), 48); cyl(cap, 0.15, 0.2, (1.0, -0.2, 0.95), (0, math.radians(90), 0))
ball(sun, 0.4, (-1.8, -1.2, 3.4))
bpy.ops.mesh.primitive_cone_add(radius1=0.04, radius2=0.5, depth=1.6, location=(-0.9, -0.7, 2.2), rotation=(math.radians(-25), math.radians(-38), 0), vertices=32); put(ray)
bpy.ops.mesh.primitive_cone_add(radius1=0.32, radius2=0.03, depth=0.55, location=(0.05, -0.25, 0.68), vertices=32); put(ray)
cyl(spot, 0.08, 0.02, (0.1, -0.3, 0.61))
b3d.camera((0, 0, 1.2), 10, 3.2, 50); b3d.render(f"{OUT}/bottle.png"); print("ok")
