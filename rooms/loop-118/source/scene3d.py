"""LOOP 118 sprite: a phone on a nightstand plugged in overnight, moon above, battery 100%."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((900, 900), 48); b3d.lights(5)
wood = b3d.mat("w", (0.7, 0.5, 0.32), 0.5, coat=0); ph = b3d.mat("ph", b3d.PAL["dark"], 0.2); scr = emit("scr", (0.3, 0.9, 0.5), 2); cab = b3d.mat("c", (0.95, 0.95, 0.95), 0.4); moon = emit("m", (1.0, 0.92, 0.6), 3)
box(wood, (3.0, 1.8, 0.25), (0, 0, 0.8), bev=0.08); box(wood, (2.8, 1.6, 0.8), (0, 0, 0.3), bev=0.08)
box(ph, (0.9, 1.7, 0.08), (0, -0.1, 0.97), bev=0.06); box(scr, (0.8, 1.55, 0.02), (0, -0.1, 1.02), bev=0.03)
box(ph, (0.5, 0.18, 0.02), (0, 0.4, 1.035)); box(ph, (0.5 * 0.0 + 0.48, 0.1, 0.02), (0, 0.4, 1.04))
cyl(cab, 0.04, 1.3, (0, 1.4, 0.95), (math.radians(90), 0, 0)); cyl(cab, 0.04, 0.9, (0, 2.05, 0.5))
ball(moon, 0.35, (1.5, 0.6, 2.6))
b3d.camera((0, 0, 1.1), 8, 4.0, 50); b3d.render(f"{OUT}/phone.png"); print("ok")
