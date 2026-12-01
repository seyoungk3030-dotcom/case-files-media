"""Shared bits for the 10 s loop reel (loop3d.py) and the 5-question test reel (test3d.py)."""
import math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style as S
import reel as R
from style3d import ease_out_back, ease, background, text_layer, pill, put, trim, panel
from short3d import sfx

W, H, FPS = 1080, 1920, 30
NUM = ['①', '②', '③', '④']


def option_row(i, s, w=860, h=128, state='idle'):
    """One answer row: circled number + text. state idle | right | wrong."""
    lay = Image.new('RGBA', (w + 12, h + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    edge = {'idle': (120, 140, 170), 'right': S.MINT, 'wrong': (70, 82, 100)}[state]
    fill = {'idle': (22, 34, 54, 235), 'right': (20, 70, 66, 245), 'wrong': (18, 26, 40, 200)}[state]
    d.rounded_rectangle([6, 10, w + 6, h + 10], 30, fill=(0, 0, 0, 90))
    d.rounded_rectangle([0, 0, w, h], 30, fill=fill, outline=(*edge, 255), width=5)
    cx, cy, r = 74, h // 2, 40
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*(S.YEL if state != 'wrong' else (90, 100, 120)), 255))
    n = text_layer(str(i + 1), 50, (16, 28, 44), shadow=False); lay.alpha_composite(n, (int(cx - n.width / 2), int(cy - n.height / 2 + 2)))
    col = S.WHITE if state != 'wrong' else (120, 132, 150)
    t = text_layer(s, 56, col, 'Bold', shadow=False); lay.alpha_composite(t, (140, int(h / 2 - t.height / 2 + 2)))
    if state == 'right':
        ck = Image.new('RGBA', (110, 110), (0, 0, 0, 0)); dc = ImageDraw.Draw(ck)
        dc.line([(14, 58), (44, 88), (98, 22)], fill=S.MINT, width=16, joint='curve'); lay.alpha_composite(ck, (w - 130, int(h / 2 - 55)))
    return lay


def write_av(path, frames_fn, total, audio, qa=None, qa_dir=None):
    wav = path + '.wav'
    with wave.open(wav, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(R.SR)
        w.writeframes((np.repeat(audio[:, None], 2, axis=1) * 32767).astype(np.int16).tobytes())
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-profile:v', 'high',
                           '-c:a', 'aac', '-b:a', '160k', '-ar', str(R.SR), '-t', f'{total:.3f}', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    n = int(round(total * FPS))
    for i in range(n):
        t = i / FPS; out = frames_fn(t).convert('RGB'); ff.stdin.write(out.tobytes())
        for nm, at in (qa or {}).items():
            if abs(t - at) < 0.5 / FPS: out.save(f'{qa_dir}/qa-{nm}.png')
    ff.stdin.close(); assert ff.wait() == 0; os.remove(wav)


def norm(mix):
    return np.clip(mix / max(1e-6, np.abs(mix).max() / 0.9), -1, 1)
