"""LOOP 113 sprite: an opened soda bottle with a teaspoon hanging handle-down in its neck, bubbles inside."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((800, 1000), 48); b3d.lights(4)
glass = alpha(b3d.mat("g", (0.3, 0.75, 0.45), 0.05), 0.45); drink = alpha(b3d.mat("d", (0.95, 0.85, 0.45), 0.1), 0.7); spoon = b3d.mat("s", (0.85, 0.87, 0.9), 0.15, metal=0.6); bub = b3d.mat("b", (1, 1, 1), 0.05)
cyl(glass, 0.55, 2.2, (0, 0, 1.1), v=64); bpy.ops.mesh.primitive_cone_add(radius1=0.55, radius2=0.18, depth=0.9, location=(0, 0, 2.65), vertices=64); put(glass); cyl(glass, 0.18, 0.5, (0, 0, 3.3))
cyl(drink, 0.5, 1.8, (0, 0, 0.95), v=64)
cyl(spoon, 0.04, 1.3, (0, 0, 3.1)); ball(spoon, 0.2, (0, 0, 3.85), (0.75, 0.3, 1.0))
import random; random.seed(3)
for i in range(25): ball(bub, random.uniform(0.03, 0.06), (random.uniform(-0.35, 0.35), random.uniform(-0.35, 0.0), random.uniform(0.3, 1.8)))
b3d.camera((0, 0, 2.0), 10, 2.0, 50); b3d.render(f"{OUT}/soda.png"); print("ok")
