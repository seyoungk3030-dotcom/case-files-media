"""LOOP 109 sprite: a table edge with a buttered toast slice tumbling off it, butter side up at the start."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def txt(s, m, loc, size, rot=(math.radians(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = 0.02; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m); return o
b3d.reset((900, 1000), 48); b3d.lights(5)
wood = b3d.mat("wood", (0.55, 0.33, 0.16), 0.5); bread = b3d.mat("bread", (0.85, 0.62, 0.3), 0.7, coat=0); crust = b3d.mat("crust", (0.55, 0.3, 0.1), 0.6); butter = b3d.mat("butter", (1.0, 0.88, 0.35), 0.2)
floor = b3d.mat("floor", (0.3, 0.35, 0.42), 0.6); arr = b3d.mat("arr", (1, 0.85, 0.3), 0.2)
box(wood, (2.4, 1.6, 0.15), (-1.4, 0, 2.2)); box(wood, (0.15, 0.15, 2.1), (-2.4, 0.6, 1.05)); box(wood, (0.15, 0.15, 2.1), (-0.4, 0.6, 1.05))
box(floor, (4.5, 2.0, 0.1), (0, 0, -0.05), bev=0.02)
a = math.radians(-35); cx, cz = 0.35, 1.75
box(crust, (1.3, 1.3, 0.16), (cx, 0, cz), rot=(0, a, 0), bev=0.15)
box(butter, (0.9, 0.9, 0.04), (cx + 0.1 * math.sin(a), 0, cz + 0.1 * math.cos(a)), rot=(0, a, 0), bev=0.03)
cyl(arr, 0.04, 0.9, (1.4, -0.2, 1.2)); bpy.ops.mesh.primitive_cone_add(radius1=0.12, radius2=0, depth=0.25, location=(1.4, -0.2, 0.65), rotation=(math.radians(180), 0, 0), vertices=24); put(arr)
b3d.camera((0, 0, 1.3), 10, 5.0, 50); b3d.render(f"{OUT}/toast.png"); print("ok")
