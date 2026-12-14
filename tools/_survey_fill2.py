import json, io, re, collections
d = json.load(io.open('data/problems.json', encoding='utf-8'))
ps = d['problems'] if isinstance(d, dict) else d
fillish = [p for p in ps if re.search(r'-f\d+$', p['id'])]
print('id-f fills:', len(fillish))
noinput = [p for p in ps if p.get('tests') and all((t.get('in') or '').strip() == '' for t in p['tests'])]
print('all tests empty input:', len(noinput))
print(collections.Counter(p['kind'] for p in noinput))
others = [p for p in noinput if p not in fillish]
for p in others[:10]:
    print(' -', p['id'], p['kind'], p['label'], p['title'][:40], '| tests', len(p['tests']), '| out', (p['tests'][0].get('out') or '')[:30])
print('blanks field:', sum(1 for p in ps if p.get('blanks')))
print('label has 程序填空:', sum(1 for p in ps if '程序填空' in (p.get('label') or '') + (p.get('title') or '')))
print('label has 填空:', sum(1 for p in ps if '填空' in (p.get('label') or '') + (p.get('title') or '')))
