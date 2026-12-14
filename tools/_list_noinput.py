import json, io, re
d = json.load(io.open('data/problems.json', encoding='utf-8'))
ps = d['problems']
for p in ps:
    tests = p.get('tests') or []
    if tests and all((t.get('in') or '').strip() == '' for t in tests) and p.get('mode') != 'fill':
        print(p['id'], '|', p['label'], '|', p['title'], '|', 'ans=', repr(tests[0].get('out'))[:70])
        print('   ', re.sub(r'\s+', ' ', p.get('statement_md', ''))[:150])
