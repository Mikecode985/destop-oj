import json, collections, io
d = json.load(io.open('data/problems.json', encoding='utf-8'))
ps = d['problems'] if isinstance(d, dict) else d
print('total', len(ps))
print(collections.Counter(p.get('kind') for p in ps))
print(collections.Counter((p.get('kind'), p.get('type')) for p in ps).most_common(30))
for k in ['fill', 'codefill', 'choice', 'think', 'appendix']:
    ex = [p for p in ps if p.get('kind') == k][:1]
    if ex:
        p = ex[0]
        print('\n==', k, p.get('id'))
        for kk, v in p.items():
            s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
            print('  ', kk, ':', s[:120].replace('\n', ' '))
