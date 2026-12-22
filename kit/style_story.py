#!/usr/bin/env python3
"""Test style: story-first mini case with a recurring detective ('퇴근 탐정'), numbered episodes and a
next-case teaser that gives a reason to follow. Scenes: title card -> 3 story beats over a night-office
scene -> suspects' statements -> question + choices -> '다음 사건' teaser. ~16 s.
Usage: python3 -I kit/style_story.py <abs dir with story.json>"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

WH = (245, 245, 240, 255); YEL = (255, 210, 90, 255); RED = (230, 60, 60, 255); BG = (12, 14, 22, 255)


def office(rng):
    im = Image.new('RGBA', (W, H), (16, 20, 34, 255)); d = ImageDraw.Draw(im)
    for y in range(H): c = int(18 * y / H); d.line([(0, y), (W, y)], fill=(16 + c, 20 + c, 38 + c, 255))
    for bx in range(-40, W, 230):   # city windows behind
        top = int(rng.integers(300, 700)); d.rectangle([bx, top, bx + 200, 1300], fill=(26, 32, 52, 255))
        for wy in range(top + 30, 1280, 70):
            for wx in range(bx + 20, bx + 190, 50):
                if rng.random() < 0.35: d.rectangle([wx, wy, wx + 28, wy + 38], fill=(255, 214, 120, 255))
    d.rectangle([0, 1300, W, H], fill=(30, 26, 30, 255))
    d.rectangle([120, 1180, 960, 1320], fill=(60, 48, 40, 255)); d.rectangle([150, 1320, 190, 1600], fill=(50, 40, 34, 255)); d.rectangle([890, 1320, 930, 1600], fill=(50, 40, 34, 255))
    d.rounded_rectangle([380, 1020, 700, 1190], 10, fill=(40, 44, 56, 255)); d.rectangle([400, 1040, 680, 1170], fill=(90, 160, 220, 255))
    d.polygon([(470, 1190), (610, 1190), (640, 1215), (440, 1215)], fill=(70, 74, 86, 255))
    return im


def meeting(rng):
    im = Image.new('RGBA', (W, H), (34, 38, 52, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 1250], fill=(52, 58, 76, 255))
    d.rectangle([140, 330, 940, 820], fill=(235, 238, 242, 255)); d.rectangle([130, 320, 950, 330], fill=(150, 155, 165, 255))
    for k, (x0, y0, x1, y1) in enumerate([(200, 420, 480, 440), (200, 500, 620, 520), (200, 580, 400, 600)]): d.rectangle([x0, y0, x1, y1], fill=(90, 120, 200, 255))
    d.ellipse([640, 450, 860, 670], outline=(220, 70, 70, 255), width=10); d.text((750, 560), '6:00', font=S.F('Black', 60), fill=(220, 70, 70), anchor='mm')
    d.polygon([(60, 1250), (1020, 1250), (1080, 1600), (0, 1600)], fill=(110, 80, 56, 255))
    for x in (150, 420, 690):
        d.rounded_rectangle([x, 1060, x + 200, 1250], 30, fill=(40, 44, 60, 255))
    for k in range(0, 200, 24): d.line([(450 + k, 1330), (462 + k, 1330)], fill=(240, 240, 240, 255), width=4); d.line([(450 + k, 1430), (462 + k, 1430)], fill=(240, 240, 240, 255), width=4)
    for k in range(0, 100, 24): d.line([(450, 1330 + k), (450, 1342 + k)], fill=(240, 240, 240, 255), width=4); d.line([(650, 1330 + k), (650, 1342 + k)], fill=(240, 240, 240, 255), width=4)
    d.text((550, 1380), '?', font=S.F('Black', 60), fill=(240, 240, 240), anchor='mm')
    d.rectangle([0, 1600, W, H], fill=(28, 30, 40, 255))
    return im


def subway(rng):
    im = Image.new('RGBA', (W, H), (60, 66, 76, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 180], fill=(200, 205, 212, 255))
    for x in range(40, W, 340):
        d.rounded_rectangle([x, 300, x + 300, 760], 30, fill=(10, 12, 20, 255))
        for k in range(5):
            y = int(rng.integers(320, 740)); d.line([(x + 10, y), (x + 290, y + 8)], fill=(255, 190, 90, 255), width=3)
    d.rectangle([0, 820, W, 1220], fill=(150, 160, 175, 255))
    d.rectangle([0, 1100, W, 1300], fill=(60, 120, 200, 255)); d.rectangle([0, 1300, W, 1340], fill=(40, 80, 150, 255))
    for x in (250, 830): d.rectangle([x, 180, x + 22, 1600], fill=(210, 215, 222, 255))
    d.rectangle([0, 1340, W, H], fill=(90, 92, 98, 255))
    d.rounded_rectangle([380, 1420, 560, 1520], 16, fill=(120, 70, 40, 255)); d.text((470, 1470), '?', font=S.F('Black', 70), fill=(255, 220, 120), anchor='mm')
    d.rectangle([0, 190, W, 260], fill=(30, 34, 44, 255)); d.text((W / 2, 225), '막차 · 23:58', font=S.F('Bold', 40), fill=(255, 120, 80), anchor='mm')
    return im


def elevator(rng):
    im = Image.new('RGBA', (W, H), (150, 152, 158, 255)); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.rectangle([x, 0, x + 116, 1500], fill=(170, 172, 178, 255))
    d.rectangle([0, 1500, W, H], fill=(70, 66, 64, 255))
    d.rectangle([70, 330, 250, 900], fill=(60, 64, 72, 255)); d.rectangle([90, 350, 230, 420], fill=(10, 10, 14, 255))
    d.text((160, 385), '7▼8', font=S.F('Black', 40), fill=(255, 80, 60), anchor='mm')
    for k in range(8):
        cx, cy = 125 + (k % 2) * 70, 480 + (k // 2) * 95; d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(220, 220, 225, 255), outline=(255, 200, 80, 255) if k == 7 else None, width=5)
        d.text((cx, cy), str(k + 1), font=S.F('Bold', 28), fill=(40, 40, 40), anchor='mm')
    d.ellipse([105, 845, 215, 955], fill=(220, 40, 40, 255)); d.text((160, 900), 'STOP', font=S.F('Black', 26), fill=(255, 255, 255), anchor='mm')
    d.rectangle([330, 1050, 1080, 1080], fill=(200, 200, 205, 255))
    for x in (300, 560, 820): d.ellipse([x, 120, x + 120, 160], fill=(255, 250, 220, 255))
    return im


def store(rng):
    im = Image.new('RGBA', (W, H), (238, 240, 236, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 170], fill=(40, 150, 110, 255)); d.text((W / 2, 230), '24H', font=S.F('Black', 40), fill=(40, 150, 110), anchor='mm')
    cols = [(240, 90, 80), (250, 200, 60), (80, 160, 230), (120, 200, 120), (230, 130, 200)]
    for r in range(4):
        y = 360 + r * 230; d.rectangle([60, y + 170, W - 60, y + 190], fill=(150, 150, 150, 255))
        for k in range(12):
            x = 80 + k * 78; h = int(rng.integers(90, 160)); d.rounded_rectangle([x, y + 170 - h, x + 62, y + 170], 8, fill=cols[int(rng.integers(0, 5))] + (255,))
    d.rectangle([0, 1300, W, H], fill=(205, 200, 190, 255)); d.rectangle([600, 1220, 1040, 1420], fill=(90, 90, 100, 255))
    d.polygon([(250, 1450), (380, 1450), (315, 1340)], fill=(250, 250, 250, 255)); d.rectangle([272, 1430, 358, 1450], fill=(30, 60, 40, 255))
    return im


def parking(rng):
    im = Image.new('RGBA', (W, H), (30, 34, 44, 255)); d = ImageDraw.Draw(im)
    for k in range(260):
        x, y = int(rng.integers(0, W)), int(rng.integers(0, 1000)); d.ellipse([x, y, x + 6, y + 6], fill=(240, 244, 255, 255))
    d.rectangle([0, 1000, W, H], fill=(70, 74, 84, 255))
    for x in (60, 400, 740): d.line([(x - 20, 1000), (x - 60, H)], fill=(230, 230, 230, 255), width=8)
    for k, (x, col, snow) in enumerate([(100, (200, 60, 60), True), (440, (60, 110, 200), True), (780, (230, 230, 235), False)]):
        d.rounded_rectangle([x, 1180, x + 270, 1330], 30, fill=col + (255,)); d.rounded_rectangle([x + 40, 1100, x + 230, 1200], 30, fill=col + (255,))
        if snow: d.rounded_rectangle([x + 35, 1080, x + 235, 1120], 20, fill=(250, 252, 255, 255))
        for wx in (x + 50, x + 220): d.ellipse([wx - 32, 1300, wx + 32, 1364], fill=(20, 20, 24, 255))
    d.line([(820, 1250), (900, 1270)], fill=(255, 220, 80, 255), width=6)
    return im


def restaurant(rng):   # 회식 고깃집: warm wall, menu boards, table with grill, receipt on the table
    im = Image.new('RGBA', (W, H), (92, 52, 36, 255)); d = ImageDraw.Draw(im)
    for k in range(3):
        x = 80 + k * 330; d.rectangle([x, 180, x + 280, 330], fill=(250, 236, 200, 255))
        d.text((x + 140, 225), ['삼겹살', '목살', '소주'][k], font=S.F('Black', 44), fill=(150, 40, 30), anchor='mm'); d.text((x + 140, 290), ['15,000', '14,000', '5,000'][k], font=S.F('Bold', 36), fill=(60, 40, 30), anchor='mm')
    for k in range(5):
        x = 100 + k * 220; d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 200, 110, 255))
    d.rectangle([0, 1100, W, H], fill=(60, 34, 24, 255)); d.rounded_rectangle([90, 1150, W - 90, 1500], 30, fill=(150, 100, 60, 255))
    d.ellipse([W / 2 - 160, 1220, W / 2 + 160, 1420], fill=(40, 40, 44, 255)); d.ellipse([W / 2 - 130, 1245, W / 2 + 130, 1395], outline=(120, 120, 126, 255), width=8)
    for k in range(4):
        d.rounded_rectangle([W / 2 - 100 + k * 50, 1290, W / 2 - 70 + k * 50, 1350], 8, fill=(230, 150, 130, 255))
    for x in (200, 880): d.rounded_rectangle([x - 30, 1180, x + 30, 1330], 12, fill=(70, 160, 90, 255))
    d.rectangle([700, 1400, 860, 1480], fill=(250, 250, 245, 255)); d.line([(715, 1425), (845, 1425)], fill=(120, 120, 120, 255), width=4); d.line([(715, 1450), (810, 1450)], fill=(120, 120, 120, 255), width=4)
    return im


def pantry(rng):   # 탕비실: pale tiles, fridge with an empty cake box, coffee machine, CCTV with clock
    im = Image.new('RGBA', (W, H), (226, 232, 236, 255)); d = ImageDraw.Draw(im)
    for y in range(0, 1100, 90): d.line([(0, y), (W, y)], fill=(208, 216, 222, 255), width=3)
    for x in range(0, W, 90): d.line([(x, 0), (x, 1100)], fill=(208, 216, 222, 255), width=3)
    d.rounded_rectangle([820, 120, 1020, 230], 20, fill=(40, 44, 52, 255)); d.ellipse([850, 150, 900, 200], fill=(20, 20, 24, 255)); d.ellipse([864, 164, 886, 186], fill=(230, 60, 60, 255))
    d.rounded_rectangle([830, 250, 1010, 310], 10, fill=(20, 24, 30, 255)); d.text((920, 280), '03:50', font=S.F('Bold', 40), fill=(90, 255, 140), anchor='mm')
    d.rounded_rectangle([90, 360, 470, 1300], 30, fill=(245, 247, 250, 255), outline=(170, 180, 190, 255), width=8)
    d.line([(90, 700), (470, 700)], fill=(170, 180, 190, 255), width=6); d.rounded_rectangle([420, 420, 440, 640], 8, fill=(150, 160, 170, 255)); d.rounded_rectangle([420, 760, 440, 980], 8, fill=(150, 160, 170, 255))
    d.rectangle([0, 1100, W, H], fill=(190, 196, 204, 255)); d.rectangle([520, 1000, W, 1080], fill=(250, 250, 250, 255))
    d.rounded_rectangle([620, 760, 820, 1000], 20, fill=(60, 60, 66, 255)); d.rectangle([680, 900, 760, 960], fill=(30, 30, 34, 255)); d.ellipse([690, 800, 750, 860], fill=(120, 200, 255, 255))
    d.polygon([(860, 940), (1000, 940), (1020, 1000), (840, 1000)], fill=(255, 255, 255, 255), outline=(230, 120, 140, 255)); d.text((930, 970), 'CAKE', font=S.F('Bold', 28), fill=(230, 120, 140), anchor='mm')
    return im


def xmas(rng):   # 송년회/크리스마스 파티룸: dark green wall, string lights, tree, gift boxes on a table
    im = Image.new('RGBA', (W, H), (22, 54, 44, 255)); d = ImageDraw.Draw(im)
    for k in range(18):
        x = 30 + k * 60; y = 90 + int(30 * math.sin(k * 0.8)); d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=[(255, 210, 90, 255), (255, 90, 90, 255), (120, 220, 255, 255)][k % 3])
    for k in range(5):
        w = 120 + k * 70; y = 300 + k * 140; d.polygon([(860, y - 40), (860 - w, y + 150), (860 + w, y + 150)], fill=(30, 120, 70, 255))
    d.polygon([(860, 210), (878, 250), (922, 252), (888, 278), (900, 320), (860, 296), (820, 320), (832, 278), (798, 252), (842, 250)], fill=(255, 215, 80, 255))
    for k in range(14):
        x, y = int(rng.integers(640, 1060)), int(rng.integers(380, 1000)); d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=[(230, 60, 60, 255), (250, 210, 80, 255), (240, 240, 250, 255)][k % 3])
    d.rectangle([0, 1100, W, H], fill=(70, 40, 30, 255)); d.rounded_rectangle([60, 1140, W - 60, 1460], 26, fill=(150, 30, 40, 255))
    for k, (x, col) in enumerate([(160, (230, 60, 60)), (420, (40, 160, 90)), (680, (230, 190, 60))]):
        d.rectangle([x, 1230, x + 200, 1400], fill=col + (255,)); d.rectangle([x + 88, 1230, x + 112, 1400], fill=(250, 250, 250, 255)); d.rectangle([x, 1300, x + 200, 1322], fill=(250, 250, 250, 255))
    for k in range(40):
        x, y = int(rng.integers(140, 920)), int(rng.integers(1200, 1240)); d.ellipse([x, y, x + 6, y + 6], fill=(255, 240, 160, 255))
    return im


def bingo(rng):   # 신년회 홀: navy wall, '2027 신년회' banner, big bingo board with called numbers lit
    im = Image.new('RGBA', (W, H), (24, 30, 64, 255)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([140, 90, W - 140, 200], 24, fill=(230, 60, 70, 255)); d.text((W / 2, 145), '2027 신년회 빙고', font=S.F('Black', 56), fill=(255, 240, 200), anchor='mm')
    called = {7, 13, 21, 28, 35}
    for r in range(5):
        for c in range(8):
            n = r * 8 + c + 1; x = 130 + c * 105; y = 280 + r * 105
            on = n in called; d.ellipse([x, y, x + 86, y + 86], fill=(255, 210, 80, 255) if on else (50, 60, 110, 255))
            d.text((x + 43, y + 43), str(n), font=S.F('Bold', 36), fill=(30, 30, 40) if on else (150, 160, 200), anchor='mm')
    d.rectangle([0, 1100, W, H], fill=(40, 30, 40, 255)); d.rounded_rectangle([80, 1150, W - 80, 1450], 26, fill=(70, 50, 60, 255))
    for k in range(3):
        x = 150 + k * 280; d.rectangle([x, 1200, x + 220, 1400], fill=(250, 250, 245, 255))
        for i in range(4): d.line([(x + 10, 1240 + i * 40), (x + 210, 1240 + i * 40)], fill=(200, 200, 200, 255), width=3)
    for k in range(30):
        x, y = int(rng.integers(0, W)), int(rng.integers(820, 1100)); d.rectangle([x, y, x + 10, y + 5], fill=[(255, 90, 90, 255), (255, 220, 80, 255), (120, 220, 255, 255)][k % 3])
    return im


SCENES = {'office': office, 'meeting': meeting, 'subway': subway, 'elevator': elevator, 'store': store, 'parking': parking, 'restaurant': restaurant, 'pantry': pantry, 'xmas': xmas, 'bingo': bingo}


def load_wav(path, sr, tempo=1.25):
    import wave, subprocess
    fast = path[:-4] + f'.x{tempo}.wav'
    if not os.path.exists(fast) or os.path.getmtime(fast) < os.path.getmtime(path):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', path, '-filter:a', f'atempo={tempo}', '-ac', '1', '-c:a', 'pcm_s16le', fast], check=True)
    with wave.open(fast) as w:
        n = w.getnframes(); a = np.frombuffer(w.readframes(n), dtype=np.int16 if w.getsampwidth() == 2 else np.int32).astype(np.float32)
        ch = w.getnchannels(); r = w.getframerate()
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    a /= np.abs(a).max() + 1e-6
    return np.interp(np.arange(int(len(a) * sr / r)) * r / sr, np.arange(len(a)), a)


def signature(sr):
    """퇴근 후 사건파일 signature: typewriter ding + stamp thud + two low notes."""
    t = np.arange(int(1.2 * sr)) / sr; out = np.zeros_like(t)
    ding = 0.5 * np.sin(2 * np.pi * 2093 * t) * np.exp(-t / 0.25); out += ding
    a = int(0.28 * sr); tt = t[:len(t) - a]; out[a:] += 0.9 * np.sin(2 * np.pi * 65 * tt) * np.exp(-tt / 0.12)
    for st, f in ((0.45, 220.0), (0.7, 174.6)):
        b = int(st * sr); tt = t[:len(t) - b]; out[b:] += 0.35 * (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt / 0.35)
    return out


def detective():
    im = Image.new('RGBA', (300, 420)); d = ImageDraw.Draw(im)
    d.polygon([(60, 420), (240, 420), (220, 200), (80, 200)], fill=(150, 110, 70, 255))   # trench coat
    d.ellipse([95, 90, 205, 200], fill=(255, 214, 180, 255))
    d.ellipse([40, 70, 260, 120], fill=(70, 60, 50, 255)); d.rounded_rectangle([90, 10, 210, 95], 20, fill=(70, 60, 50, 255)); d.rectangle([90, 70, 210, 85], fill=(30, 30, 30, 255))
    d.ellipse([120, 130, 136, 146], fill=(20, 20, 20, 255)); d.ellipse([164, 130, 180, 146], fill=(20, 20, 20, 255))
    d.ellipse([170, 230, 260, 320], outline=(200, 200, 210, 255), width=10); d.line([(245, 305), (290, 370)], fill=(90, 70, 50, 255), width=14)
    return im


def build(ep):
    v = json.load(open(f'{ep}/story.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    rng = np.random.default_rng(v.get('seed', 1)); F = S.F
    bg = SCENES[v.get('scene', 'office')](rng); det = detective()
    beats = v['beats']; SR = R.SR
    nd = f'{ep}/.build-story'; VO = {k: load_wav(f'{nd}/{k}.wav', SR) for k in v.get('narration', {}) if os.path.exists(f'{nd}/{k}.wav')}
    dur = lambda k, dflt: len(VO[k]) / SR if k in VO else dflt
    T_TITLE = max(2.0, 0.25 + dur('intro', 1.4) + 0.3); t = T_TITLE; t_beat = []
    for k in range(len(beats)): t_beat.append(t); t += max(1.4, dur(f'b{k}', 1.4) + 0.15)
    t_sus = t + 0.2; t_q = t_sus + 1.2 * len(v['statements']) + 0.5
    t_next = t_q + dur('q', 2.5) + 2.2; LEN = t_next + max(2.6, dur('next', 2.4) + 0.4)
    LEN = round(LEN * FPS) / FPS

    def typed(s, t0, t, cps=18): return s[:max(0, int((t - t0) * cps))]

    def frame(t):
        if t < T_TITLE:   # cold open (12/18): puzzle visible from frame 0 -- scene + hook + suspects, no black title card
            fr = bg.copy(); sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([0, 0, W, H], fill=(0, 0, 0, 120)); fr.alpha_composite(sh); d = ImageDraw.Draw(fr)
            tag = f"퇴근 탐정 사건 #{v['ep']} · LV.{v.get('level', 1)}"
            d.rounded_rectangle([W / 2 - d.textlength(tag, font=F('Bold', 38)) / 2 - 30, 270, W / 2 + d.textlength(tag, font=F('Bold', 38)) / 2 + 30, 340], 20, fill=RED); d.text((W / 2, 305), tag, font=F('Bold', 38), fill=WH, anchor='mm')
            d.text((W / 2, 420), v['title'], font=F('ExtraBold', 64), fill=WH, anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
            d.text((W / 2, 540), v['hook'], font=F('Black', 84), fill=YEL, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
            n_s = len(v['statements'])
            for k, (who, _) in enumerate(v['statements']):
                x = W / 2 + (k - (n_s - 1) / 2) * 300; bob = int(8 * math.sin(t * 4 + k))
                d.ellipse([x - 110, 700 + bob, x + 110, 920 + bob], fill=(90, 110, 160, 255), outline=WH, width=6); d.text((x, 810 + bob), who, font=F('Black', 96), fill=WH, anchor='mm')
                d.text((x, 1000), '?', font=F('Black', 90), fill=YEL, anchor='mm')
            d.text((W / 2, 1180), '끝까지 보고 맞혀 보세요', font=F('ExtraBold', 52), fill=(120, 230, 200, 255), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
            return fr
        fr = bg.copy(); d = ImageDraw.Draw(fr)
        d.rounded_rectangle([30, 40, 30 + 40 + d.textlength(f"사건 #{v['ep']} · LV.{v.get('level', 1)} · {v['title']}", font=F('Bold', 32)), 110], 16, fill=(0, 0, 0, 255)); d.text((55, 75), f"사건 #{v['ep']} · LV.{v.get('level', 1)} · {v['title']}", font=F('Bold', 32), fill=YEL, anchor='lm')
        if t < t_sus:   # story beats as subtitles, detective on the right
            fr.alpha_composite(det, (W - 340, 880 + int(6 * math.sin(t * 3))))
            for k, b in enumerate(beats):
                if t < t_beat[k]: break
                y = 220 + k * 150; s = typed(b, t_beat[k], t)
                d.rounded_rectangle([50, y, W - 50, y + 120], 22, fill=(0, 0, 0, 255)); d.text((90, y + 60), s, font=F('Bold', 46), fill=WH, anchor='lm')
            return fr
        # suspects + question
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([0, 0, W, H], fill=(0, 0, 0, 170)); fr.alpha_composite(sh); d = ImageDraw.Draw(fr)
        d.text((W / 2, 210), v['hook'], font=F('Black', 62), fill=YEL, anchor='mm')
        for k, (who, said) in enumerate(v['statements']):
            t0 = t_sus + k * 1.2
            if t < t0: break
            y = 320 + k * 190
            d.ellipse([60, y, 190, y + 130], fill=(90, 110, 160, 255)); d.text((125, y + 65), who, font=F('Black', 64), fill=WH, anchor='mm')
            d.rounded_rectangle([220, y + 5, W - 50, y + 125], 28, fill=(245, 245, 240, 255)); d.text((250, y + 65), typed(f'“{said}”', t0, t, 30), font=F('Bold', 42), fill=(20, 20, 30), anchor='lm')
        y = 320 + len(v['statements']) * 190 + 40
        if t >= t_q:
            d.text((W / 2, y), v['question'], font=F('ExtraBold', 58), fill=WH, anchor='mm')
            for j, o in enumerate(v['options']):
                x = W / 2 + (j - (len(v['options']) - 1) / 2) * 300
                d.rounded_rectangle([x - 130, y + 70, x + 130, y + 190], 24, fill=(255, 210, 90, 255)); d.text((x, y + 130), f'{j + 1}  {o}', font=F('Black', 56), fill=(20, 20, 30), anchor='mm')
            d.text((W / 2, y + 290), v['cta'], font=F('Black', 64), fill=(120, 230, 200, 255), anchor='mm')
        if t >= t_next:   # next-case teaser
            p = min(1, (t - t_next) / 0.4); yy = int(H - 360 * p)
            d.rectangle([0, yy, W, yy + 360], fill=(230, 60, 60, 255))
            d.text((W / 2, yy + 80), f"다음 사건 #{v['ep'] + 1}", font=F('Black', 60), fill=WH, anchor='mm')
            d.text((W / 2, yy + 160), v['next'], font=F('Bold', 48), fill=WH, anchor='mm')
            d.text((W / 2, yy + 250), '팔로우하고 기다려 주세요', font=F('ExtraBold', 50), fill=(255, 235, 140, 255), anchor='mm')
        return fr

    n = int(LEN * SR); m = R.bgm(LEN + 1.0, v.get('seed', 1)); mix = m[:n].copy() * 0.22
    def add(sig, at, g=1.0):
        a = int(at * SR); seg = sig[:max(0, n - a)]; mix[a:a + len(seg)] += g * seg
    add(signature(SR), 0.0, 0.9)
    L = int(0.02 * SR); click = 0.15 * rng.standard_normal(L) * np.exp(-np.arange(L) / (0.004 * SR))
    for t0 in [t_sus + k * 1.2 for k in range(len(v['statements']))]:
        for q in np.arange(t0, t0 + 1.0, 0.07): add(click, q)
    Lt = int(0.04 * SR); tone = 0.2 * np.sin(2 * np.pi * 1500 * np.arange(Lt) / SR) * np.exp(-np.arange(Lt) / (0.01 * SR))
    for q in np.arange(t_q + dur('q', 2.5) + 0.2, t_next, 0.5): add(tone, q)
    add(signature(SR)[:int(0.6 * SR)], t_next, 0.7)
    for k, at in [('intro', 0.25)] + [(f'b{i}', tb + 0.05) for i, tb in enumerate(t_beat)] + [('q', t_q + 0.1), ('next', t_next + 0.25)]:
        if k in VO: add(VO[k], at, 1.6)
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.9, 'story': t_sus - 0.1, 'q': t_next - 0.2, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print('story ok')


if __name__ == '__main__':
    build(sys.argv[1])
