"""LOGIC 003 sprite: one closed cardboard box (3D); sprite.py makes three with wrong labels."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
b3d.reset((500, 500), 48); b3d.lights(5)
card = b3d.mat("c", (0.78, 0.58, 0.36), 0.6, coat=0); tape = b3d.mat("t", (0.9, 0.75, 0.5), 0.4)
box(card, (1.6, 1.4, 1.3), (0, 0, 0.65), bev=0.05); box(tape, (0.35, 1.42, 0.02), (0, 0, 1.31))
b3d.camera((0, 0, 0.7), 5.5, 2.0, 50); b3d.render(f"{OUT}/box.png"); print("ok")
