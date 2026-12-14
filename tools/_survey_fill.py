import json, io, collections, re
d = json.load(io.open('data/problems.json', encoding='utf-8'))
ps = d['problems'] if isinstance(d, dict) else d
lq = [p for p in ps if str(p.get('id', '')).startswith('lqa')]
print('lanqiao', len(lq))
print(collections.Counter(re.sub(r'\d+$', '', p['id']) for p in lq).most_common(10)[:5])
fills = [p for p in lq if re.search(r'-f\d+$', p['id'])]
print('fills', len(fills))
for p in fills[:3]:
    print('\n', p['id'], p['label'], p['title'], 'kind=', p['kind'], 'tests=', len(p.get('tests', [])))
    print('  stmt:', p['statement_md'][:160].replace('\n', ' '))
    print('  tests:', json.dumps(p.get('tests'), ensure_ascii=False)[:300])
# check all kinds for 'fill'
print('\nf/ label counts:', collections.Counter(re.sub(r'\d+$', '', p.get('label', '')) for p in lq).most_common(8))
# statement contains 提交说明
print('with 提交说明:', sum(1 for p in lq if '提交' in p.get('statement_md', '')))
