#!/usr/bin/env python3
"""Build-slot helper run inside GitHub Actions (uses the repo secret, so it works when the cloud env token is stale).
  manual_reply.py list            -> prints top-level comments on the last 15 posts that have no reply from us
  manual_reply.py reply ID TEXT   -> posts one reply (refuses if that comment already has a reply)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish as p, comments as C


def answered(c):
    return bool(c.get('replies', {}).get('data'))


def main():
    me = p.call('/me', {'fields': 'username'}, 'GET')['username']
    if sys.argv[1] == 'list':
        for m in p.recent(15):
            cs = p.call(f"/{m['id']}/comments", {'fields': 'id,text,username,parent_id,timestamp,replies{text}', 'limit': 50}, 'GET')['data']
            la = C.loop_answer(m)
            for c in cs:
                if c.get('parent_id') or c.get('username') == me or answered(c):
                    continue
                kind = 'AUTO' if (C.guess(c.get('text') or '') or (la and C.pick(c.get('text')))) else 'MANUAL'
                cap = (m.get('caption') or '').split('\n')[0][:40]
                print(f"{kind} {c['id']} | {m['timestamp'][:16]} {cap} | {c['timestamp'][:16]} {c.get('text')!r}")
        print('list done')
    elif sys.argv[1] == 'reply':
        cid, text = sys.argv[2], sys.argv[3]
        c = p.call(f'/{cid}', {'fields': 'id,text,replies{text}'}, 'GET')
        if answered(c):
            return print('already has a reply, skipped', cid)
        p.call(f'/{cid}/replies', {'message': text})
        print('replied', cid)


if __name__ == '__main__':
    main()
