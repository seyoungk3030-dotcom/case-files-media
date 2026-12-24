"""Post queued rooms without Claude (run by .github/workflows/queued-post.yml, also safe to run by hand).

A room is queued when its ledger entry has "status": "QUEUED" and "post_at" (UTC ISO time, e.g. 2026-11-07T02:30:00Z),
and its cards, reel and captions are already committed. Each run posts at most ONE queued room whose post_at has
passed (the earliest), then shares the reel as a story. publish.py skips anything already on the account, so a room
is never posted twice. Needs env IG_ACCESS_TOKEN (never printed) and GITHUB_SHA (or a SHA as argv[1]) for media URLs."""
import json, os, subprocess, sys
from datetime import datetime, timezone
KIT = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(KIT)
sys.path.insert(0, KIT)
import publish

L = json.load(open(f'{KIT}/ledger.json'))
now = datetime.now(timezone.utc)
due = sorted((e for e in L['episodes'] if e.get('status') == 'QUEUED'
              and datetime.fromisoformat(e['post_at'].replace('Z', '+00:00')) <= now), key=lambda e: e['post_at'])

def due_at(e):
    return e.get('status') == 'QUEUED' and e.get('post_at') and \
        datetime.fromisoformat(e['post_at'].replace('Z', '+00:00')) <= now

# Extras (loops, logic, diff, case ... in rooms/<id>/) with status QUEUED are posted as a plain reel
# (added 2026-12-24 so posting runs while SY's PC is off; SCHEDULED_IG extras are never touched).
xdue = sorted((e for e in L.get('extra', []) if due_at(e)), key=lambda e: e['post_at'])
# A QUEUED extra is only a backup: if anything else already holds the same slot (SCHEDULED_IG in IG's own
# scheduler, or PUBLISHED), the backup is set to HOLD instead of posting, so one slot never gets two reels.
taken = {e.get('post_at') for e in L['episodes'] + L.get('extra', []) if e.get('status') in ('SCHEDULED_IG', 'PUBLISHED')}
for x in [x for x in xdue if x['post_at'] in taken]:
    x['status'] = 'HOLD'; x['note'] = (x.get('note') or '') + ' | backup not needed, slot taken'
    print('backup skipped', x['id'])
if len(xdue) != len([x for x in xdue if x['status'] == 'QUEUED']):
    open(f'{KIT}/ledger.json', 'w').write(json.dumps(L, indent=1, ensure_ascii=False) + '\n')
xdue = [x for x in xdue if x['status'] == 'QUEUED']
if xdue and (not due or xdue[0]['post_at'] <= due[0]['post_at']):
    x = xdue[0]; xid = x['id']; d = f'{ROOT}/rooms/{xid}'
    sha = sys.argv[1] if len(sys.argv) > 1 else os.environ['GITHUB_SHA']
    vid = 'loop.mp4' if os.path.exists(f'{d}/loop.mp4') else 'reel.mp4'
    capf = next(f'{d}/notes/{n}' for n in ('caption-reel.txt', 'caption-loop.txt') if os.path.exists(f'{d}/notes/{n}'))
    cap = open(capf).read().strip(); first = cap.splitlines()[0]
    m = next((m for m in publish.recent(30) if (m.get('caption') or '').startswith(first)), None)
    if not m:
        print('posting extra', xid)
        url = f'https://raw.githubusercontent.com/seyoungk3030-dotcom/case-files-media/{sha}/rooms/{xid}/{vid}'
        cid = publish.call('/me/media', {'media_type': 'REELS', 'video_url': url, 'caption': cap, 'share_to_feed': 'true'})['id']
        publish.wait(cid)
        publish.call('/me/media_publish', {'creation_id': cid})
        import time
        for _ in range(12):
            m = next((m for m in publish.recent(10) if (m.get('caption') or '').startswith(first)), None)
            if m: break
            time.sleep(5)
    else:
        print('already on account', xid)
    x['status'] = 'PUBLISHED'
    if m: x['reel_url'] = m.get('permalink', '')
    open(f'{KIT}/ledger.json', 'w').write(json.dumps(L, indent=1, ensure_ascii=False) + '\n')
    sys.exit(print('done', xid, x.get('reel_url', '')))
if not due:
    sys.exit(print('nothing due'))
e = due[0]; room = e['room']
sha = sys.argv[1] if len(sys.argv) > 1 else os.environ['GITHUB_SHA']
base = f'https://raw.githubusercontent.com/seyoungk3030-dotcom/case-files-media/{sha}/rooms/room-{room:03d}'
print('posting ROOM', room)
publish.main(f'{ROOT}/rooms/room-{room:03d}', base, base)
subprocess.run([sys.executable, '-I', f'{KIT}/story.py', str(room), base], check=False)
