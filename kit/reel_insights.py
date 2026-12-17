"""Per-reel retention/engagement numbers (views, avg watch, skip rate...) -> JSON on stdout.
Run in GitHub Actions (insights.yml) where IG_ACCESS_TOKEN is valid."""
import os, json, sys, urllib.request, urllib.parse, urllib.error
T = os.environ['IG_ACCESS_TOKEN']
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
METRICS = ['views', 'reach', 'ig_reels_avg_watch_time', 'ig_reels_video_view_total_time', 'reels_skip_rate',
           'likes', 'comments', 'shares', 'saved', 'total_interactions', 'follows', 'profile_visits']
def g(p, **q):
    q['access_token'] = T
    try:
        return json.load(urllib.request.urlopen('https://graph.instagram.com/v23.0/' + p + '?' + urllib.parse.urlencode(q), timeout=30))
    except urllib.error.HTTPError as e:
        return json.loads(e.read())
out = []
m = g('me/media', fields='id,caption,timestamp,media_product_type,permalink', limit=N)
for x in m.get('data', []):
    row = {'id': x['id'], 'ts': x['timestamp'], 'type': x.get('media_product_type'), 'cap': (x.get('caption') or '')[:60], 'link': x.get('permalink')}
    for k in METRICS:
        r = g(x['id'] + '/insights', metric=k)
        if r.get('data'):
            row[k] = r['data'][0]['values'][0]['value'] if r['data'][0].get('values') else r['data'][0].get('total_value', {}).get('value')
    out.append(row)
acct = g('me', fields='followers_count,media_count')
print(json.dumps({'account': {k: acct.get(k) for k in ('followers_count', 'media_count')}, 'media': out}, ensure_ascii=False, indent=1))
