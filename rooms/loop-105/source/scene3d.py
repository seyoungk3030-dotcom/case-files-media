"""LOOP 105 sprite: a roll of aluminium foil with a torn sheet showing a shiny side and a matte side, next to a foil-wrapped sweet potato."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../../kit'))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
b3d.reset((1100, 800), 48); b3d.lights(5)
shiny = b3d.mat('shiny', (0.93, 0.94, 0.96), 0.08, metal=0.5, coat=1.0); matte = b3d.mat('matte', (0.72, 0.73, 0.75), 0.75, metal=0.2, coat=0)
box_m = b3d.mat('box', b3d.PAL['coral'], 0.4)
box(box_m, (2.8, 0.8, 0.8), (-1.6, 0, 0.4), bev=0.06); cyl(shiny, 0.3, 2.9, (-1.6, -0.15, 0.75), (0, math.radians(90), 0))
box(shiny, (1.3, 1.6, 0.02), (-2.25, -1.4, 0.02), bev=0)
box(matte, (1.3, 1.6, 0.02), (-0.9, -1.4, 0.02), bev=0)
b = ball(shiny, 0.6, (1.8, -0.6, 0.55), (1.7, 0.95, 0.85)); b.rotation_euler = (0, 0, math.radians(15))
b3d.camera((0, -0.6, 0.4), 11, 4.5, 50); b3d.render(f'{OUT}/foil.png'); print('ok')
