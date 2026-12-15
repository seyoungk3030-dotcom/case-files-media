"""Reply to answer comments on recent posts (user choice 2026-10-21: "정답만 확인").

Only comments that contain a 4-digit guess get a reply: a congratulation when it matches the
room's answer, otherwise a short hint (how many digits sit in the right place). The answer
itself is never written. Comments without a guess and our own comments are left alone. A thread we already answered gets a new
reply only when a newer guess was added in it after our last reply (a second try), so re-running is safe.

Usage: python3 -I kit/comments.py [--dry-run]
"""
import json, os, random, re, sys, time

KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
import publish as p

ROOMS = os.path.join(os.path.dirname(KIT), 'rooms')
# SY 2026-12-08: "자동 답글 너무 막 빨리 하지 말고 천천히" -> few replies per hourly run, minutes apart
MAX_REPLIES = 3
GAP_SECONDS = (120, 200)

RIGHT = ['🎉 정답! 사건 해결이에요. 매일 3번 새 사건이 열리니 팔로우하고 다음 방도 도전해 주세요 🔓',
         '🎉 정확해요! 탐정 실력 인정이에요 👏 다음 사건도 놓치지 않게 팔로우해 두세요 🔔',
         '🎉 정답입니다! 이 방은 탈출 성공 🗝️ 다음 방은 더 어려워요, 팔로우하고 도전해 주세요!']
CLOSE = ['아까워요! 4자리 중 {n}자리가 제자리에 있어요. 다시 도전해 보세요 🔍',
         '거의 왔어요! {n}자리는 맞았어요. 나머지를 다시 볼까요? 🔍']
FAR = '아쉬워요! 아직 제자리에 있는 숫자가 없어요. 카드 속 규칙을 다시 볼까요? 🔍'


def answer(room):
    try:
        return str(json.load(open(f'{ROOMS}/room-{room:03d}/notes/proof.json'))['unique_answer'])
    except (OSError, KeyError):
        return None


def guess(text):
    m = re.findall(r'(?<!\d)\d{4}(?!\d)', text)
    if len(m) == 1:
        return m[0]
    digits = re.sub(r'\D', '', text)
    return digits if not m and len(digits) == 4 else None


def message(g, ans):
    if g == ans:
        return random.choice(RIGHT)
    n = sum(a == b for a, b in zip(g, ans))
    return random.choice(CLOSE).format(n=n) if n else FAR


OURS = {re.sub(r'\d', '#', t) for t in RIGHT + CLOSE + [FAR]} | {re.sub(r'\d', '#', t.format(n=0)) for t in CLOSE}


def ours(text):
    return re.sub(r'\d', '#', text or '') in OURS


def followup(c):
    """A newer guess inside a thread we already answered (e.g. a second try after our hint): the API leaves username
    out of replies, so our replies are told apart by their text, which never holds a 4-digit number."""
    reps = sorted(c.get('replies', {}).get('data', []), key=lambda x: x.get('timestamp', ''))
    last_ours = max((x.get('timestamp', '') for x in reps if ours(x.get('text'))), default=None)
    if last_ours is None:
        return None
    last = reps[-1]  # only when the thread ends with that guess, so a hand-written reply after it counts as answered
    return guess(last.get('text') or '') if last.get('timestamp', '') > last_ours and not ours(last.get('text')) else None


# Loop reels (10 s, answer 1-3): find the loop by its scheduled time in the ledger (IG posts at post_at, a few
# seconds late) and answer a lone 1/2/3 comment with right / try again. The reasoning is never given here; it
# airs in that day's 20:30 ROOM caption (browser thread request 2026-12-10).
LOOP_RIGHT = ['정답이에요! 🎉 풀이는 그날 밤 8시 반 ROOM 캡션에서 확인해 주세요 😊',
              '맞히셨어요! 👏 이유는 그날 밤 8시 반 ROOM 캡션에 있어요. 다음 문제도 도전해 주세요!']
LOOP_WRONG = ['아쉬워요! 정답은 다른 번호예요 🔍 풀이는 그날 밤 8시 반 ROOM 캡션에 있어요.',
              '아깝네요! 다른 번호가 정답이에요 🔍 그날 밤 8시 반 ROOM 캡션에서 이유를 확인해 보세요.']
LOOP_OURS = set(LOOP_RIGHT + LOOP_WRONG)


def loop_answer(m):
    from datetime import datetime
    try:
        ts = datetime.fromisoformat(m['timestamp'].replace('+0000', '+00:00'))
        L = json.load(open(os.path.join(KIT, 'ledger.json')))
    except (KeyError, ValueError, OSError):
        return None
    for e in L.get('extra', []):
        if e.get('kind') in ('loop', 'test-slot', 'promoted') and e.get('post_at') and str(e.get('answer')) in ('1', '2', '3', '4'):
            at = datetime.fromisoformat(e['post_at'].replace('Z', '+00:00'))
            if abs((ts - at).total_seconds()) < 900:
                LETTERS.clear()
                try:  # single-letter options (e.g. ['C','A','B',...]) let a bare "A" comment count as that option
                    opts = json.load(open(os.path.join(KIT, '..', e['dir'], 'loop.json'))).get('options', [])
                    LETTERS.update({o.strip().upper(): str(i + 1) for i, o in enumerate(opts) if len(o.strip()) == 1})
                except (KeyError, OSError, ValueError):
                    pass
                return str(e['answer'])
    return None


LETTERS = {}


def pick(text):
    t = re.sub(r'[\s.!?~번]|입니다$|이요$|요$', '', text or '').upper()
    if t in LETTERS:
        return LETTERS[t]
    return t if t in ('1', '2', '3', '4') else None


def main(dry):
    me = p.call('/me', {'fields': 'username'}, 'GET')['username']
    sent = 0
    for m in p.recent(25):
        r = re.match(r'\[ROOM (\d+)', m.get('caption') or '')
        ans = r and answer(int(r.group(1)))
        if not ans:
            la = None if r else loop_answer(m)
            if not la:
                continue
            cs = p.call(f"/{m['id']}/comments", {'fields': 'id,text,username,parent_id,replies{username,text}', 'limit': 50}, 'GET')['data']
            for c in cs:
                if c.get('parent_id') or c.get('username') == me or c.get('replies', {}).get('data'):
                    continue
                g = pick(c.get('text'))
                if not g:
                    continue
                msg = random.choice(LOOP_RIGHT if g == la else LOOP_WRONG)
                print(f"loop {m['timestamp'][:16]} {'OK ' if g == la else 'try'} -> {msg}")
                if not dry:
                    if sent:
                        time.sleep(random.randint(*GAP_SECONDS))
                    p.call(f"/{c['id']}/replies", {'message': msg})
                sent += 1
                if sent >= MAX_REPLIES:
                    return print('reply cap reached')
            continue
        cs = p.call(f"/{m['id']}/comments", {'fields': 'id,text,username,parent_id,replies{username,text,timestamp}', 'limit': 50}, 'GET')['data']
        for c in cs:
            # replies inside a thread (parent_id) are skipped: a reply to them would land in the parent's thread on
            # every run, so only top-level guesses get answers. The API leaves username out for other people's top-level comments and for replies, so a top-level
            # comment is ours only when username == me; see followup() for threads that already have replies
            if c.get('parent_id') or c.get('username') == me:
                continue
            reps = c.get('replies', {}).get('data', [])
            if any(ours(x.get('text')) for x in reps):
                g = followup(c)
            elif reps:  # any other reply (ours by hand or someone else's) counts as answered, as before
                continue
            else:
                g = guess(c.get('text') or '')
            if not g:
                continue
            msg = message(g, ans)
            print(f"ROOM {int(r.group(1)):03d} {'OK ' if g == ans else 'try'} -> {msg}")
            if not dry:
                if sent:
                    time.sleep(random.randint(*GAP_SECONDS))
                p.call(f"/{c['id']}/replies", {'message': msg})
            sent += 1
            if sent >= MAX_REPLIES:
                return print('reply cap reached')
    print(f'replies: {sent}')


if __name__ == '__main__':
    main('--dry-run' in sys.argv)
