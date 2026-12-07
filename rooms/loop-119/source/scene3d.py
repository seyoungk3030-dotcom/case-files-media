"""LOOP 119 sprite: a wet phone buried in a bowl of rice, water drops around."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((900, 850), 48); b3d.lights(5)
bowl = b3d.mat("b", b3d.PAL["mint"], 0.3); rice = b3d.mat("r", (0.97, 0.96, 0.9), 0.6, coat=0); ph = b3d.mat("ph", b3d.PAL["dark"], 0.2); scr = b3d.mat("s", (0.25, 0.4, 0.6), 0.1); drop = alpha(b3d.mat("d", (0.5, 0.8, 1.0), 0.02), 0.7)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.4, location=(0, 0, 1.0), segments=48, ring_count=24); o = bpy.context.object
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.object.mode_set(mode="OBJECT")
for v in o.data.vertices: v.select = v.co.z > 0.0
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT")
o.modifiers.new("s", "SOLIDIFY").thickness = 0.1; put(bowl, o)
cyl(rice, 1.32, 0.3, (0, 0, 0.85), v=48); ball(rice, 1.3, (0, 0, 0.9), (1, 1, 0.2))
box(ph, (0.75, 0.12, 1.5), (0, 0, 1.35), rot=(math.radians(-10), 0, math.radians(8)), bev=0.06)
box(scr, (0.65, 0.02, 1.3), (0, -0.07, 1.4), rot=(math.radians(-10), 0, math.radians(8)), bev=0.03)
import random; random.seed(5)
for i in range(6): ball(drop, 0.08, (random.uniform(-0.6, 0.6), -0.3, random.uniform(1.6, 2.4)), (1, 1, 1.4))
b3d.camera((0, 0, 1.1), 8, 2.6, 50); b3d.render(f"{OUT}/rice.png"); print("ok")
