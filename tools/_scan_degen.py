# -*- coding: utf-8 -*-
"""找"除样例外大面积退化成 0 / -1"的题，这种通常是生成器给了非法输入。"""
import io
import json
from collections import Counter

bank = json.load(io.open('data/problems.json', encoding='utf-8'))
bad = []
for p in bank['problems']:
    pid = p['id']
    if not pid.startswith('lqa') or p.get('mode') == 'fill' or p.get('kind') in ('think', 'reading'):
        continue
    tests = p.get('tests') or []
    if len(tests) < 4:
        continue
    rest = [(t.get('out') or '').strip() for t in tests[1:]]
    c = Counter(rest)
    val, cnt = c.most_common(1)[0]
    if val in ('0', '-1') and cnt >= max(3, int(0.7 * len(rest))):
        bad.append((pid, p.get('title'), val, cnt, len(rest)))
print('degenerate:', len(bad))
for b in bad:
    print(b)
