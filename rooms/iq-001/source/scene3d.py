"""IQ 001 sprite icons: apple, lemon, grape bunch (3D), composed into fruit equations by sprite.py."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def shot(name, build):
    b3d.reset((360, 360), 48); b3d.lights(5); build(); b3d.camera((0, 0, 0.9), 5, 1.2, 50); b3d.render(f"{OUT}/{name}.png")
def apple():
    ball(b3d.mat("r", (0.9, 0.15, 0.15), 0.25), 0.8, (0, 0, 0.9), (1, 1, 0.9)); cyl(b3d.mat("s", (0.4, 0.25, 0.1), 0.5), 0.05, 0.4, (0, 0, 1.75))
    ball(b3d.mat("l", (0.3, 0.7, 0.3), 0.4), 0.22, (0.25, 0, 1.8), (1.3, 0.5, 0.3))
def lemon():
    ball(b3d.mat("y", (1.0, 0.85, 0.15), 0.35), 0.75, (0, 0, 0.9), (1.35, 0.95, 0.95))
    for s in (-1, 1): ball(b3d.mat("y2", (1.0, 0.8, 0.1), 0.35), 0.2, (s * 1.0, 0, 0.9), (1, 0.8, 0.8))
def grape():
    g = b3d.mat("g", (0.5, 0.2, 0.65), 0.2)
    for i, (x, z) in enumerate(((0, 0.3), (-0.3, 0.75), (0.3, 0.75), (-0.55, 1.2), (0, 1.2), (0.55, 1.2))): ball(g, 0.3, (x, 0, z))
    cyl(b3d.mat("s", (0.4, 0.3, 0.1), 0.5), 0.05, 0.35, (0, 0, 1.6))
for n, f in (("apple", apple), ("lemon", lemon), ("grape", grape)): shot(n, f)
print("ok")
