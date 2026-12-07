"""LOOP 120 sprite: a coffee mug with steam next to a glass of water, question mark between."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 850), 48); b3d.lights(5)
mug = b3d.mat("mug", b3d.PAL["coral"], 0.3); cof = b3d.mat("cof", (0.3, 0.17, 0.08), 0.2); gl = alpha(b3d.mat("g", (0.85, 0.95, 1.0), 0.02), 0.35); wat = alpha(b3d.mat("w", (0.5, 0.8, 1.0), 0.05), 0.6)
steam = alpha(b3d.mat("st", (1, 1, 1), 0.8, coat=0), 0.5); tab = b3d.mat("t", (0.95, 0.95, 0.95), 0.4)
box(tab, (4.2, 2.0, 0.2), (0, 0, 0.1), bev=0.08)
cyl(mug, 0.6, 1.2, (-1.0, 0, 0.8), v=48); cyl(cof, 0.53, 0.05, (-1.0, 0, 1.38), v=48)
bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.08, location=(-1.65, 0, 0.8), rotation=(math.radians(90), 0, 0)); put(mug)
for i in range(3): ball(steam, 0.16 + 0.04 * i, (-1.0 + 0.1 * (i % 2), 0, 1.75 + 0.35 * i))
cyl(gl, 0.5, 1.5, (1.1, 0, 0.95), v=48); cyl(wat, 0.45, 1.15, (1.1, 0, 0.8), v=48)
b3d.camera((0, 0, 1.1), 9, 2.5, 50); b3d.render(f"{OUT}/coffee.png"); print("ok")
