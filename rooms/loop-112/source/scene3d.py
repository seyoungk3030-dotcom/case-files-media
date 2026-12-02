"""LOOP 112 sprite: a phone showing the app switcher with several app cards stacked, a swipe-up arrow."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def txt(s, m, loc, size, rot=(math.radians(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = 0.02; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m); return o
b3d.reset((800, 1000), 48); b3d.lights(5)
body = b3d.mat("body", b3d.PAL["dark"], 0.3); scr = b3d.mat("scr", (0.08, 0.1, 0.16), 0.15); arr = b3d.mat("arr", (1, 0.85, 0.3), 0.2)
cols = [(0.3, 0.75, 1.0), (1.0, 0.45, 0.4), (0.4, 0.9, 0.6), (1.0, 0.8, 0.3)]
box(body, (1.9, 0.18, 3.8), (0, 0, 2.0), bev=0.22); box(scr, (1.7, 0.02, 3.55), (0, -0.1, 2.0), bev=0.0)
for i, c in enumerate(cols):
    m = b3d.mat(f"c{i}", c, 0.3); box(m, (1.1, 0.04, 1.6), (-0.3 + 0.22 * i, -0.14 - 0.02 * i, 2.1 - 0.1 * i), rot=(0, 0, 0), bev=0.08)
cyl(arr, 0.05, 0.8, (0.0, -0.3, 0.95)); bpy.ops.mesh.primitive_cone_add(radius1=0.14, radius2=0, depth=0.25, location=(0, -0.3, 1.45), vertices=24); put(arr)
b3d.camera((0, 0, 2.0), 10, 2.4, 50); b3d.render(f"{OUT}/apps.png"); print("ok")
