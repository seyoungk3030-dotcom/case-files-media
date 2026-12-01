"""LOOP 103 sprite: two identical phones on two kitchen scales; left screen shows an almost empty red battery bar, right a full green one."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../../kit'))
import b3d
from loopprops import *
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
b3d.reset((1100, 900), 48); b3d.lights(5)
scale = b3d.mat('scale', (0.92, 0.93, 0.95), 0.3); dark = b3d.mat('dark', b3d.PAL['dark'], 0.3); scr = b3d.mat('scr', (0.05, 0.07, 0.1), 0.1)
red = emit('red', (0.9, 0.1, 0.08), 0.6); green = emit('green', (0.1, 0.8, 0.3), 0.6); lcd = emit('lcd', (0.6, 0.9, 1.0), 1.0)
for x, bar, frac in ((-1.6, red, 0.08), (1.6, green, 1.0)):
    box(scale, (2.2, 2.0, 0.35), (x, 0, 0.18), bev=0.1); box(lcd, (0.9, 0.05, 0.22), (x, -1.0, 0.2), bev=0.02)
    box(dark, (1.2, 2.2, 0.14), (x, 0.0, 0.5), rot=(0, 0, 0), bev=0.1)
    box(scr, (1.08, 2.05, 0.02), (x, 0.0, 0.58), bev=0.0)
    box(dark, (0.6, 0.02, 0.0), (x, 0, 0.6), bev=0)
    # battery outline + fill (lying flat on screen, seen from above-front)
    box(b3d.mat('w', (0.25, 0.28, 0.32), 0.4), (0.9, 1.5, 0.02), (x, 0.0, 0.6), bev=0.03)
    box(b3d.mat('cap', (0.25, 0.28, 0.32), 0.4), (0.3, 0.12, 0.02), (x, 0.8, 0.6), bev=0.02)
    box(bar, (0.78, 1.38 * frac, 0.03), (x, -0.69 + 0.69 * frac, 0.615), bev=0)
b3d.stack_camera((0, 0.2, 0.4), 6.2, az=0, el=55); b3d.render(f'{OUT}/phones.png'); print('ok')
