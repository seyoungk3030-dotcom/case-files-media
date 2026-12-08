"""GRID 001 sprite: one yellow rubber duck facing left (the grid builder mirrors one copy as the odd one)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
b3d.reset((600, 600), 48); b3d.lights(5)
y = b3d.mat("y", (1.0, 0.82, 0.15), 0.25); o = b3d.mat("o", (1.0, 0.45, 0.1), 0.3); e = b3d.mat("e", (0.05, 0.05, 0.07), 0.2)
ball(y, 0.9, (0, 0, 0.8), (1.25, 0.95, 0.75)); ball(y, 0.55, (-0.65, 0, 1.6))
ball(o, 0.28, (-1.2, 0, 1.5), (1.3, 0.9, 0.45))
ball(e, 0.08, (-0.95, -0.38, 1.78)); ball(e, 0.08, (-0.95, 0.38, 1.78))
ODD = os.environ.get("ODD") == "1"
if not ODD: ball(y, 0.35, (1.05, 0, 1.2), (1.0, 0.7, 0.6))
else: ball(y, 0.12, (1.05, 0, 1.2))  # keep the framing identical: same bounding box via an invisible-size stub
b3d.camera((0, 0, 1.1), 7, 0.8, 50); b3d.render(f"{OUT}/duck{'-odd' if ODD else ''}.png"); print("ok")
