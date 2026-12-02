"""LOOP 108 sprite: a cut apple, one half on a plate, the other half in a bowl of salt water, salt shaker beside."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def txt(s, m, loc, size, rot=(math.radians(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = 0.02; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m); return o
b3d.reset((1100, 800), 48); b3d.lights(5)
skin = b3d.mat("skin", (0.8, 0.08, 0.08), 0.3); flesh = b3d.mat("flesh", (0.98, 0.93, 0.75), 0.6, coat=0); plate = b3d.mat("plate", (0.95, 0.95, 0.95), 0.2)
water = b3d.mat("water", (0.55, 0.8, 1.0), 0.05); water.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.5
bowl = b3d.mat("bowl", (0.7, 0.85, 1.0), 0.05); bowl.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.3
shk = b3d.mat("shk", (0.95, 0.95, 0.95), 0.3); cap = b3d.mat("cap", (0.7, 0.72, 0.75), 0.3, metal=0.6)
cyl(plate, 1.0, 0.08, (-1.6, 0, 0.04), v=64)
for x in (-1.6, 1.4):
    h = ball(skin, 0.6, (x, 0.12, 0.5), (1, 0.45, 0.9)); cyl(flesh, 0.5, 0.06, (x, -0.13, 0.5), (math.radians(90), 0, 0), 64)
bpy.ops.mesh.primitive_cone_add(radius1=0.9, radius2=1.15, depth=1.1, location=(1.4, 0, 0.55), vertices=64); put(bowl)
bpy.ops.mesh.primitive_cone_add(radius1=0.86, radius2=1.08, depth=0.9, location=(1.4, 0, 0.47), vertices=64); put(water)
seed = b3d.mat("seed", (0.25, 0.12, 0.05), 0.4)
for x in (-1.6, 1.4):
    for dx in (-0.08, 0.08): ball(seed, 0.06, (x + dx, -0.17, 0.5), (0.6, 0.4, 1.0))
cyl(shk, 0.2, 0.6, (3.0, 0.2, 0.3)); cyl(cap, 0.21, 0.15, (3.0, 0.2, 0.67))
b3d.camera((0.6, 0, 0.5), 12, 2.2, 50); b3d.render(f"{OUT}/apple.png"); print("ok")
