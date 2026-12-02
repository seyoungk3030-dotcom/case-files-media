"""LOOP 107 sprite: a rain cloud with falling drops over two capsule figures, one walking, one running (motion arrow)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def txt(s, m, loc, size, rot=(math.radians(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = 0.02; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m); return o
b3d.reset((1000, 1000), 48); b3d.lights(5)
cloud = b3d.mat("cloud", (0.75, 0.8, 0.88), 0.6, coat=0); drop = b3d.mat("drop", (0.35, 0.65, 1.0), 0.05); a = b3d.mat("a", b3d.PAL["mint"], 0.3); b = b3d.mat("b", b3d.PAL["amber"], 0.3); arr = b3d.mat("arr", (1, 0.85, 0.3), 0.2)
for x, z, r in ((-1.2, 3.6, 0.7), (-0.3, 3.9, 0.9), (0.7, 3.7, 0.75), (1.5, 3.55, 0.55)): ball(cloud, r, (x, 0, z))
import random; random.seed(7)
for i in range(26): ball(drop, 0.06, (random.uniform(-2, 2), random.uniform(-0.3, 0.3), random.uniform(0.9, 2.9)), (1, 1, 2.2))
for x, m, lean in ((-1.0, a, 0), (1.0, b, 18)):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=1.2, location=(x, 0, 0.6), rotation=(0, math.radians(lean), 0)); o = put(m); b3d.bevel(o, 0.25, 6)
    ball(m, 0.24, (x + 0.25 * math.sin(math.radians(lean)), 0, 1.45))
for k in range(3): cyl(arr, 0.035, 0.5 + 0.15 * k, (0.25 - 0.1 * k, 0, 0.4 + 0.25 * k), (0, math.radians(90), 0))
b3d.camera((0, 0, 2.0), 11, 2.0, 50); b3d.render(f"{OUT}/rain.png"); print("ok")
