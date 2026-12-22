"""ODD 001 (test, hit-inspired by diff-003 winter scene): snowy cabin yard twice, ONE difference only (small left pine has 2 tiers instead of 3 in B, zone 1)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
for v in ("a", "b"):
    B = v == "b"
    b3d.reset((1000, 440), 48); b3d.lights(6)
    sky = b3d.mat("sky", (0.25, 0.4, 0.65), 0.8, coat=0); snow = b3d.mat("sn", (0.96, 0.97, 1.0), 0.6)
    wood = b3d.mat("wd", (0.55, 0.3, 0.15), 0.6); roof = b3d.mat("rf", (0.7, 0.15, 0.15), 0.5)
    pine = b3d.mat("pn", (0.1, 0.42, 0.25), 0.6); trunk = b3d.mat("tr", (0.4, 0.25, 0.12), 0.6)
    gold = b3d.mat("gd", (1.0, 0.8, 0.15), 0.25, metal=0.5); win = emit("wn", (1.0, 0.8, 0.4), 3.0)
    red = b3d.mat("rd", (0.85, 0.12, 0.15), 0.3); grn = b3d.mat("gn", (0.15, 0.55, 0.3), 0.4)
    box(sky, (9, 0.1, 4.5), (0, 2.2, 2.0), bev=0.0); box(snow, (9, 4.5, 0.12), (0, 0, -0.06), bev=0.02)
    # cabin (middle)
    box(wood, (1.8, 1.3, 1.2), (0, 0.6, 0.6), bev=0.04)
    for s in (-1, 1):
        box(roof, (1.15, 1.5, 0.1), (s * 0.5, 0.6, 1.45), rot=(0, math.radians(s * 38), 0), bev=0.03)
        box(snow, (1.1, 1.52, 0.06), (s * 0.52, 0.6, 1.53), rot=(0, math.radians(s * 38), 0), bev=0.03)
    box(wood, (0.92, 1.25, 0.92), (0, 0.6, 1.2), rot=(0, math.radians(45), 0), bev=0.02)
    box(wood, (0.42, 0.06, 0.75), (0, -0.07, 0.38), bev=0.03)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.04, location=(0, -0.12, 0.6), rotation=(math.radians(90), 0, 0)); put(grn)
    for x in (-0.6, 0.6): box(win, (0.34, 0.05, 0.3), (x, -0.07, 0.72), bev=0.02)
    # pines
    for x, h in ((-2.6, 1.0), (-1.9, 0.75), (2.0, 0.85), (2.7, 1.05)):
        cyl(trunk, 0.08, 0.3, (x, 0.5, 0.15))
        for k in range(2 if (B and x == -1.9) else 3):
            bpy.ops.mesh.primitive_cone_add(radius1=0.55 * h * (1 - 0.25 * k), depth=0.8 * h, location=(x, 0.5, 0.45 + k * 0.42 * h)); put(pine)
        if x == -2.6:
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.16, depth=0.07, location=(x, 0.35, 0.45 + 2 * 0.42 * h + 0.48 * h), rotation=(math.radians(90), 0, 0)); put(gold)
    # snowman-free yard props: sled (right), gift boxes (left-middle), lantern post (right)
    box(red, (0.6, 0.3, 0.06), (1.65, -0.7, 0.12), bev=0.02)
    for x in (1.45, 1.85): box(wood, (0.04, 0.3, 0.12), (x, -0.7, 0.05), bev=0.01)
    box(red, (0.3, 0.3, 0.3), (-1.75, -0.6, 0.15), bev=0.02); box(gold, (0.32, 0.05, 0.32), (-1.75, -0.6, 0.15), bev=0.01)
    box(grn, (0.22, 0.22, 0.22), (-1.5, -0.85, 0.11), bev=0.02)
    cyl(trunk, 0.04, 1.0, (2.3, -0.6, 0.5)); box(win, (0.16, 0.16, 0.2), (2.3, -0.6, 1.08), bev=0.03)
    b3d.camera((0, 0, 1.0), 8.8, 1.7, 50); b3d.render(f"{OUT}/yard-{v}.png")
print("ok")
