"""LOGIC 001 sprite: three villagers A B C (3D heads) with speech cards; one tells the truth only."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for name, col in (("a", b3d.PAL["coral"]), ("b", b3d.PAL["mint"]), ("c", (0.35, 0.55, 1.0))):
    b3d.reset((400, 400), 48); b3d.lights(5)
    body = b3d.mat("bd", col, 0.3); skin = b3d.mat("sk", (1.0, 0.85, 0.7), 0.4); eye = b3d.mat("e", (0.05, 0.05, 0.07), 0.2)
    ball(body, 0.8, (0, 0, 0.6), (1, 0.8, 0.9)); ball(skin, 0.6, (0, 0, 1.75))
    ball(eye, 0.08, (-0.22, -0.55, 1.85)); ball(eye, 0.08, (0.22, -0.55, 1.85))
    b3d.camera((0, 0, 1.2), 6, 1.0, 50); b3d.render(f"{OUT}/{name}.png")
print("ok")
