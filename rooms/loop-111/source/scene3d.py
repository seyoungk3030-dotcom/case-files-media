"""LOOP 111 sprite: a disposable hand warmer pouch with heat waves, shaking motion arcs on both sides."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def txt(s, m, loc, size, rot=(math.radians(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = 0.02; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m); return o
b3d.reset((900, 900), 48); b3d.lights(5)
pouch = b3d.mat("pouch", (0.95, 0.95, 0.92), 0.6, coat=0); band = b3d.mat("band", b3d.PAL["coral"], 0.3); heat = emit("heat", (1.0, 0.45, 0.1), 1.5); arc = b3d.mat("arc", (0.6, 0.85, 1.0), 0.2)
p = ball(pouch, 1.0, (0, 0, 1.5), (0.9, 0.18, 1.2)); box(band, (1.5, 0.12, 0.35), (0, -0.12, 1.6), bev=0.05)
for k in (-1, 0, 1):
    for j in range(3):
        ball(heat, 0.09, (0.45 * k + 0.12 * math.sin(j * 2.1), -0.1, 2.85 + j * 0.22))
for s_ in (-1, 1):
    cyl(arc, 0.05, 0.9, (s_ * 1.55, -0.1, 1.5), (0, math.radians(90), 0)); bpy.ops.mesh.primitive_cone_add(radius1=0.14, radius2=0, depth=0.28, location=(s_ * 2.1, -0.1, 1.5), rotation=(0, s_ * math.radians(90), 0), vertices=24); put(arc)
b3d.camera((0, 0, 1.8), 10, 1.9, 50); b3d.render(f"{OUT}/warmer.png"); print("ok")
