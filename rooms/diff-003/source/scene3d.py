"""DIFF 003 sprite: a snowman scene rendered twice; B has 4 changes (hat colour, one button gone, scarf colour, left stick arm gone)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((800, 560), 48); b3d.lights(5)
    snow = b3d.mat("s", (0.96, 0.97, 1.0), 0.6, coat=0); ground = b3d.mat("g", (0.88, 0.92, 0.98), 0.7, coat=0)
    hat = b3d.mat("h", (0.85, 0.15, 0.15) if B else b3d.PAL["dark"], 0.35); coal = b3d.mat("c", (0.08, 0.08, 0.1), 0.5)
    car = b3d.mat("o", (1.0, 0.5, 0.1), 0.4); scarf = b3d.mat("sc", (0.2, 0.75, 0.35) if B else (0.25, 0.45, 1.0), 0.5)
    stick = b3d.mat("st", (0.4, 0.25, 0.12), 0.6, coat=0); tree = b3d.mat("t", (0.15, 0.5, 0.3), 0.5)
    box(ground, (4.6, 2.2, 0.2), (0, 0, 0.1), bev=0.08)
    ball(snow, 0.75, (0, 0, 0.85)); ball(snow, 0.55, (0, 0, 1.95)); ball(snow, 0.4, (0, 0, 2.75))
    cyl(hat, 0.42, 0.06, (0, 0, 3.08)); cyl(hat, 0.28, 0.45, (0, 0, 3.32))
    ball(coal, 0.06, (-0.14, -0.36, 2.85)); ball(coal, 0.06, (0.14, -0.36, 2.85))
    bpy.ops.mesh.primitive_cone_add(radius1=0.08, depth=0.45, location=(0, -0.55, 2.72), rotation=(math.radians(90), 0, 0)); put(car)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.4, minor_radius=0.1, location=(0, 0, 2.42)); put(scarf)
    box(scarf, (0.18, 0.06, 0.5), (0.25, -0.38, 2.15), rot=(0, math.radians(-10), 0))
    for i, z in enumerate((2.2, 1.95, 1.7)):
        if B and i == 1: continue
        ball(coal, 0.06, (0, -0.54, z))
    cyl(stick, 0.04, 1.0, (0.85, 0, 2.15), (0, math.radians(-60), 0))
    if not B: cyl(stick, 0.04, 1.0, (-0.85, 0, 2.15), (0, math.radians(60), 0))
    for x in (-1.75, 1.75):
        bpy.ops.mesh.primitive_cone_add(radius1=0.45, depth=1.4, location=(x, 0.4, 0.9)); put(tree)
    b3d.camera((0, 0, 1.7), 8.2, 2.0, 50); b3d.render(f"{OUT}/snow-{v}.png")
print("ok")
