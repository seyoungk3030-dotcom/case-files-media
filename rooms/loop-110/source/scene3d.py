"""LOOP 110 sprite: two sunscreen tubes labelled SPF 30 and SPF 50."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def txt(s, m, loc, size, rot=(math.radians(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = 0.02; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m); return o
b3d.reset((1000, 900), 48); b3d.lights(5)
white = b3d.mat("w", (0.96, 0.96, 0.95), 0.3); o1 = b3d.mat("o1", (1.0, 0.65, 0.15), 0.3); o2 = b3d.mat("o2", (0.95, 0.35, 0.2), 0.3); ink = b3d.mat("ink", (0.1, 0.14, 0.2), 0.4)
for x, cm, lab in ((-1.2, o1, "30"), (1.2, o2, "50")):
    b = ball(white, 1.0, (x, 0, 1.6), (0.75, 0.32, 1.3)); cyl(cm, 0.35, 0.55, (x, 0, 0.2))
    box(cm, (1.1, 0.02, 0.5), (x, -0.33, 2.1), bev=0.05)
    txt("SPF", ink, (x, -0.36, 1.55), 0.32); txt(lab, ink, (x, -0.36, 1.05), 0.62)
b3d.camera((0, 0, 1.4), 10, 1.4, 50); b3d.render(f"{OUT}/spf.png"); print("ok")
