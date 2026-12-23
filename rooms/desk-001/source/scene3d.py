"""DESK 001 (11:30 test, hit-inspired by logic-008 deduction but evidence-photo first): whose desk? mouse on the LEFT of the keyboard + mug with a tea-bag string/tag -> left-handed tea drinker (C)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
b3d.reset((1000, 620), 64); b3d.lights(5)
wall = b3d.mat("w", (0.78, 0.82, 0.88), 0.8, coat=0); desk = b3d.mat("d", (0.72, 0.52, 0.32), 0.5)
dark = b3d.mat("k", (0.12, 0.13, 0.16), 0.4); key = b3d.mat("ky", (0.85, 0.86, 0.9), 0.4); screen = emit("sc", (0.25, 0.45, 0.8), 0.45)
mug = b3d.mat("m", (0.95, 0.95, 0.95), 0.3); tea = b3d.mat("t", (0.55, 0.35, 0.1), 0.2); tag = b3d.mat("tg", (1.0, 0.82, 0.2), 0.5)
string = b3d.mat("st", (0.95, 0.92, 0.85), 0.6); pad = b3d.mat("p", (0.2, 0.45, 0.4), 0.7); plant = b3d.mat("pl", (0.2, 0.55, 0.3), 0.6); pot = b3d.mat("po", (0.85, 0.45, 0.3), 0.5)
box(wall, (6, 0.1, 3.4), (0, 1.4, 1.6), bev=0.0); box(desk, (4.6, 2.4, 0.12), (0, 0.2, -0.06), bev=0.03)
# monitor
box(dark, (1.9, 0.08, 1.1), (0, 0.95, 1.05), bev=0.04); box(screen, (1.78, 0.02, 0.98), (0, 0.9, 1.05), bev=0.0)
box(dark, (0.12, 0.1, 0.5), (0, 1.0, 0.25), bev=0.02); box(dark, (0.6, 0.35, 0.04), (0, 1.0, 0.02), bev=0.02)
# keyboard centre
box(dark, (1.4, 0.45, 0.06), (0, 0.0, 0.03), bev=0.02)
for r in range(4):
    for c in range(12):
        box(key, (0.09, 0.08, 0.03), (-0.6 + c * 0.109, -0.15 + r * 0.1, 0.075), bev=0.01)
# mouse pad + mouse on the LEFT
box(pad, (0.55, 0.5, 0.02), (-1.25, 0.0, 0.01), bev=0.01); ball(dark, 0.13, (-1.25, -0.02, 0.06), scale=(0.75, 1.1, 0.5))
# mug on the right with tea bag string + tag over the rim
cyl(mug, 0.2, 0.42, (1.35, 0.15, 0.21)); cyl(tea, 0.18, 0.02, (1.35, 0.15, 0.4))
bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.035, location=(1.58, 0.15, 0.22), rotation=(math.radians(90), 0, 0)); put(mug)
box(string, (0.025, 0.025, 0.28), (1.27, -0.06, 0.32), rot=(math.radians(20), 0, 0), bev=0.0)
box(tag, (0.2, 0.02, 0.16), (1.27, -0.1, 0.16), bev=0.01)
# plant
cyl(pot, 0.16, 0.28, (-1.85, 0.75, 0.14)); ball(plant, 0.26, (-1.85, 0.75, 0.45))
b3d.camera((0, 0.2, 0.45), 4.6, 2.2, 45); b3d.render(f"{OUT}/desk.png")
print("ok")
