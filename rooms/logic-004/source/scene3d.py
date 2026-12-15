"""LOGIC 004 sprite: 9 gold coins (one fake, heavier) in front of a balance scale."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
b3d.reset((900, 560), 48); b3d.lights(6)
gold = b3d.mat("g", (1.0, 0.72, 0.15), 0.3, metal=0.35); steel = b3d.mat("s", b3d.PAL["steel"], 0.3, metal=0.6); dark = b3d.mat("d", b3d.PAL["dark"], 0.4)
box(dark, (1.2, 0.8, 0.12), (0, 1.0, 0.06)); cyl(steel, 0.07, 1.8, (0, 1.0, 1.0)); box(steel, (3.0, 0.1, 0.1), (0, 1.0, 1.9))
for x in (-1.45, 1.45):
    for dx in (-0.35, 0.35): cyl(steel, 0.015, 0.8, (x + dx * 0.6, 1.0, 1.5), (0, math.radians(20 if dx > 0 else -20), 0))
    cyl(steel, 0.55, 0.06, (x, 1.0, 1.1), v=48)
for i in range(9):
    x = -2.0 + i * 0.5
    cyl(gold, 0.22, 0.08, (x, -0.6, 0.25), (math.radians(70), 0, 0), v=48)
b3d.camera((0, 0.2, 1.0), 7.2, 1.6, 50); b3d.render(f"{OUT}/coins.png"); print("ok")
