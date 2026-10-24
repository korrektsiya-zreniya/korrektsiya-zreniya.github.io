import json, os, sys, time, urllib.parse, urllib.request

bad = [l.split(' ', 1) for l in open('/tmp/bad_ext.txt').read().strip().split('\n')]
dead = [(c, u) for c, u in bad
        if c not in ('403', '401', '402', '429')
        and not ('accessdata.fda.gov' in u and c == '503')]

OUT = '/tmp/wayback.json'
res = json.load(open(OUT)) if os.path.exists(OUT) else {}

for code, url in dead:
    if url in res and res[url] not in ('ERR', None):
        continue
    for attempt in range(3):
        try:
            api = 'https://archive.org/wayback/available?url=' + urllib.parse.quote(url, safe='')
            req = urllib.request.Request(api, headers={'User-Agent': 'Mozilla/5.0'})
            d = json.load(urllib.request.urlopen(req, timeout=15))
            snap = d.get('archived_snapshots', {}).get('closest', {})
            res[url] = snap.get('url') if snap.get('available') else None
            break
        except Exception:
            if attempt == 2:
                res[url] = 'ERR'
            time.sleep(2 * (attempt + 1))
    json.dump(res, open(OUT, 'w'))
    time.sleep(1.0)

ok = sum(1 for v in res.values() if v and v != 'ERR')
print('DONE snapshots:', ok, 'none:', sum(1 for v in res.values() if v is None), 'err:', sum(1 for v in res.values() if v == 'ERR'))
