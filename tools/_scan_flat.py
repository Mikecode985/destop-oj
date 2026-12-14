import io
import json

bank = json.load(io.open('data/problems.json', encoding='utf-8'))
rows = []
for p in bank['problems']:
    pid = p['id']
    if not pid.startswith('lqa'):
        continue
    if p.get('mode') == 'fill' or p.get('kind') in ('think', 'reading'):
        continue
    tests = p.get('tests') or []
    outs = { (t.get('out') or '').strip() for t in tests }
    if len(tests) >= 3 and len(outs) <= 2:
        rows.append((len(tests), len(outs), pid, p['title'], sorted(outs)[:3]))
rows.sort()
print('near-constant tests:', len(rows))
for r in rows:
    print(r[0], 'tests', r[1], 'distinct', r[2], r[3], [o[:20] for o in r[4]])
