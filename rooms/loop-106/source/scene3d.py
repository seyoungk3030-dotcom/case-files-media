"""LOOP 106 sprite: a wet T-shirt hanging on a clothesline outdoors in winter, frosted white edges, snow on the ground and a thermometer below zero."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../../kit'))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
b3d.reset((1000, 900), 48); b3d.lights(5)
pole = b3d.mat('pole', (0.5, 0.33, 0.2), 0.5); rope = b3d.mat('rope', (0.9, 0.9, 0.88), 0.6); shirt = b3d.mat('shirt', (0.2, 0.45, 0.85), 0.2, coat=1.0)
frost = b3d.mat('frost', (0.95, 0.97, 1.0), 0.6, coat=0); snow = b3d.mat('snow', (0.96, 0.97, 1.0), 0.7, coat=0); peg = b3d.mat('peg', b3d.PAL['amber'], 0.3)
blue = emit('blue', (0.3, 0.6, 1.0), 2); glass = b3d.mat('g', (0.9, 0.95, 1.0), 0.05)
for x in (-2.4, 2.4): cyl(pole, 0.08, 3.4, (x, 0, 1.7))
cyl(rope, 0.025, 4.8, (0, 0, 3.2), (0, math.radians(90), 0))
box(shirt, (1.1, 0.08, 1.3), (0, 0, 2.5), bev=0.06); box(shirt, (0.45, 0.08, 0.45), (-0.72, 0, 2.95), rot=(0, math.radians(30), 0), bev=0.05)
box(shirt, (0.45, 0.08, 0.45), (0.72, 0, 2.95), rot=(0, math.radians(-30), 0), bev=0.05)
box(frost, (1.12, 0.1, 0.12), (0, 0, 1.86), bev=0.05)
for x in (-0.35, 0.35): box(peg, (0.08, 0.12, 0.3), (x, 0, 3.2), bev=0.02)
for i in range(6): box(frost, (0.04, 0.04, 0.22), (-0.45 + i * 0.18, -0.02, 1.72), bev=0.015)
box(snow, (5.6, 1.6, 0.25), (0, 0, 0.12), bev=0.2)
cyl(glass, 0.08, 1.2, (1.6, -0.3, 0.9)); cyl(blue, 0.04, 0.3, (1.6, -0.32, 0.45)); ball(blue, 0.13, (1.6, -0.3, 0.3))
b3d.camera((0, 0, 1.7), 13, 2.2, 50); b3d.render(f'{OUT}/laundry.png'); print('ok')
