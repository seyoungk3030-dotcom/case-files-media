"""Narration lines for kit/style_story.py with Qwen3-TTS (Sohee), venv /home/user/qtts:
  /home/user/qtts/bin/python kit/qtts_lines.py <abs dir with story.json>
Reads story.json "narration" {key: text}, writes .build-story/<key>.wav (+ .txt). Unchanged lines are skipped."""
import json, os, sys, time
import soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
MODEL, SPEAKER = os.environ.get('QTTS_MODEL', 'Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice'), 'Sohee'  # QTTS_MODEL = local snapshot dir avoids HF rate limits
STYLE = '미스터리 추리 쇼의 진행자처럼, 살짝 낮고 긴장감 있게, 하지만 또박또박 빠르게 말해 주세요.'
ep = sys.argv[1]; T = f'{ep}/.build-story'; os.makedirs(T, exist_ok=True)
nar = json.load(open(f'{ep}/story.json'))['narration']
todo = {k: v for k, v in nar.items() if not (os.path.exists(f'{T}/{k}.wav') and os.path.exists(f'{T}/{k}.txt') and open(f'{T}/{k}.txt').read() == v)}
if todo:
    torch.set_num_threads(os.cpu_count() or 4); t = time.time()
    m = Qwen3TTSModel.from_pretrained(MODEL, device_map='cpu', dtype=torch.float32)
    for k, text in todo.items():
        w, sr = m.generate_custom_voice(text=text, speaker=SPEAKER, language='Korean', instruct=STYLE)
        sf.write(f'{T}/{k}.wav', w[0], sr); open(f'{T}/{k}.txt', 'w').write(text); print(k, round(len(w[0]) / sr, 1), 's', flush=True)
    print('qtts', round(time.time() - t), 's')
print('qtts ok')
