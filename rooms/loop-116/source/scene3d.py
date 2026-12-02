"""LOOP 116 sprite: a toy car in snow with exhaust puffs, a thermometer below zero and a clock beside it."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def alpha(m, a): m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a; return m
b3d.reset((1100, 850), 48); b3d.lights(5)
car = b3d.mat("car", b3d.PAL["mint"], 0.2); dark = b3d.mat("dk", b3d.PAL["dark"], 0.4); win = alpha(b3d.mat("win", (0.7, 0.85, 1.0), 0.05), 0.6); snow = b3d.mat("snow", (0.96, 0.97, 1.0), 0.7, coat=0)
puff = alpha(b3d.mat("p", (0.85, 0.88, 0.92), 0.8, coat=0), 0.75); face = b3d.mat("face", (0.98, 0.98, 0.98), 0.3); hand = b3d.mat("h", b3d.PAL["coral"], 0.3); glass = b3d.mat("g", (0.9, 0.95, 1.0), 0.05); blue = emit("blue", (0.3, 0.6, 1.0), 2)
box(snow, (6.0, 2.4, 0.2), (0, 0, 0.1), bev=0.1)
box(car, (2.6, 1.3, 0.7), (-0.6, 0, 0.75), bev=0.2); box(car, (1.5, 1.2, 0.6), (-0.8, 0, 1.35), bev=0.2); box(win, (1.4, 1.25, 0.45), (-0.8, 0, 1.38), bev=0.15)
for x in (-1.5, 0.3):
    for y in (-0.62, 0.62): cyl(dark, 0.3, 0.2, (x, y, 0.45), (math.radians(90), 0, 0))
for i in range(4): ball(puff, 0.16 + 0.06 * i, (-2.1 - 0.35 * i, 0.2, 0.55 + 0.12 * i))
cyl(face, 0.55, 0.15, (1.9, 0, 1.4), (math.radians(90), 0, 0), 64)
cyl(hand, 0.03, 0.4, (1.9, -0.1, 1.55)); cyl(hand, 0.03, 0.3, (2.0, -0.1, 1.4), (0, math.radians(90), 0))
cyl(glass, 0.07, 1.0, (2.8, -0.2, 0.75)); cyl(blue, 0.035, 0.25, (2.8, -0.22, 0.38)); ball(blue, 0.12, (2.8, -0.2, 0.28))
b3d.camera((0.3, 0, 0.9), 12, 2.8, 50); b3d.render(f"{OUT}/car.png"); print("ok")
