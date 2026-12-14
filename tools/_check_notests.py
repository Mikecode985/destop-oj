import json, io, collections
d = json.load(io.open('data/problems.json', encoding='utf-8'))
ps = d['problems']
no_tests = [p for p in ps if not (p.get('tests') or [])]
print('no tests:', len(no_tests), collections.Counter(p['kind'] for p in no_tests))
for p in no_tests[:5]:
    print(' ', p['id'], p['kind'], p['label'], p['title'])
p = {x['id']: x for x in ps}['ex-05-03']
print('\nex-05-03', p['label'], p['title'], p['kind'])
print('samples', json.dumps(p.get('samples'), ensure_ascii=False)[:300])
print('tests', json.dumps(p.get('tests'), ensure_ascii=False)[:300])
