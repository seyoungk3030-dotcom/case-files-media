"""LOOP 121 sprite: snow field with a black cloth and a white cloth side by side under the sun."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1000, 800), 48); b3d.lights(5)
snow = b3d.mat("snow", (0.72, 0.82, 0.95), 0.7, coat=0); blk = b3d.mat("blk", (0.06, 0.06, 0.08), 0.8, coat=0); wht = b3d.mat("wht", (1, 1, 1), 0.8, coat=0); sun = emit("sun", (1.0, 0.8, 0.2), 3)
box(snow, (4.4, 2.4, 0.5), (0, 0, 0.25), bev=0.2)
box(blk, (1.4, 1.2, 0.05), (-1.0, -0.1, 0.53), bev=0.02); box(wht, (1.4, 1.2, 0.05), (1.0, -0.1, 0.53), bev=0.02)
ball(sun, 0.45, (0, 0.6, 3.0))
b3d.camera((0, 0, 0.8), 9, 4.0, 50); b3d.render(f"{OUT}/snow.png"); print("ok")
