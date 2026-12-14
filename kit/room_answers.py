#!/usr/bin/env python3
"""Rebuild the answer block of each QUEUED/SCHEDULED 20:30 KST ROOM caption from the ledger.

For a ROOM at D 11:30Z it writes: the DAY n/30 line, then the answers of that day's
14:00 loop, 11:30 and 17:30 non-ROOM reels (loop, test-slot, promoted), with each
proof.json why. Idempotent: run again after any slot swap. Usage: room_answers.py [--dry]
"""
import json, os, re, sys, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, 'kit/ledger.json')))
START = dt.date(2026, 12, 1)  # DAY 1 = 12/2
SLOTS = [('05:00', '오늘 2시 10초 문제'), ('02:30', '오전 11시 반 문제'), ('08:30', '오후 5시 반 문제')]
EMO = re.compile('[\U0001F300-\U0001FAFF☀-➿⬜⭐]️?')


def item(e):
    d = os.path.join(ROOT, e['dir'])
    pr = json.load(open(os.path.join(d, 'notes/proof.json')))
    ans = str(e.get('answer', pr.get('answer')))
    text = pr.get('answer_text')
    if not text and os.path.exists(os.path.join(d, 'loop.json')):
        lj = json.load(open(os.path.join(d, 'loop.json')))
        text = lj['options'][int(ans) - 1]
    head = f'{ans}번 {text}' if ans.isdigit() and text and text != ans else (text or ans)
    cap = ''
    for n in ('caption-loop.txt', 'caption-reel.txt'):
        p = os.path.join(d, 'notes', n)
        if os.path.exists(p):
            cap = open(p).read(); break
    m = EMO.search(cap)
    return (m.group(0) if m else '✅'), head, pr['why']


def block(date):
    out = []
    for hm, label in SLOTS:
        ts = f'{date}T{hm}:00Z'
        es = [e for e in L['extra'] if e.get('post_at') == ts and e.get('status') != 'HOLD'
              and e.get('kind') in ('loop', 'test-slot', 'promoted')]
        if es:
            emo, head, why = item(es[0])
            out.append((hm, f'{emo} {label} 정답: {head}\n{why}'))
    if not out:
        return ''
    first = [t for hm, t in out if hm == '05:00']
    rest = [t for hm, t in out if hm != '05:00']
    parts = []
    if first: parts.append(first[0])
    if rest: parts.append('\n'.join(rest))
    return '\n\n'.join(parts)


def main(dry):
    today = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')
    for e in L['episodes']:
        p = e.get('post_at') or ''
        if not p.endswith('T11:30:00Z') or p[:10] <= today or e.get('status') not in ('QUEUED', 'SCHEDULED_IG'):
            continue
        f = os.path.join(ROOT, f"rooms/room-{e['room']:03d}/notes/caption-reel.txt")
        lines = open(f).read().split('\n')
        title = lines[0]
        # body = from the hook question on (first line ending with 대부분 여기서 틀려요! or after old blocks)
        i = next((k for k, l in enumerate(lines) if '대부분 여기서 틀려요' in l or '많이 틀려요' in l), None)
        if i is None:
            print('skip (no hook line)', e['room']); continue
        body = '\n'.join(lines[i:])
        body = body.replace('매일 3번 새 사건이 열려요', '매일 밤 8시 반 새 사건이 열려요')
        body = re.sub(r'\n#퇴근후사건파일[^\n]*\s*$', '\n', body)
        if '틀릴 것 같은 친구한테 보내기' not in body:
            body = body.rstrip('\n') + '\n\n틀릴 것 같은 친구한테 보내기 📤\n'
        body = body.rstrip('\n') + '\n\n#퇴근후사건파일 #상식퀴즈 #두뇌퀴즈 #퍼즐 #방탈출\n'
        day = (dt.date.fromisoformat(p[:10]) - START).days
        b = block(p[:10])
        new = f'{title}\n🗓 30일 챌린지 DAY {day}/30' + (' 마지막 날' if day == 30 else '') + '\n\n' + (b + '\n\n' if b else '') + body
        if new != open(f).read():
            if e['status'] != 'QUEUED':
                print('differs (scheduled in IG, edit there by hand):', e['room']); continue
            print('update', e['room'])
            if not dry: open(f, 'w').write(new)


if __name__ == '__main__':
    main('--dry' in sys.argv)
