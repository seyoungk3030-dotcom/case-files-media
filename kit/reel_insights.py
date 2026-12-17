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
import time, datetime
daily = []
now = int(time.time())
for i in range(14, 0, -1):
    since = now - i * 86400; until = since + 86400
    day = datetime.datetime.utcfromtimestamp(since + 9 * 3600).strftime('%m-%d %H')
    r = g('me/insights', metric='follows_and_unfollows', period='day', metric_type='total_value', breakdown='follow_type', since=since, until=until)
    row = {'from_kst': day}
    try:
        tv = r['data'][0]['total_value']
        row['total'] = tv.get('value')
        for b in tv.get('breakdowns', [{}])[0].get('results', []):
            row[b['dimension_values'][0]] = b['value']
    except Exception:
        row['err'] = str(r)[:200]
    daily.append(row)
fc = g('me/insights', metric='follower_count', period='day', since=now - 29 * 86400, until=now)
print(json.dumps({'account': {k: acct.get(k) for k in ('followers_count', 'media_count')}, 'media': out, 'daily_follows': daily, 'follower_count': fc}, ensure_ascii=False, indent=1))
