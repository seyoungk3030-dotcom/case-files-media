"""FOLD 001 sprite: a sheet of A4 paper folded into a thick little stack, beside a flat sheet."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
b3d.reset((900, 560), 48); b3d.lights(5)
paper = b3d.mat("p", (0.97, 0.97, 0.95), 0.6, coat=0); line = b3d.mat("l", (0.75, 0.78, 0.85), 0.6, coat=0)
box(paper, (2.1, 2.97, 0.02), (-1.4, 0, 0.01), rot=(0, 0, math.radians(8)), bev=0.005)
for k in range(7):
    box(paper if k % 2 == 0 else line, (1.05, 0.74, 0.05), (1.4, 0, 0.03 + k * 0.05), rot=(0, 0, math.radians(3 * k)), bev=0.01)
b3d.camera((0, 0, 0.2), 6.0, 3.4, 50); b3d.render(f"{OUT}/fold.png"); print("ok")
