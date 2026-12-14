import io
import json

p = json.load(io.open('data/progress.json', encoding='utf-8'))
print('count', len(p))
for k, v in p.items():
    if k.startswith('lqa17'):
        print('HIT', k, v)
print(sorted(p))
s = json.load(io.open('data/submissions.json', encoding='utf-8'))
print(type(s), len(s) if hasattr(s, '__len__') else '')
last = s[-3:] if isinstance(s, list) else list(s)[:3]
print(json.dumps(last, ensure_ascii=False)[:900])
